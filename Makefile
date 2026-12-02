.PHONY: analysis tables calibrate power test notebook lint

analysis:            ## one-command reproduction from data/generations.jsonl (incl. exploratory analyses)
	python -m llmsec.run_all analysis --data data --results results

tables:              ## print the paper tables (3-7) from results/tables
	python paper/make_tables.py --results results

calibrate:           ## rule calibration on the reference solutions
	python scripts/calibrate_rules.py --rules-repo semgrep-rules --out docs

power:               ## simulation-based power analysis
	python scripts/power_simulation.py --reps 1000

test:                ## unit tests + end-to-end run on mock data
	python -m pytest -q tests
	python scripts/mock_run.py --out /tmp/llmsec_mock --rules-repo semgrep-rules --boot 50

notebook:            ## rebuild the Colab notebook from the package sources
	python scripts/build_notebook.py

lint:
	ruff check llmsec scripts tests paper
