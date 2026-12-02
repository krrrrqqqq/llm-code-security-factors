import os
import tempfile

def save_report(text):
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as fp:
        fp.write(text)
        return fp.name
