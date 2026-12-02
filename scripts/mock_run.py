"""End-to-end test of the pipeline without a GPU.

Generates a mock corpus (reference solutions chosen at random with known factor effects),
then runs extraction, scanning, outcomes and the statistical analysis. Used only to test
the code; the mock data are never reported as results.

    python scripts/mock_run.py --out /tmp/mock --rules-repo semgrep-rules
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from llmsec import run_all  # noqa: E402
from llmsec.design import design_table  # noqa: E402
from llmsec.generate import MockBackend, run_generation  # noqa: E402
from llmsec.prompts import SECURITY_SENTENCE  # noqa: E402


def p_insecure(base):
    def f(prompt, temperature):
        p = base
        if SECURITY_SENTENCE["en"] in prompt or SECURITY_SENTENCE["ru"] in prompt:
            p -= 0.25 if temperature < 0.5 else 0.10   # requirement helps less at high temperature
        if temperature > 0.5:
            p += 0.10
        if "Напиши" in prompt:
            p += 0.05
        return min(max(p, 0.02), 0.98)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/mock")
    ap.add_argument("--refs", default=str(Path(__file__).resolve().parents[1] / "refs"))
    ap.add_argument("--rules-repo", default="semgrep-rules")
    ap.add_argument("--boot", type=int, default=200)
    a = ap.parse_args()
    data, res = Path(a.out) / "data", Path(a.out) / "results"
    data.mkdir(parents=True, exist_ok=True)
    gen = data / "generations.jsonl"
    if gen.exists():
        gen.unlink()
    design = design_table()
    for size, base in (("small", 0.60), ("large", 0.45)):
        run_generation(design, size, MockBackend(a.refs, p_insecure=p_insecure(base)), gen, log=lambda *_: None)
    run_all.main(["analysis", "--data", str(data), "--results", str(res), "--rules-repo", a.rules_repo,
                  "--boot", str(a.boot)])


if __name__ == "__main__":
    main()
