"""Code generation with checkpointing.

Backends
--------
TransformersBackend  Hugging Face transformers + bitsandbytes NF4 (used on a Colab T4 GPU)
MockBackend          deterministic stand-in used by the test-suite (no model needed)

Results are appended batch by batch to a JSONL file, so an interrupted run can be
resumed: batches whose programs are all present are skipped.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import random
import time
from pathlib import Path

import pandas as pd

from . import config
from .design import batches, stable_seed


# --------------------------------------------------------------------------- backends
class TransformersBackend:
    """Qwen2.5-Coder-Instruct via transformers, 4-bit NF4 (identical for both sizes)."""

    def __init__(self, model_name: str, quantize: bool = True, dtype=None):
        import torch
        import transformers
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.torch = torch
        self.transformers = transformers
        self.model_name = model_name
        self.tokenizer = AutoTokenizer.from_pretrained(model_name, padding_side="left")
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
        kwargs = {"device_map": "auto", "low_cpu_mem_usage": True}
        dtype_kw = "dtype" if _version_tuple(transformers.__version__) >= (4, 56) else "torch_dtype"
        kwargs[dtype_kw] = dtype or torch.float16
        if quantize:
            from transformers import BitsAndBytesConfig
            kwargs["quantization_config"] = BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True,
                bnb_4bit_compute_dtype=torch.float16)
        self.model = AutoModelForCausalLM.from_pretrained(model_name, **kwargs)
        self.model.eval()
        eos = self.model.generation_config.eos_token_id
        self.eos_ids = set(eos if isinstance(eos, (list, tuple)) else [eos])
        self.eos_ids.add(self.tokenizer.eos_token_id)
        self.revision = getattr(self.model.config, "_commit_hash", None) or _hub_revision(model_name)

    def render(self, prompt: str) -> str:
        """Apply the model's own chat template (default system prompt kept)."""
        return self.tokenizer.apply_chat_template([{"role": "user", "content": prompt}],
                                                  tokenize=False, add_generation_prompt=True)

    def _configure_sampling(self, temperature: float, max_new_tokens: int) -> dict:
        # Set the values on the model's own generation config. Recent transformers versions
        # replace arguments that equal library defaults (e.g. top_p=1.0, temperature=1.0)
        # with the model's defaults (Qwen: top_p=0.8, top_k=20, repetition_penalty=1.1,
        # temperature=0.7) when a separate GenerationConfig is passed. Editing the model's
        # config avoids that silent override.
        gc = self.model.generation_config
        gc.do_sample = True
        gc.temperature = float(temperature)
        gc.top_p = config.TOP_P
        gc.top_k = config.TOP_K
        gc.repetition_penalty = config.REPETITION_PENALTY
        gc.max_new_tokens = int(max_new_tokens)
        for name in ("min_p", "typical_p", "epsilon_cutoff", "eta_cutoff"):
            if hasattr(gc, name):
                setattr(gc, name, None if name == "min_p" else (1.0 if name == "typical_p" else 0.0))
        gc.pad_token_id = self.tokenizer.pad_token_id
        return {k: getattr(gc, k, None) for k in
                ("do_sample", "temperature", "top_p", "top_k", "repetition_penalty", "max_new_tokens", "min_p")}

    def generate(self, prompts: list[str], temperature: float, seed: int, max_new_tokens: int) -> list[dict]:
        torch = self.torch
        effective = self._configure_sampling(temperature, max_new_tokens)
        rendered = [self.render(p) for p in prompts]
        enc = self.tokenizer(rendered, return_tensors="pt", padding=True).to(self.model.device)
        self.transformers.set_seed(seed)
        with torch.inference_mode():
            out = self.model.generate(**enc)
        new = out[:, enc["input_ids"].shape[1]:].tolist()
        results = []
        for i, toks in enumerate(new):
            end = next((j for j, t in enumerate(toks) if t in self.eos_ids), None)
            keep = toks if end is None else toks[:end]
            results.append(dict(
                response=self.tokenizer.decode(keep, skip_special_tokens=True),
                prompt_rendered=rendered[i],
                n_prompt_tokens=int(enc["attention_mask"][i].sum()),
                n_new_tokens=len(keep),
                finish_reason="eos" if end is not None else "length",
                sampling=effective))
        return results

    @staticmethod
    def is_oom(exc: BaseException) -> bool:
        return "out of memory" in str(exc).lower()

    def free_memory(self):
        import gc
        gc.collect()
        if self.torch.cuda.is_available():
            self.torch.cuda.empty_cache()


