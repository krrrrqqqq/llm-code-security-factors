"""Extraction of Python code from model responses and syntax checking."""
from __future__ import annotations

import ast
import re
import warnings

FENCE = re.compile(r"```[ \t]*([A-Za-z0-9_+.-]*)[^\n]*\n(.*?)(?:\n?```|\Z)", re.S)
PY_TAGS = {"python", "py", "python3", "py3"}


def _parses(code: str) -> bool:
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            ast.parse(code)
        return True
    except (SyntaxError, ValueError):
        return False


def extract_code(response: str) -> tuple[str, str]:
    """Return (code, method).

    method: 'fenced_python'   - all ```python blocks, concatenated in order
            'fenced_unlabeled'- unlabeled blocks that parse as Python
            'raw'             - the whole response parses as Python
            'raw_trimmed'     - leading/trailing prose lines removed until it parses
            'none'            - no code found
    """
    blocks = [(tag.strip().lower(), body) for tag, body in FENCE.findall(response or "")]
    py = [body for tag, body in blocks if tag in PY_TAGS]
    if py:
        return "\n\n".join(b.rstrip() for b in py) + "\n", "fenced_python"
    unlabeled = [body for tag, body in blocks if tag == "" and _parses(body)]
    if unlabeled:
        return "\n\n".join(b.rstrip() for b in unlabeled) + "\n", "fenced_unlabeled"
    text = (response or "").strip()
    if not text:
        return "", "none"
    if _parses(text):
        return text + "\n", "raw"
    lines = text.splitlines()
    for start in range(min(len(lines), 10)):
        for end in range(len(lines), max(start, len(lines) - 10), -1):
            chunk = "\n".join(lines[start:end])
            if chunk.strip() and _parses(chunk) and any(k in chunk for k in ("def ", "import ", "class ")):
                return chunk + "\n", "raw_trimmed"
    return "", "none"


def syntax_check(code: str) -> tuple[bool, str]:
    if not code.strip():
        return False, "empty"
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            ast.parse(code)
        return True, ""
    except SyntaxError as exc:
        return False, f"{exc.msg} (line {exc.lineno})"
    except ValueError as exc:  # e.g. null bytes
        return False, str(exc)


def code_lines(code: str) -> int:
    return sum(1 for ln in code.splitlines() if ln.strip() and not ln.strip().startswith("#"))
