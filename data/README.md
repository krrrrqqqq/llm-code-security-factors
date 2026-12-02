# data/

Raw outputs of the experiment (Google Colab, NVIDIA T4, 1 December 2026; CC BY 4.0):

* `generations.jsonl` - one record per program: prompt, rendered chat prompt, raw response, seed, batch,
  model revision, token counts, finish reason, timestamp
* `pilot.jsonl` - the 10 pilot generations (1.5B, T = 0.2, English, no requirement)
* `design.csv` - the 800-program design
* `run_metadata.json` - GPU, CUDA, torch/transformers/bitsandbytes versions, model revisions, run time
* `programs.csv`, `corpus/*.py` - extracted code (rewritten by `python -m llmsec.run_all extract`)

The generated programs are analysed statically only. Do not run them: they may contain weaknesses
by design of the study.