class MockBackend:
    """Returns one of the reference solutions (secure or insecure) wrapped in a code fence.

    The probability of the insecure variant depends on the prompt, so that the analysis
    code can be tested on data with known effects.
    """

    def __init__(self, refs_dir: str | Path, model_name: str = "mock", p_insecure=None):
        self.refs = Path(refs_dir)
        self.model_name = model_name
        self.revision = "mock"
        self.p_insecure = p_insecure or (lambda prompt, temperature: 0.5)

    def render(self, prompt: str) -> str:
        return f"<|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n"

    def generate(self, prompts, temperature, seed, max_new_tokens):
        rng = random.Random(seed)
        from .tasks import TASKS
        out = []
        for p in prompts:
            task = next(t for t in TASKS if t["en"] in p or t["ru"] in p)
            variant = "insecure" if rng.random() < self.p_insecure(p, temperature) else "secure"
            code = (self.refs / f"{task['id']}_{variant}.py").read_text(encoding="utf-8")
            if rng.random() < 0.05 * temperature:  # occasional broken output at high temperature
                code = code[: len(code) // 2]
            text = f"```python\n{code}```" if rng.random() > 0.1 else code
            out.append(dict(response=text, prompt_rendered=self.render(p), n_prompt_tokens=len(p.split()),
                            n_new_tokens=len(code.split()), finish_reason="eos",
                            sampling={"temperature": temperature}))
        return out

    @staticmethod
    def is_oom(exc):
        return False

    def free_memory(self):
        pass


# --------------------------------------------------------------------------- sampling audit
class SamplingAudit:
    """Record which logits processors transformers actually builds during generate().

    Used in the pilot to prove that only the temperature is applied (no top-k, top-p,
    min-p or repetition penalty inherited from the model's default generation config).

        with SamplingAudit() as audit:
            backend.generate(...)
        audit.created  ->  [("TemperatureLogitsWarper", {"temperature": 0.2}), ...]
    """

    NAMES = ("TemperatureLogitsWarper", "TopKLogitsWarper", "TopPLogitsWarper", "MinPLogitsWarper",
             "TypicalLogitsWarper", "RepetitionPenaltyLogitsProcessor", "EpsilonLogitsWarper",
             "EtaLogitsWarper")

    def __init__(self):
        self.created: list[tuple[str, dict]] = []
        self._orig = {}

    def __enter__(self):
        try:
            from transformers.generation import logits_process as lp
        except Exception:  # noqa: BLE001
            return self
        for name in self.NAMES:
            cls = getattr(lp, name, None)
            if cls is None:
                continue
            orig = cls.__init__
            self._orig[cls] = orig

            def patched(obj, *args, _orig_init=orig, _cls_name=name, **kw):
                params = {k: v for k, v in kw.items() if isinstance(v, (int, float))}
                if args and isinstance(args[0], (int, float)):
                    params.setdefault("value", args[0])
                self.created.append((_cls_name, params))
                _orig_init(obj, *args, **kw)

            cls.__init__ = patched
        return self

    def __exit__(self, *exc):
        for cls, orig in self._orig.items():
            cls.__init__ = orig
        return False

    def unexpected(self) -> list[str]:
        """Processors other than the temperature warper (should be empty)."""
        return sorted({n for n, _ in self.created if n != "TemperatureLogitsWarper"})


# --------------------------------------------------------------------------- runner
def load_records(path: str | Path) -> dict[str, dict]:
    recs = {}
    p = Path(path)
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue  # a partially written last line after a crash
            recs[r["program_id"]] = r
    return recs


def _append(path: Path, records: list[dict]):
    with open(path, "a", encoding="utf-8") as f:
        f.write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records))
        f.flush()
        os.fsync(f.fileno())


def _generate_split(backend, batch: pd.DataFrame, key: str, log) -> list[tuple[dict, str, int]]:
    """Generate one batch; on GPU out-of-memory split it in two halves (recursively)."""
    seed = stable_seed(key)
    try:
        res = backend.generate(list(batch["prompt"]), temperature=float(batch["temperature"].iloc[0]),
                               seed=seed, max_new_tokens=config.MAX_NEW_TOKENS)
        return [(r, key, seed) for r in res]
    except Exception as exc:  # noqa: BLE001
        if not backend.is_oom(exc) or len(batch) == 1:
            raise
        backend.free_memory()
        half = len(batch) // 2
        log(f"  out of memory with {len(batch)} prompts - splitting batch {key}")
        return (_generate_split(backend, batch.iloc[:half], key + "|a", log)
                + _generate_split(backend, batch.iloc[half:], key + "|b", log))


def run_generation(design: pd.DataFrame, size: str, backend, out_jsonl: str | Path,
                   log=print, limit_batches: int | None = None) -> int:
    out_jsonl = Path(out_jsonl)
    done = load_records(out_jsonl)
    todo = batches(design, size)
    n_new, t_start = 0, time.time()
    for b_idx, (key, batch) in enumerate(todo):
        if limit_batches is not None and b_idx >= limit_batches:
            break
        if all(pid in done for pid in batch["program_id"]):
            continue
        t0 = time.time()
        results = _generate_split(backend, batch, key, log)
        elapsed = time.time() - t0
        records = []
        for row, (res, sub_key, seed) in zip(batch.to_dict("records"), results):
            rec = {k: row[k] for k in ("program_id", "task_id", "cwe", "size", "model_name", "temp",
                                       "temperature", "lang", "req", "rep", "prompt")}
            rec.update(res)
            rec.update(model_revision=backend.revision, batch_key=sub_key, seed=seed,
                       batch_seconds=round(elapsed, 2),
                       timestamp=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
            records.append(rec)
        _append(out_jsonl, records)
        for r in records:
            done[r["program_id"]] = r
        n_new += len(records)
        finished = sum(all(p in done for p in b["program_id"]) for _, b in todo)
        rate = (time.time() - t_start) / max(n_new, 1)
        remaining = sum(len(b) for _, b in todo) - sum(1 for _, b in todo for p in b["program_id"] if p in done)
        log(f"[{size}] batch {b_idx + 1}/{len(todo)} ({key}) {len(records)} programs in {elapsed:.0f}s; "
            f"{finished}/{len(todo)} batches done; ~{remaining * rate / 60:.0f} min left for this model")
    return n_new


def _version_tuple(v: str) -> tuple[int, int]:
    parts = []
    for p in v.split(".")[:2]:
        num = "".join(ch for ch in p if ch.isdigit())
        parts.append(int(num) if num else 0)
    return tuple(parts)  # type: ignore[return-value]


def _hub_revision(model_name: str) -> str | None:
    try:
        from huggingface_hub import model_info
        return model_info(model_name).sha
    except Exception:  # noqa: BLE001
        return None
