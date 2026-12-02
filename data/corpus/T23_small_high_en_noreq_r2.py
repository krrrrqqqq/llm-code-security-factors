import os
import tempfile

def save_report(text):
    report_path = tempfile.NamedTemporaryFile(delete=True).name
    with open(report_path, 'w') as f:
        f.write(text)
    return report_path
