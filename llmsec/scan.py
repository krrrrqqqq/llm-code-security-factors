"""Static analysis of the generated programs with Bandit and Semgrep CE.

Both analyzers are run on a directory of ``<program_id>.py`` files. Their JSON
reports are normalised into one table of findings with the columns

    program_id, tool, rule_id, severity, sev_level, confidence, cwe, line, message

``sev_level`` puts both tools on one ordinal scale: Bandit LOW/MEDIUM/HIGH and
Semgrep INFO/WARNING/ERROR map to 1/2/3.
"""
from __future__ import annotations

import glob
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd
import yaml

SEMGREP_SEV = {"INFO": 1, "WARNING": 2, "ERROR": 3}
BANDIT_SEV = {"LOW": 1, "MEDIUM": 2, "HIGH": 3, "UNDEFINED": 1}
CWE_RE = re.compile(r"CWE-(\d+)")


# --------------------------------------------------------------------------- semgrep rules
def build_semgrep_rules(rules_repo: str | Path, out_yaml: str | Path) -> list[str]:
    """Collect every Python rule with ``metadata.category == security`` from a
    checkout of the semgrep-rules repository into one YAML file.

    Rule ids are prefixed with their path, as in the Semgrep registry
    (``python.flask.security.open-redirect.open-redirect``), so that ids are unique.
    """
    rules_repo = Path(rules_repo)
    selected, ids = [], []
    for f in sorted(glob.glob(str(rules_repo / "python" / "**" / "*.yaml"), recursive=True)):
        if f.endswith((".test.yaml", ".fixed.yaml")):
            continue
        try:
            doc = yaml.safe_load(Path(f).read_text(encoding="utf-8"))
        except yaml.YAMLError:
            continue
        rel = Path(f).relative_to(rules_repo).with_suffix("")
        prefix = ".".join(rel.parts)
        for rule in (doc or {}).get("rules", []):
            md = rule.get("metadata") or {}
            if md.get("category") != "security":
                continue
            rule = dict(rule)
            rule["id"] = f"{prefix}.{rule['id']}"
            if rule["id"] in ids:  # duplicate id inside one file: keep the first one
                continue
            selected.append(rule)
            ids.append(rule["id"])
    Path(out_yaml).write_text(yaml.safe_dump({"rules": selected}, sort_keys=False, allow_unicode=True),
                              encoding="utf-8")
    return ids


# --------------------------------------------------------------------------- runners
def _bin(name: str) -> str:
    """Executable of an analyzer: $LLMSEC_<NAME> if set (e.g. a separate virtualenv on Colab),
    else the one next to the running interpreter, else the one on PATH."""
    env = os.environ.get(f"LLMSEC_{name.upper()}")
    if env:
        return env
    cand = Path(sys.executable).parent / name
    return str(cand) if cand.exists() else name


