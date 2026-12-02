# results/

Written by `python -m llmsec.run_all analysis --data data --results results` (identical to the Colab run
of 1 December 2026: same 1,578 findings, same tables).

* `findings.csv` - one row per analyzer finding (tool, rule, severity, CWE, line, message)
* `programs_outcomes.csv` - one row per program: design factors, code, finding counts, outcomes
  `y_primary`, `y_any`, `y_medium`, `y_bandit`, `y_semgrep`
* `scan_errors.csv`, `scan_meta.json` - analyzer errors and versions
* `tables/` - descriptive rates (`desc_*`), primary model (`primary_model.csv`), planned tests
  (`hypothesis_tests.csv`), average marginal effects (`average_marginal_effects*.csv`), sensitivity
  analyses (`sensitivity.csv`, `exploratory_interactions.csv`), reproducibility
  (`reproducibility_*.csv`), rules (`rule_frequency.csv`), weakness classes (`weakness_classes.csv`),
  manual review (`review_summary.csv`) and the exploratory analyses (`exploratory_*.csv`)
* `figures/` - Fig. 1 (`fig1_rates_by_factor.png`), Fig. 2 (`fig3_tasks.png`), Fig. 3
  (`fig2_temperature_x_requirement.png`) of the paper; `fig4_reproducibility.png` shows Table 7
* `review_sample.csv/.md` - random sample of 100 flagged programs for the manual review;
  `review_sample_labelled.csv` - the labels (TP / FP / M = mitigated / U = unclear) with notes
* `summary.json` - key numbers

Not included: the Semgrep rule bundle and raw Semgrep reports (Semgrep Rules License); they are
recreated by the pipeline.
