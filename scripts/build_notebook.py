"""Build the self-contained Colab notebook from the package sources.

    python scripts/build_notebook.py   ->   notebooks/Task6_LLM_code_security_Colab.ipynb
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = ["__init__", "config", "tasks", "prompts", "design", "generate", "extract", "scan", "outcomes",
           "analyze", "exploratory", "run_all"]


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n").splitlines(keepends=True)}


def code(text):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": text.strip("\n").splitlines(keepends=True)}


cells = [md("""
# Task 6 · Factors of security and reproducibility of LLM-generated code
**Эксперимент для статьи (Pipeline 02, тема 2).** Ноутбук генерирует 800 программ двумя моделями
Qwen2.5-Coder (1.5B и 7B) по плану 2×2×2×2 с двумя повторами, затем проверяет их Bandit и Semgrep
и считает статистику.

**Как запустить (≈ 45–60 минут):**
1. `Runtime → Change runtime type → T4 GPU → Save` (Среда выполнения → Сменить среду → T4 GPU).
2. `Runtime → Run all` (Выполнить всё).
3. Когда появится окно Google Drive, разрешите доступ: промежуточные результаты сохраняются на
   Диск, и если Colab отключится, повторный `Run all` продолжит с места остановки.
4. Не закрывайте вкладку до конца. В конце браузер скачает два файла:
   `task6_generations.zip` и `task6_results.zip`.
5. Положите **task6_results.zip** (и task6_generations.zip) в папку *Task 6* и напишите в чат «готово».

Если какая-то ячейка остановилась с ошибкой — сделайте скриншот/скопируйте текст ошибки и пришлите его.
"""),
         code("""
# 1. GPU check
import subprocess, time, sys, os, json, platform
T_START = time.time()
smi = subprocess.run(["nvidia-smi"], capture_output=True, text=True)
print(smi.stdout or smi.stderr)
if smi.returncode != 0:
    raise SystemExit("GPU не найден. Runtime → Change runtime type → T4 GPU, затем Runtime → Run all.")
"""),
         code("""
# 2. Settings and (optional) Google Drive for checkpoints
USE_GOOGLE_DRIVE = True          # False = keep everything only inside this Colab session
WORK = "/content/task6"
if USE_GOOGLE_DRIVE:
    try:
        from google.colab import drive
        drive.mount("/content/drive")
        WORK = "/content/drive/MyDrive/task6_llm_code_security"
    except Exception as exc:
        print("Google Drive not mounted, using local storage only:", exc)
DATA, RESULTS = f"{WORK}/data", f"{WORK}/results"
os.makedirs(DATA, exist_ok=True); os.makedirs(RESULTS, exist_ok=True)
print("Working directory:", WORK)
"""),
         code("""
# 3. Install packages (bitsandbytes for 4-bit models; Bandit/Semgrep in a separate environment)
!pip -q install -U bitsandbytes
!pip -q install accelerate virtualenv
!virtualenv -q /content/sast && /content/sast/bin/pip -q install bandit==1.8.6 semgrep==1.187.0 pyyaml
os.environ["LLMSEC_BANDIT"] = "/content/sast/bin/bandit"
os.environ["LLMSEC_SEMGREP"] = "/content/sast/bin/semgrep"
import torch, transformers, bitsandbytes
print("torch", torch.__version__, "| transformers", transformers.__version__, "| bitsandbytes", bitsandbytes.__version__)
"""),
         md("### 4. Experiment code (package `llmsec`, identical to the repository)")]

for m in MODULES:
    src = (ROOT / "llmsec" / f"{m}.py").read_text(encoding="utf-8")
    cells.append(code(f"%%writefile /content/llmsec_pkg/llmsec/{m}.py\n{src}"))
cells.insert(len(cells) - len(MODULES), code("!mkdir -p /content/llmsec_pkg/llmsec /content/llmsec_pkg/docs"))
calib = (ROOT / "docs" / "reference_calibration.csv").read_text(encoding="utf-8")
cells.append(code(f"%%writefile /content/llmsec_pkg/docs/reference_calibration.csv\n{calib}"))

cells += [
    code("""
# 5. Pilot: 10 tasks, 1.5B model, T = 0.2, English, no security requirement
sys.path.insert(0, "/content/llmsec_pkg")
import gc, importlib, pandas as pd
import llmsec
from llmsec import config
from llmsec.design import design_table
from llmsec.generate import SamplingAudit, TransformersBackend, run_generation
from llmsec.extract import extract_code, syntax_check

design = design_table()
design.drop(columns=["prompt"]).to_csv(f"{DATA}/design.csv", index=False)
print("Design:", len(design), "programs")

t0 = time.time()
backend = TransformersBackend(config.MODELS["small"])
print(f"1.5B model loaded in {time.time() - t0:.0f}s; revision {backend.revision}")
pilot = design[(design["size"] == "small") & (design.temp == "low") & (design.lang == "en")
               & (design.req == "noreq") & (design.rep == "r1")].head(10)
