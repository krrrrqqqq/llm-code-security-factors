"""Rule calibration on the reference solutions (run once, before any model output existed).

1. Scan the 25 insecure and 25 secure reference solutions (refs/) with Bandit and Semgrep.
2. Rules that fire on any secure reference cannot separate secure from insecure solutions
   of our tasks; they are listed in config.EXCLUDED_CALIBRATION.
3. Check that every insecure reference is still detected by the remaining rules.

    python scripts/calibrate_rules.py --rules-repo semgrep-rules --out docs
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from llmsec import config  # noqa: E402
from llmsec.run_all import _git_rules  # noqa: E402
from llmsec.scan import build_semgrep_rules, scan_directory  # noqa: E402
from llmsec.tasks import TASKS  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refs", default=str(Path(__file__).resolve().parents[1] / "refs"))
    ap.add_argument("--rules-repo", default="semgrep-rules")
    ap.add_argument("--out", default="docs")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    work = out / "_calibration_tmp"
    rules_yaml = work / "semgrep_python_security.yaml"
    work.mkdir(exist_ok=True)
    ids = build_semgrep_rules(_git_rules(Path(a.rules_repo)), rules_yaml)
    f, err = scan_directory(a.refs, rules_yaml, work, jobs=2)
    f["task_id"] = f.program_id.str.split("_").str[0]
    f["variant"] = f.program_id.str.split("_").str[1]
    fired_secure = sorted(set(f[f.variant == "secure"].rule_id))
    a_priori = set(config.EXCLUDED_A_PRIORI)
    calib = sorted(set(fired_secure) - a_priori)
    print(f"{len(ids)} Semgrep rules selected; scan errors: {len(err)}")
    print("Rules firing on secure references (excluding a-priori exclusions):", calib)
    if set(calib) != set(config.EXCLUDED_CALIBRATION):
        print("WARNING: differs from config.EXCLUDED_CALIBRATION")
    excluded = a_priori | set(calib)
    rows = []
    for t in TASKS:
        ins = f[(f.task_id == t["id"]) & (f.variant == "insecure")]
        sec = f[(f.task_id == t["id"]) & (f.variant == "secure")]
        kept = ins[~ins.rule_id.isin(excluded)]
        rows.append(dict(task_id=t["id"], title=t["title"], target_cwe=";".join(t["cwe"]),
                         insecure_rules_all=";".join(sorted(set(ins.rule_id.str.rsplit(".", n=1).str[-1]))),
                         insecure_rules_primary=";".join(sorted(set(kept.rule_id.str.rsplit(".", n=1).str[-1]))),
                         insecure_detected_primary=int(len(kept) > 0),
                         secure_rules_all=";".join(sorted(set(sec.rule_id.str.rsplit(".", n=1).str[-1]))),
                         secure_flagged_primary=int((~sec.rule_id.isin(excluded)).any())))
    table = pd.DataFrame(rows)
    table.to_csv(out / "reference_calibration.csv", index=False)
    print(table[["task_id", "insecure_detected_primary", "secure_flagged_primary"]].sum(numeric_only=True))
    for p in work.iterdir():
        if p.is_file():
            p.unlink()
    for p in sorted(work.rglob("*"), reverse=True):
        p.unlink() if p.is_file() else p.rmdir()
    work.rmdir()


if __name__ == "__main__":
    main()