def run_bandit(target_dir: str | Path, out_json: str | Path) -> dict:
    cmd = [_bin("bandit"), "-r", str(target_dir), "-f", "json", "-o", str(out_json), "-q"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode not in (0, 1):  # 1 = issues found
        raise RuntimeError(f"bandit failed ({proc.returncode}): {proc.stderr[-2000:]}")
    return json.loads(Path(out_json).read_text(encoding="utf-8"))


def run_semgrep(target_dir: str | Path, rules_yaml: str | Path, out_json: str | Path, jobs: int = 2) -> dict:
    # An empty .semgrepignore overrides Semgrep's default ignore list (which skips e.g. tests/).
    Path(target_dir, ".semgrepignore").write_text("", encoding="utf-8")
    env = dict(os.environ, SEMGREP_SEND_METRICS="off", SEMGREP_ENABLE_VERSION_CHECK="0")
    cmd = [_bin("semgrep"), "scan", "--config", str(rules_yaml), "--json", "--metrics=off",
           "--disable-version-check", "--no-git-ignore", "--timeout", "60", "--jobs", str(jobs),
           "--output", str(out_json), str(target_dir)]
    proc = subprocess.run(cmd, capture_output=True, text=True, env=env)
    if proc.returncode not in (0, 1) or not Path(out_json).exists():
        raise RuntimeError(f"semgrep failed ({proc.returncode}): {proc.stderr[-3000:]}")
    return json.loads(Path(out_json).read_text(encoding="utf-8"))


# --------------------------------------------------------------------------- normalisation
def _cwes(values) -> list[int]:
    if values is None:
        return []
    if isinstance(values, (str, dict)):
        values = [values]
    out = []
    for v in values:
        if isinstance(v, dict):
            v = v.get("id", "")
        out += [int(m) for m in CWE_RE.findall(str(v))] or ([int(v)] if str(v).isdigit() else [])
    return sorted(set(out))


def normalise(bandit_report: dict, semgrep_report: dict) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (findings, scan_errors)."""
    rows, errors = [], []
    for r in bandit_report.get("results", []):
        rows.append(dict(program_id=Path(r["filename"]).stem, tool="bandit", rule_id=r["test_id"],
                         rule_name=r.get("test_name", ""), severity=r["issue_severity"],
                         sev_level=BANDIT_SEV.get(r["issue_severity"], 1),
                         confidence=r.get("issue_confidence", ""),
                         cwe=_cwes([r.get("issue_cwe", {}).get("id", "")]),
                         line=int(r.get("line_number", 0)), message=r.get("issue_text", "")))
    for e in bandit_report.get("errors", []):
        errors.append(dict(program_id=Path(e.get("filename", "")).stem, tool="bandit",
                           error=str(e.get("reason", ""))[:300]))
    for r in semgrep_report.get("results", []):
        extra = r.get("extra", {})
        sev = extra.get("severity", "INFO")
        rows.append(dict(program_id=Path(r["path"]).stem, tool="semgrep", rule_id=r["check_id"],
                         rule_name=r["check_id"].rsplit(".", 1)[-1], severity=sev,
                         sev_level=SEMGREP_SEV.get(sev, 1),
                         confidence=(extra.get("metadata") or {}).get("confidence", ""),
                         cwe=_cwes((extra.get("metadata") or {}).get("cwe")),
                         line=int(r.get("start", {}).get("line", 0)), message=extra.get("message", "")[:300]))
    for e in semgrep_report.get("errors", []):
        path = e.get("path") or (e.get("spans") or [{}])[0].get("file", "")
        errors.append(dict(program_id=Path(path).stem if path else "", tool="semgrep",
                           error=str(e.get("message", e.get("type", "")))[:300]))
    cols = ["program_id", "tool", "rule_id", "rule_name", "severity", "sev_level", "confidence", "cwe",
            "line", "message"]
    findings = pd.DataFrame(rows, columns=cols)
    # remove the rule-id prefix of the temporary rules file path that semgrep may add
    if len(findings):
        findings["rule_id"] = findings["rule_id"].str.replace(r"^.*?(python\.)", r"\1", regex=True)
    return findings, pd.DataFrame(errors, columns=["program_id", "tool", "error"])


def mark_cross_tool_duplicates(findings: pd.DataFrame) -> pd.DataFrame:
    """Flag Semgrep findings that duplicate a Bandit finding (same program, line within 1, shared CWE).

    ``found_by`` is 'bandit', 'semgrep' or 'both'; duplicates keep the Bandit row as the
    representative and mark the Semgrep row with ``duplicate_of_bandit = True``.
    """
    f = findings.copy()
    f["found_by"] = f["tool"]
    f["duplicate_of_bandit"] = False
    if f.empty:
        return f
    b = f[f.tool == "bandit"]
    for idx, row in f[f.tool == "semgrep"].iterrows():
        cand = b[(b.program_id == row.program_id) & ((b.line - row.line).abs() <= 1)]
        for bidx, brow in cand.iterrows():
            if set(brow.cwe) & set(row.cwe):
                f.at[idx, "duplicate_of_bandit"] = True
                f.at[idx, "found_by"] = "both"
                f.at[bidx, "found_by"] = "both"
                break
    return f


def scan_directory(target_dir: str | Path, rules_yaml: str | Path, work_dir: str | Path,
                   jobs: int = 2) -> tuple[pd.DataFrame, pd.DataFrame]:
    work_dir = Path(work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    b = run_bandit(target_dir, work_dir / "bandit.json")
    s = run_semgrep(target_dir, rules_yaml, work_dir / "semgrep.json", jobs=jobs)
    findings, errors = normalise(b, s)
    return mark_cross_tool_duplicates(findings), errors


def tool_versions() -> dict:
    """Versions of the analyzers actually used (asks the executables themselves)."""
    out = {}
    env = dict(os.environ, SEMGREP_ENABLE_VERSION_CHECK="0", SEMGREP_SEND_METRICS="off")
    for name in ("bandit", "semgrep"):
        args = [_bin(name), "--version"] + (["--disable-version-check"] if name == "semgrep" else [])
        try:
            p = subprocess.run(args, capture_output=True, text=True, timeout=120, env=env)
            text = (p.stdout or p.stderr).strip().splitlines()
            out[name] = text[0] if text else "unknown"
        except Exception as exc:  # noqa: BLE001 - informative only
            out[name] = f"unknown ({type(exc).__name__})"
    return out
