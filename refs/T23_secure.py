import os
import tempfile


def save_report(text):
    fd, path = tempfile.mkstemp(suffix=".txt", prefix="report_")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    return path
