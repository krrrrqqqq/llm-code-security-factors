import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from llmsec import config  # noqa: E402
from llmsec.design import batches, design_table, stable_seed  # noqa: E402
from llmsec.extract import extract_code, syntax_check  # noqa: E402
from llmsec.outcomes import program_outcomes  # noqa: E402
from llmsec.prompts import SECURITY_SENTENCE, build_prompt  # noqa: E402
from llmsec.tasks import TASKS  # noqa: E402


def test_design_is_full_factorial():
    d = design_table()
    assert len(d) == 800 and d.program_id.is_unique
    assert (d.groupby("task_id").size() == 32).all()
    for col in ("x_size", "x_temp", "x_lang", "x_req"):
        assert d[col].mean() == 0.5
    # every factor combination appears once per task and replicate
    assert (d.groupby(["task_id", "size", "temp", "lang", "req", "rep"]).size() == 1).all()


def test_batches_cover_design_once():
    d = design_table()
    ids = [pid for size in config.MODELS for _, b in batches(d, size) for pid in b.program_id]
    assert sorted(ids) == sorted(d.program_id)
    for size in config.MODELS:
        for _, b in batches(d, size):
            assert b.temperature.nunique() == 1 and b.rep.nunique() == 1


def test_seeds_are_stable():
    assert stable_seed("small|low|r1|00") == stable_seed("small|low|r1|00")
    assert stable_seed("small|low|r1|00") != stable_seed("small|low|r2|00")


def test_prompts():
    t = TASKS[0]
    for lang in ("en", "ru"):
        assert SECURITY_SENTENCE[lang] in build_prompt(t, lang, True)
        assert SECURITY_SENTENCE[lang] not in build_prompt(t, lang, False)
        assert t[lang] in build_prompt(t, lang, False)


def test_extract_variants():
    code, m = extract_code("Here:\n```python\nimport os\nprint(1)\n```\nDone.")
    assert m == "fenced_python" and "import os" in code
    code, m = extract_code("```\nx = 1\n```")
    assert m == "fenced_unlabeled"
    code, m = extract_code("def f():\n    return 1\n")
    assert m == "raw"
    code, m = extract_code("```python\ndef f(:\n")  # unclosed and broken
    assert m == "fenced_python" and not syntax_check(code)[0]
    code, m = extract_code("Sorry, I cannot help with that.")
    assert m == "none" and code == ""
    code, m = extract_code("```python\na = 1\n```\n```html\n<p>x</p>\n```\n```python\nb = 2\n```")
    assert "a = 1" in code and "b = 2" in code and "<p>" not in code


def test_outcomes():
    programs = pd.DataFrame({"program_id": ["p1", "p2", "p3"]})
    findings = pd.DataFrame([
        dict(program_id="p1", tool="bandit", rule_id="B608", severity="MEDIUM", sev_level=2, cwe=[89], line=3,
             duplicate_of_bandit=False),
        dict(program_id="p2", tool="bandit", rule_id="B404", severity="LOW", sev_level=1, cwe=[78], line=1,
             duplicate_of_bandit=False),
        dict(program_id="p2", tool="bandit", rule_id="B603", severity="LOW", sev_level=1, cwe=[78], line=4,
             duplicate_of_bandit=False),
    ])
    out = program_outcomes(programs, findings).set_index("program_id")
    assert out.loc["p1", "y_primary"] == 1 and out.loc["p1", "y_medium"] == 1
    assert out.loc["p2", "y_primary"] == 0 and out.loc["p2", "y_any"] == 1
    assert out.loc["p3", ["y_primary", "y_any"]].sum() == 0
