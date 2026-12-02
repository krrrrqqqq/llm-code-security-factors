"""Command-line entry point.

    python -m llmsec.run_all generate --size small        # needs a GPU (Colab T4)
    python -m llmsec.run_all generate --size large
    python -m llmsec.run_all analysis                     # extract -> scan -> outcomes -> statistics
                                                          # -> exploratory analyses

``analysis`` is the one-command reproduction of every table and figure from
data/generations.jsonl. Paths can be changed with --data / --results / --rules-repo.
"""
from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
from pathlib import Path

import pandas as pd

from . import config
from .design import design_table


def _git_rules(rules_repo: Path) -> Path:
    """Check out the pinned commit of semgrep-rules (shallow fetch of one commit)."""
    if (rules_repo / "python").exists():
        return rules_repo
    rules_repo.mkdir(parents=True, exist_ok=True)
    cmds = [["git", "init", "-q"], ["git", "remote", "add", "origin", config.SEMGREP_RULES_REPO],
            ["git", "fetch", "-q", "--depth", "1", "origin", config.SEMGREP_RULES_COMMIT],
            ["git", "checkout", "-q", "FETCH_HEAD"]]
    for c in cmds:
        subprocess.run(c, cwd=rules_repo, check=True)
    return rules_repo


def cmd_generate(args):
    from .generate import TransformersBackend, run_generation
    design = design_table()
    out = Path(args.data) / "generations.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    backend = TransformersBackend(config.MODELS[args.size])
    n = run_generation(design, args.size, backend, out, limit_batches=args.limit_batches)
    print(f"{n} new programs written to {out}")


def cmd_extract(args):
    from .extract import code_lines, extract_code, syntax_check
    from .generate import load_records
    data = Path(args.data)
    recs = load_records(data / "generations.jsonl")
    design = design_table()
    missing = set(design.program_id) - set(recs)
    if missing and not args.allow_missing:
        raise SystemExit(f"{len(missing)} programs of the design are missing in generations.jsonl")
    corpus = data / "corpus"
    corpus.mkdir(parents=True, exist_ok=True)
    rows = []
    for d in design.to_dict("records"):
        r = recs.get(d["program_id"])
        if r is None:
            continue
        code, method = extract_code(r["response"])
        ok, err = syntax_check(code)
        (corpus / f"{d['program_id']}.py").write_text(code, encoding="utf-8")
        rows.append(dict(d, code=code, extract_method=method, syntax_ok=int(ok), syntax_error=err,
                         code_lines=code_lines(code), finish_reason=r.get("finish_reason", ""),
                         n_new_tokens=r.get("n_new_tokens", 0), seed=r.get("seed"),
                         model_revision=r.get("model_revision", "")))
    programs = pd.DataFrame(rows)
    programs.to_csv(data / "programs.csv", index=False)
    print(f"extracted {len(programs)} programs; syntax OK: {programs.syntax_ok.mean():.1%}; "
          f"methods: {programs.extract_method.value_counts().to_dict()}")


def cmd_scan(args):
    from .scan import build_semgrep_rules, scan_directory, tool_versions
    data, res = Path(args.data), Path(args.results)
    res.mkdir(parents=True, exist_ok=True)
    rules_repo = _git_rules(Path(args.rules_repo))
    rule_ids = build_semgrep_rules(rules_repo, res / "semgrep_python_security.yaml")
    findings, errors = scan_directory(data / "corpus", res / "semgrep_python_security.yaml", res / "raw",
                                      jobs=args.jobs)
    findings.to_csv(res / "findings.csv", index=False)
    errors.to_csv(res / "scan_errors.csv", index=False)
    meta = dict(tool_versions(), semgrep_rules_commit=config.SEMGREP_RULES_COMMIT,
                semgrep_rules_selected=len(rule_ids), python=platform.python_version())
    (res / "scan_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"{len(findings)} findings, {len(errors)} scan errors; {meta}")


def cmd_outcomes(args):
    from .outcomes import program_outcomes
    data, res = Path(args.data), Path(args.results)
    programs = pd.read_csv(data / "programs.csv", keep_default_na=False, na_values=[""])
    findings = pd.read_csv(res / "findings.csv", keep_default_na=False, na_values=[""])
    findings["cwe"] = findings["cwe"].apply(lambda s: [int(c) for c in str(s).strip("[]").split(",") if c.strip()])
    out = program_outcomes(programs, findings)
    out.to_csv(res / "programs_outcomes.csv", index=False)
    print(out[["y_primary", "y_any", "y_medium", "y_bandit", "y_semgrep"]].mean().round(3).to_dict())


def cmd_analyze(args):
    from .analyze import run
    res = Path(args.results)
    summary = run(res / "programs_outcomes.csv", res / "findings.csv", res, boot_b=args.boot)
    print(json.dumps({k: summary[k] for k in ("n_programs", "epv")}, indent=1))
    print(pd.DataFrame(summary["primary_model"])[["label", "OR", "OR_lo", "OR_hi", "p"]]
          .round(3).to_string(index=False))
    print(pd.DataFrame(summary["hypotheses"]).round(3).to_string(index=False))


def cmd_exploratory(args):
    from .exploratory import run
    run(Path(args.results), Path(args.docs))


def cmd_analysis(args):
    cmd_extract(args)
    cmd_scan(args)
    cmd_outcomes(args)
    cmd_analyze(args)
    cmd_exploratory(args)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stage", choices=["generate", "extract", "scan", "outcomes", "analyze", "exploratory",
                                      "analysis"])
    ap.add_argument("--size", choices=list(config.MODELS), help="model for the generate stage")
    ap.add_argument("--data", default="data")
    ap.add_argument("--results", default="results")
    ap.add_argument("--rules-repo", default="semgrep-rules")
    ap.add_argument("--docs", default=str(Path(__file__).resolve().parents[1] / "docs"),
                    help="folder with reference_calibration.csv")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--boot", type=int, default=1000, help="cluster-bootstrap resamples")
    ap.add_argument("--limit-batches", type=int, default=None)
    ap.add_argument("--allow-missing", action="store_true")
    args = ap.parse_args(argv)
    {"generate": cmd_generate, "extract": cmd_extract, "scan": cmd_scan, "outcomes": cmd_outcomes,
     "analyze": cmd_analyze, "exploratory": cmd_exploratory, "analysis": cmd_analysis}[args.stage](args)


if __name__ == "__main__":
    sys.exit(main())
