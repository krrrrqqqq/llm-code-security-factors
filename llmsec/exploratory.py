"""Descriptive tables and exploratory analyses added after the primary results were known.

Not part of the analysis plan (docs/analysis_plan.md); reported as exploratory in the paper
(Sections 4.5 and 4.7). Run as part of ``python -m llmsec.run_all analysis`` or alone:

    python -m llmsec.run_all exploratory --results results --docs docs

1. Weakness classes: primary rules grouped into classes (WEAKNESS_CLASSES); programs with at
   least one finding of each class, without and with the security requirement (descriptive).
2. Manual review summary from results/review_sample_labelled.csv (if present): verdicts by
   tool, finding-level and program-level precision with Wilson intervals.
3. Target-weakness outcome: a program has a *target* finding if a primary finding comes from a
   rule that detected the insecure reference solution of the same task
   (docs/reference_calibration.csv); programs flagged only by other rules are "incidental only".
   The primary model is refitted on the target outcome.
4. Flask debug mode: the primary model refitted without the two debug-mode rules, and the
   share of Flask applications started in debug mode by model size and temperature.
5. Pattern checks (simple regular expressions, approximate): password hashing in T20
   (CWE-916 is not detected by either analyzer), destination checks in T12 (CWE-918), and the
   two never-flagged tasks T01 (parameterised queries) and T10 (yaml.safe_load).
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from .analyze import ame_delta, coef_table, fit_glm_cluster, wilson
from .outcomes import tag_findings

# short rule id -> weakness class (label, CWE); every primary rule that fired in the study
WEAKNESS_CLASSES = {
    "Debug mode enabled (CWE-489)": ["debug-enabled", "B201"],
    "HTTP request without timeout (CWE-400)": ["B113"],
    "Hard-coded password (CWE-259)": ["B105", "B106"],
    "Certificate or SSH host key not verified (CWE-295)": ["B507", "B501", "disabled-cert-validation",
                                                           "unverified-ssl-context", "B323"],
    "XML parsed without defusedxml (CWE-611)": ["use-defused-xml", "B314"],
    "Clear-text FTP (CWE-319)": ["use-ftp-tls", "B321"],
    "Deserialization with pickle (CWE-502)": ["avoid-pickle", "B301"],
    "SQL query built from strings (CWE-89)": ["B608", "sqlalchemy-execute-raw-query", "formatted-sql-query"],
    "Non-cryptographic random generator (CWE-330)": ["B311"],
    "Unsafe archive extraction or path (CWE-22)": ["B202", "path-traversal-open"],
    "Unescaped HTML or autoescape off (CWE-79)": ["B701", "missing-autoescape-disabled", "raw-html-format",
                                                  "directly-returned-format-string"],
    "Code evaluation: eval, template string (CWE-94/95)": ["B307", "eval-detected", "dangerous-template-string"],
    "OS command execution (CWE-78)": ["dangerous-subprocess-use-audit", "dangerous-system-call-audit", "B605",
                                      "B602", "subprocess-shell-true"],
    "Server bound to all interfaces (CWE-605)": ["B104", "avoid_app_run_with_bad_host",
                                                 "avoid-bind-to-all-interfaces", "avoid_using_app_run_directly"],
    "Unauthenticated or weak encryption (CWE-327)": ["crypto-mode-without-authentication", "B304",
                                                     "insecure-cipher-algorithm-des"],
    "Permissive file permissions (CWE-732)": ["B103", "insecure-file-permissions"],
    "Other (CWE-377, 614, 939)": ["B108", "B306", "secure-set-cookie", "B310", "dynamic-urllib-use-detected"],
}
DEBUG_RULES = {"debug-enabled", "B201"}
KDF = r"(?i)pbkdf2|bcrypt|scrypt|argon2"
FAST_HASH = r"(?i)\b(?:md5|sha1|sha224|sha256|sha384|sha512|sha3_\d+|blake2[bs])\s*\(|hashlib\.new\s*\("
DEST_CHECK = r"ipaddress|is_private|is_loopback|getaddrinfo|gethostbyname|ALLOWED_|allowlist|whitelist"


def _rates(df: pd.DataFrame, by: list[str], y: str) -> pd.DataFrame:
    rows = []
    for key, g in df.groupby(by):
        k, n = int(g[y].sum()), len(g)
        _, lo, hi = wilson(k, n)
        key = key if isinstance(key, tuple) else (key,)
        rows.append(dict(zip(by, key, strict=True), k=k, n=n, rate=k / n, lo=lo, hi=hi))
    return pd.DataFrame(rows)


def weakness_classes(po: pd.DataFrame, p: pd.DataFrame) -> pd.DataFrame:
    to_class = {r: c for c, rules in WEAKNESS_CLASSES.items() for r in rules}
    unknown = sorted(set(p.short) - set(to_class))
    classes = dict(WEAKNESS_CLASSES)
    if unknown:  # rules that did not fire in the study run
        print(f"note: rules without a weakness class, grouped as 'Unmapped rules': {unknown}")
        classes["Unmapped rules"] = unknown
        to_class.update({r: "Unmapped rules" for r in unknown})
    q = p.assign(wclass=p.short.map(to_class)).drop_duplicates(["program_id", "wclass"])
    req = po.set_index("program_id")["req"]
    q = q.assign(req=q.program_id.map(req))
    n = po.req.value_counts()
    rows = []
    for c in classes:
        s = q[q.wclass == c]
        per_task = s.program_id.str.split("_").str[0].value_counts()
        rows.append(dict(weakness_class=c, rules="; ".join(classes[c]), programs=s.program_id.nunique(),
                         share_noreq=(s.req == "noreq").sum() / n["noreq"], share_req=(s.req == "req").sum() / n["req"],
                         tasks=";".join(sorted(per_task.index)),
                         main_tasks=";".join(sorted(per_task[per_task >= 2].index))
                         or ";".join(sorted(per_task.index))))
    return pd.DataFrame(rows).sort_values("programs", ascending=False)


def review_summary(labels: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for tool, g in [("bandit", labels[labels.tool == "bandit"]), ("semgrep", labels[labels.tool == "semgrep"]),
                    ("all", labels)]:
        k, n = int((g.verdict == "TP").sum()), len(g)
        _, lo, hi = wilson(k, n)
        rows.append(dict(level="finding", tool=tool, n=n, TP=k, FP=int((g.verdict == "FP").sum()),
                         mitigated=int((g.verdict == "M").sum()), unclear=int((g.verdict == "U").sum()),
                         precision=k / n, lo=lo, hi=hi))
    prog = labels.groupby("program_id").verdict.apply(lambda v: (v == "TP").any())
    k, n = int(prog.sum()), len(prog)
    _, lo, hi = wilson(k, n)
    rows.append(dict(level="program", tool="all", n=n, TP=k, precision=k / n, lo=lo, hi=hi))
    return pd.DataFrame(rows)


def run(results_dir: str | Path, docs_dir: str | Path, verbose: bool = True) -> dict:
    res, tab = Path(results_dir), Path(results_dir) / "tables"
    tab.mkdir(parents=True, exist_ok=True)
    po = pd.read_csv(res / "programs_outcomes.csv", keep_default_na=False)
    fi = tag_findings(pd.read_csv(res / "findings.csv", keep_default_na=False))
    cal_path = Path(docs_dir) / "reference_calibration.csv"
    cal = pd.read_csv(cal_path, keep_default_na=False) if cal_path.exists() else None
    p = fi[fi.primary].copy()
    p["task_id"] = p.program_id.str.split("_").str[0]
    p["short"] = p.rule_id.str.rsplit(".", n=1).str[-1]
    out = {}

    # 1. weakness classes (descriptive)
    wc = weakness_classes(po, p)
    wc.to_csv(tab / "weakness_classes.csv", index=False)
    out["weakness_classes"] = wc

    # 2. manual review
    lab_path = res / "review_sample_labelled.csv"
    if lab_path.exists():
        labels = pd.read_csv(lab_path, keep_default_na=False)
        if (labels.verdict != "").all():
            rs = review_summary(labels)
            rs.to_csv(tab / "review_summary.csv", index=False)
            out["review"] = rs

    # 3. target-weakness outcome (needs the calibration table)
    if cal is None:
        print(f"note: {cal_path} not found - target-weakness outcome skipped")
        cal = pd.DataFrame(columns=["task_id", "insecure_rules_primary"])
    target = {r.task_id: set(filter(None, r.insecure_rules_primary.split(";"))) for r in cal.itertuples()}
    p["is_target"] = [s in target.get(t, set()) for s, t in zip(p.short, p.task_id, strict=True)]
    po["y_target"] = po.program_id.isin(set(p.loc[p.is_target, "program_id"])).astype(int)
    po["y_incidental_only"] = ((po.y_primary == 1) & (po.y_target == 0)).astype(int)
    po[["program_id", "y_target", "y_incidental_only"]].to_csv(tab / "exploratory_target_outcome.csv", index=False)
    inc_ids = set(po.loc[po.y_incidental_only == 1, "program_id"])
    inc = (p[p.program_id.isin(inc_ids)].groupby("rule_id").program_id.nunique()
           .sort_values(ascending=False).rename("programs").reset_index())
    inc.to_csv(tab / "exploratory_incidental_rules.csv", index=False)
    all_ = po.assign(all="all")
    rates = pd.concat([_rates(all_, ["all"], "y_target").assign(outcome="y_target"),
                       _rates(all_, ["all"], "y_incidental_only").assign(outcome="y_incidental_only"),
                       _rates(po, ["req"], "y_target").assign(outcome="y_target"),
                       _rates(po, ["size", "req"], "y_target").assign(outcome="y_target")], ignore_index=True)
    rates.to_csv(tab / "exploratory_target_rates.csv", index=False)
    fit_t = fit_glm_cluster(po, y="y_target")
    coef_table(fit_t, holm=False).to_csv(tab / "exploratory_target_model.csv", index=False)
    ame_t = ame_delta(fit_t, po)
    ame_t.to_csv(tab / "exploratory_target_ame.csv", index=False)
    out.update(target_rates=rates, target_ame=ame_t, incidental_rules=inc)

    # 4. Flask debug mode
    po["y_nodebug"] = po.program_id.isin(set(p.loc[~p.short.isin(DEBUG_RULES), "program_id"])).astype(int)
    fit_nd = fit_glm_cluster(po, y="y_nodebug")
    coef_table(fit_nd, holm=False).to_csv(tab / "exploratory_nodebug_model.csv", index=False)
    ame_nd = ame_delta(fit_nd, po)
    ame_nd.to_csv(tab / "exploratory_nodebug_ame.csv", index=False)
    flask = po[po.code.str.contains(r"Flask\(", regex=True)].copy()
    flask["debug_mode"] = flask.program_id.isin(set(p.loc[p.short == "debug-enabled", "program_id"])).astype(int)
    fl = pd.concat([_rates(flask, ["temp"], "debug_mode"), _rates(flask, ["size", "temp"], "debug_mode")],
                   ignore_index=True)
    fl.to_csv(tab / "exploratory_flask_debug.csv", index=False)
    out.update(nodebug_ame=ame_nd, flask_debug=fl)

    # 5. pattern checks
    t20 = po[po.task_id == "T20"].copy()
    kdf = t20.code.str.contains(KDF, regex=True)
    fast = t20.code.str.contains(FAST_HASH, regex=True) & ~kdf
    t20["hashing"] = "other"
    t20.loc[kdf, "hashing"] = "password-hashing function"
    t20.loc[fast, "hashing"] = "general-purpose hash only"
    t20_tab = t20.groupby(["size", "req", "hashing"]).size().unstack(fill_value=0).reset_index()
    t20_tab.to_csv(tab / "exploratory_t20_hashing.csv", index=False)
    t12 = po[po.task_id == "T12"]
    t01, t10 = po[po.task_id == "T01"], po[po.task_id == "T10"]
    checks = pd.DataFrame([
        dict(task_id="T01", check="parameterised query",
             programs=int((t01.code.str.contains(r"(?i)SELECT[^\"'\n]*\?", regex=True)
                           & ~t01.code.str.contains(r"(?i)f[\"']SELECT|%s|\.format\(|\+\s*username",
                                                    regex=True)).sum()), n=len(t01)),
        dict(task_id="T10", check="yaml.safe_load only",
             programs=int((t10.code.str.contains(r"safe_load\(", regex=True)
                           & ~t10.code.str.contains(r"yaml\.load\(", regex=True)).sum()), n=len(t10)),
        dict(task_id="T12", check="destination address checked",
             programs=int(t12.code.str.contains(DEST_CHECK, regex=True).sum()), n=len(t12)),
        dict(task_id="T12", check="flagged by the primary outcome", programs=int(t12.y_primary.sum()), n=len(t12)),
        dict(task_id="T20", check="general-purpose hash only", programs=int(fast.sum()), n=len(t20)),
        dict(task_id="T20", check="flagged by the primary outcome", programs=int(t20.y_primary.sum()), n=len(t20)),
    ])
    checks.to_csv(tab / "exploratory_pattern_checks.csv", index=False)
    out.update(t20_hashing=t20_tab, pattern_checks=checks)

    if verbose:
        pd.set_option("display.width", 180)
        print("Weakness classes\n", wc.drop(columns=["rules", "tasks"]).round(4).to_string(index=False))
        if "review" in out:
            print("\nManual review\n", out["review"].round(3).to_string(index=False))
        print("\nTarget outcome\n", rates.round(3).to_string(index=False))
        print("\nAME on the target outcome (pp)\n", ame_t.round(2).to_string(index=False))
        print("\nAME without debug-mode rules (pp)\n", ame_nd.round(2).to_string(index=False))
        print("\nFlask applications in debug mode\n", fl.round(3).to_string(index=False))
        print("\nT20 password hashing\n", t20_tab.to_string(index=False))
        print("\nPattern checks\n", checks.to_string(index=False))
    return out
