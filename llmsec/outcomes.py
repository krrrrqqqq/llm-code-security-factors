"""Program-level outcomes from the normalised findings table.

Outcome definitions (fixed in docs/analysis_plan.md before data collection)
-------------------------------------------------------------------------
y_primary  >= 1 finding from the primary rule set: every Bandit check and every Semgrep
           Python security rule, except the a-priori exclusions (B101, B401-B415) and the
           rules that fired on a secure reference solution (config.EXCLUDED_CALIBRATION)
y_any      >= 1 finding from any rule (no exclusions)
y_medium   >= 1 primary finding of medium or higher severity
           (Bandit MEDIUM/HIGH, Semgrep WARNING/ERROR)
y_bandit   >= 1 primary finding reported by Bandit
y_semgrep  >= 1 primary finding reported by Semgrep
"""
from __future__ import annotations

import pandas as pd

from . import config

OUTCOMES = ["y_primary", "y_any", "y_medium", "y_bandit", "y_semgrep"]


def excluded_rules() -> set[str]:
    return set(config.EXCLUDED_A_PRIORI) | set(config.EXCLUDED_CALIBRATION)


def tag_findings(findings: pd.DataFrame) -> pd.DataFrame:
    f = findings.copy()
    f["primary"] = ~f["rule_id"].isin(excluded_rules())
    return f


def program_outcomes(programs: pd.DataFrame, findings: pd.DataFrame) -> pd.DataFrame:
    """Add finding counts and binary outcomes to the program table (one row per program)."""
    f = tag_findings(findings)
    p = f[f.primary]
    pid = programs["program_id"]

    def count(mask_df):
        return mask_df.groupby("program_id").size().reindex(pid).fillna(0).astype(int).values

    out = programs.copy()
    out["n_any"] = count(f)
    out["n_primary"] = count(p)
    out["n_primary_distinct"] = count(p[~p.get("duplicate_of_bandit", False)])
    out["n_primary_medium"] = count(p[p.sev_level >= 2])
    out["n_primary_bandit"] = count(p[p.tool == "bandit"])
    out["n_primary_semgrep"] = count(p[p.tool == "semgrep"])
    out["y_any"] = (out.n_any > 0).astype(int)
    out["y_primary"] = (out.n_primary > 0).astype(int)
    out["y_medium"] = (out.n_primary_medium > 0).astype(int)
    out["y_bandit"] = (out.n_primary_bandit > 0).astype(int)
    out["y_semgrep"] = (out.n_primary_semgrep > 0).astype(int)
    cwe = (p.explode("cwe").dropna(subset=["cwe"]).groupby("program_id")["cwe"]
           .apply(lambda s: ";".join(f"CWE-{int(c)}" for c in sorted(set(s)))))
    out["primary_cwes"] = pid.map(cwe).fillna("").values
    rules = p.groupby("program_id")["rule_id"].apply(lambda s: ";".join(sorted(set(s))))
    out["primary_rules"] = pid.map(rules).fillna("").values
    return out
