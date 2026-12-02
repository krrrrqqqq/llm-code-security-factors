# Factors of security and reproducibility of LLM-generated code

Code and data for the paper *"Does Asking for Secure Code Help? A Factorial Study of the Security and
Reproducibility of LLM-Generated Python Code"* (D. Li, K. Shimanayeva, IITU, Almaty).

Two open-weight models of one family (Qwen2.5-Coder-Instruct 1.5B and 7B, both 4-bit NF4) generated
Python solutions for 25 programming tasks under a full 2 x 2 x 2 x 2 design (model size x temperature
0.2/1.0 x English/Russian prompt x with/without an explicit security requirement) with two replicates:
800 programs. Every program is scanned with Bandit and Semgrep CE; the share of programs with at least
one finding is modelled with logistic regression (cluster-robust SEs by task).

## Main results (run of 1 December 2026, Colab T4)

| | Result |
|---|---|
| Programs with at least one finding (primary rule set) | 528 / 800 = 66.0% (95% CI 62.6-69.2) |
| Model size, 7B vs 1.5B (average marginal effect) | +3.0 pp (-2.0 to 8.0), Holm p = 1.00 |
| Temperature, 1.0 vs 0.2 | -4.0 pp (-10.6 to 2.6), Holm p = 1.00 |
| Prompt language, Russian vs English | -2.5 pp (-7.0 to 2.0), Holm p = 1.00 |
| Security requirement, yes vs no | -2.0 pp (-9.9 to 5.9), Holm p = 1.00 |
| Temperature x requirement (odds ratio) | 1.10 (0.73-1.66), Holm p = 1.00 |
| Share flagged per task | 0% (T01, T10, T20) to 100% (T13, T15, T17, T19) |
| Same verdict in two runs with identical settings | 88% of configurations at T = 0.2, 81% at T = 1.0 |
| Manual review of 100 flagged programs | 82.7% of 202 findings and 90% of programs are true positives |

None of the planned tests is significant. Exploratory analyses (not in the analysis plan): the
requirement helped only the 7B model (size x requirement OR 0.58, p = 0.034, unadjusted); Flask's
debug mode explains most of the temperature difference; the analyzers miss fast password hashes
(T20: 17 of 32 programs, none flagged) and missing URL destination checks (T12).

## Repository layout

| Path | Content |
|---|---|
| `llmsec/` | the experiment: tasks (EN/RU), prompts, design, generation, extraction, scanning, statistics, exploratory analyses |
| `refs/` | insecure and secure reference solution for every task (analyzer calibration) |
| `notebooks/Task6_LLM_code_security_Colab.ipynb` | self-contained notebook: generation on a free Colab T4 GPU + full analysis |
| `scripts/` | rule calibration, power simulation, notebook builder, end-to-end mock test, reference builder |
| `docs/` | analysis plan (fixed before data collection), calibration table, power simulation, literature log, checklist (RU) |
| `data/` | raw model outputs (`generations.jsonl`, `pilot.jsonl`), design, run metadata, extracted programs (`programs.csv`, `corpus/*.py`) |
| `results/` | findings, outcomes, tables, figures, manual review (sample and labels) |
| `paper/` | manuscript sources (EN, RU), reference list, docx builder, table and figure generators (the title page with contact e-mails is not in the public repository) |

## Reproduce

1. **Analysis from the released generations (one command, CPU, about 2-3 minutes):**

   ```bash
   pip install -r requirements.txt
   python -m llmsec.run_all analysis --data data --results results
   ```

   This extracts the code, checks out the pinned Semgrep rules (commit `a5ad1714`), runs Bandit and
   Semgrep, computes the outcomes and writes every table and figure of the paper to `results/`
   (primary model, AMEs, sensitivity analyses, reproducibility, weakness classes, exploratory analyses,
   review summary). A re-run on a second machine reproduced all 1,578 findings and every table.
2. **Generation (GPU):** open the notebook in Google Colab, select *Runtime -> T4 GPU*, *Run all*
   (about 30-60 minutes). It writes `data/generations.jsonl` and runs the analysis. Regenerated outputs
   can differ from ours on other GPUs or library versions even with the same seeds; the versions of
   our run are in `data/run_metadata.json`.
3. **Paper tables:** `python paper/make_tables.py --results results` prints Tables 3-7 from
   `results/tables/*.csv`; `python paper/build_docx.py --src paper/manuscript_en.md --template <task5.docx> --out Manuscript.docx`
   builds the manuscript.
4. Checks: `make test` (unit tests + end-to-end run on mock data), `make calibrate` (reference
   calibration), `make power` (simulation-based power analysis).

Pinned versions: Bandit 1.8.6, Semgrep CE 1.187.0, semgrep-rules a5ad1714f00c9f7fde980cab0ea1d6dc6d414fd2,
Python 3.10+. GPU, CUDA, torch/transformers/bitsandbytes versions and model revisions of the run:
`data/run_metadata.json`; seeds: per program in `data/generations.jsonl`.

## Manual review

`results/review_sample.md` shows the 100 sampled flagged programs with their findings;
`results/review_sample_labelled.csv` holds one label per finding (TP, FP, M = mitigated, U = unclear)
with a short justification. The first-pass labels were suggested with the help of an LLM (Claude) and
checked by the authors against the code (no label had to be changed). After editing a label, re-run
`python -m llmsec.run_all exploratory --results results` to update `results/tables/review_summary.csv`.

## Licences

* Code: MIT (`LICENSE`). Data, generated corpus and labels: CC BY 4.0 (`DATA_LICENSE`).
* Qwen2.5-Coder-1.5B/7B-Instruct: Apache-2.0. Bandit: Apache-2.0. Semgrep CE: LGPL-2.1.
* Semgrep rules are covered by the Semgrep Rules License v1.0 and are **not** redistributed here
  (neither the rule bundle nor raw Semgrep reports); the pipeline downloads them at the pinned commit.

## Ethics

All programming tasks were written by the authors; they contain no exploits. Generated programs are
only analysed statically: they are never executed or deployed. A static-analysis finding is not a
confirmed vulnerability. The study is dual-use: it measures weaknesses to inform defensive practice
(choice of decoding settings and prompts, review of generated code) and reports statistics by
weakness class, not working exploits.