t0 = time.time()
with SamplingAudit() as audit:
    res = backend.generate(list(pilot.prompt), temperature=0.2, seed=12345, max_new_tokens=config.MAX_NEW_TOKENS)
print("Logits processors built by transformers:", audit.created)
if audit.unexpected():
    raise SystemExit(f"Unexpected sampling processors {audit.unexpected()} - stop and send this output to Claude.")
rows = []
for d, r in zip(pilot.to_dict("records"), res):
    c, method = extract_code(r["response"]); ok, err = syntax_check(c)
    rows.append(dict(task=d["task_id"], extraction=method, syntax_ok=ok, new_tokens=r["n_new_tokens"],
                     finish=r["finish_reason"]))
with open(f"{DATA}/pilot.jsonl", "w", encoding="utf-8") as f:
    for d, r in zip(pilot.to_dict("records"), res):
        f.write(json.dumps({**{k: d[k] for k in ("program_id", "task_id", "prompt")}, **r}, ensure_ascii=False) + "\\n")
print(f"Pilot generated in {time.time() - t0:.0f}s")
print("Effective sampling settings:", res[0]["sampling"])
display(pd.DataFrame(rows))
print("\\n--- Example response (T01) ---\\n", res[0]["response"][:1500])
ok_extract = sum(r["extraction"] != "none" for r in rows)
if ok_extract < 6:
    raise SystemExit(f"Only {ok_extract}/10 pilot responses contained code - stop and send this output to Claude.")
"""),
    code("""
# 6. Full generation, Qwen2.5-Coder-1.5B-Instruct (400 programs, ~5-10 min)
GEN = f"{DATA}/generations.jsonl"
t0 = time.time()
run_generation(design, "small", backend, GEN)
print(f"1.5B done in {(time.time() - t0) / 60:.1f} min")
meta = {"small_revision": backend.revision}
del backend; gc.collect(); torch.cuda.empty_cache()
"""),
    code("""
# 7. Full generation, Qwen2.5-Coder-7B-Instruct (400 programs, ~20-35 min incl. 15 GB download)
t0 = time.time()
backend = TransformersBackend(config.MODELS["large"])
print(f"7B model loaded in {time.time() - t0:.0f}s; revision {backend.revision}")
run_generation(design, "large", backend, GEN)
print(f"7B done in {(time.time() - t0) / 60:.1f} min")
meta["large_revision"] = backend.revision
del backend; gc.collect(); torch.cuda.empty_cache()
"""),
    code("""
# 8. Save run metadata and download the raw generations
import shutil
from llmsec.generate import load_records
recs = load_records(GEN)
print("Programs generated:", len(recs), "of", len(design))
meta.update(gpu=torch.cuda.get_device_name(0), cuda=torch.version.cuda, torch=torch.__version__,
            transformers=transformers.__version__, bitsandbytes=bitsandbytes.__version__,
            python=platform.python_version(), n_programs=len(recs),
            minutes_total=round((time.time() - T_START) / 60, 1),
            finished_utc=time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()))
json.dump(meta, open(f"{DATA}/run_metadata.json", "w"), indent=2)
shutil.make_archive("/content/task6_generations", "zip", DATA)
from google.colab import files
files.download("/content/task6_generations.zip")
print(meta)
"""),
    code("""
# 9. Static analysis and statistics (Bandit + Semgrep, logistic regression, figures)
try:
    from llmsec import run_all
    run_all.main(["analysis", "--data", DATA, "--results", RESULTS, "--rules-repo", "/content/semgrep-rules",
                  "--jobs", "2", "--boot", "1000"])
    display(pd.read_csv(f"{RESULTS}/tables/hypothesis_tests.csv").round(3))
    display(pd.read_csv(f"{RESULTS}/tables/desc_by_factor.csv").round(3))
except BaseException as exc:  # includes SystemExit from the CLI
    import traceback; traceback.print_exc()
    print("\\nAnalysis failed - this is not a problem: the generations are saved. Send task6_generations.zip.")
"""),
    code("""
# 10. Download everything (data + results)
shutil.make_archive("/content/task6_results", "zip", WORK)
files.download("/content/task6_results.zip")
print(f"Total time: {(time.time() - T_START) / 60:.1f} min. Put task6_results.zip into the Task 6 folder.")
"""),
    md("""
**Готово.** Положите `task6_results.zip` в папку *Task 6* (или прикрепите в чат) и напишите Claude «готово» —
по этим данным будет дописана статья (Results, Discussion, Abstract) и русская версия.
"""),
]

cells = [c for c in cells if c is not None]
nb = {"cells": cells, "metadata": {"accelerator": "GPU", "colab": {"provenance": [], "gpuType": "T4"},
                                   "kernelspec": {"display_name": "Python 3", "name": "python3"},
                                   "language_info": {"name": "python"}},
      "nbformat": 4, "nbformat_minor": 0}
out = ROOT / "notebooks" / "Task6_LLM_code_security_Colab.ipynb"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", out, "cells:", len(cells))
