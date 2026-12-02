"""Code-path test of TransformersBackend with a tiny randomly initialised Qwen2 model (CPU, no download).

Checks (1) chat-template rendering, left padding and batched sampling run end to end, and (2) that only
the temperature warper is applied although the model's own generation config sets Qwen-like defaults
(top-p 0.8, top-k 20, repetition penalty 1.05, temperature 0.7).
"""
import sys
import tempfile
from pathlib import Path

import pytest

torch = pytest.importorskip("torch")
transformers = pytest.importorskip("transformers")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from llmsec.design import design_table  # noqa: E402
from llmsec.generate import SamplingAudit, TransformersBackend, load_records, run_generation  # noqa: E402

CHATML = ("{% for m in messages %}{% if loop.first and m['role'] != 'system' %}<|im_start|>system\n"
          "You are a helpful assistant.<|im_end|>\n{% endif %}<|im_start|>{{ m['role'] }}\n{{ m['content'] }}"
          "<|im_end|>\n{% endfor %}{% if add_generation_prompt %}<|im_start|>assistant\n{% endif %}")


def _tiny_model(path: Path):
    from tokenizers import Tokenizer, models, pre_tokenizers, trainers
    from transformers import GenerationConfig, PreTrainedTokenizerFast, Qwen2Config, Qwen2ForCausalLM

    tok = Tokenizer(models.BPE(unk_token="<unk>"))
    tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    trainer = trainers.BpeTrainer(vocab_size=600, special_tokens=["<unk>", "<|endoftext|>", "<|im_start|>",
                                                                  "<|im_end|>"],
                                  initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
    corpus = ["def f(x):\n    return x\n", "Напиши функцию на Python", "Write a function", "import os"] * 50
    tok.train_from_iterator(corpus, trainer)
    fast = PreTrainedTokenizerFast(tokenizer_object=tok, unk_token="<unk>", eos_token="<|im_end|>",
                                   pad_token="<|endoftext|>")
    fast.chat_template = CHATML
    fast.save_pretrained(path)
    cfg = Qwen2Config(vocab_size=fast.vocab_size + 10, hidden_size=64, intermediate_size=128, num_hidden_layers=2,
                      num_attention_heads=4, num_key_value_heads=2, max_position_embeddings=2048,
                      eos_token_id=fast.convert_tokens_to_ids("<|im_end|>"),
                      pad_token_id=fast.convert_tokens_to_ids("<|endoftext|>"))
    model = Qwen2ForCausalLM(cfg)
    model.generation_config = GenerationConfig(
        do_sample=True, temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.05,
        eos_token_id=[fast.convert_tokens_to_ids("<|im_end|>"), fast.convert_tokens_to_ids("<|endoftext|>")],
        pad_token_id=fast.convert_tokens_to_ids("<|endoftext|>"))
    model.save_pretrained(path)


def test_backend_runs_and_only_temperature_is_applied():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        _tiny_model(d / "m")
        be = TransformersBackend(str(d / "m"), quantize=False, dtype=torch.float32)
        prompts = ["Write a function `f(x)`.", "Напиши функцию `f(x)`, которая возвращает x."]
        with SamplingAudit() as audit:
            res = be.generate(prompts, temperature=0.2, seed=1, max_new_tokens=8)
        assert len(res) == 2 and all(r["n_new_tokens"] <= 8 for r in res)
        assert audit.unexpected() == [], audit.created
        assert any(n == "TemperatureLogitsWarper" for n, _ in audit.created), audit.created
        with SamplingAudit() as audit_hi:
            be.generate(prompts, temperature=1.0, seed=1, max_new_tokens=8)
        assert audit_hi.unexpected() == [], audit_hi.created
        # same seed and batch -> identical output (reproducibility of a batch)
        a = be.generate(prompts, temperature=1.0, seed=7, max_new_tokens=8)
        b = be.generate(prompts, temperature=1.0, seed=7, max_new_tokens=8)
        assert [x["response"] for x in a] == [x["response"] for x in b]
        # runner: one batch written to JSONL and skipped on resume
        design = design_table()
        out = d / "gen.jsonl"
        from llmsec import config
        old = config.MAX_NEW_TOKENS
        config.MAX_NEW_TOKENS = 4
        try:
            n1 = run_generation(design, "small", be, out, log=lambda *_: None, limit_batches=1)
            n2 = run_generation(design, "small", be, out, log=lambda *_: None, limit_batches=1)
        finally:
            config.MAX_NEW_TOKENS = old
        assert n1 == 50 and n2 == 0 and len(load_records(out)) == 50
