import tempfile
import os

def save_report(text):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as temp_file:
        temp_file.write(text.encode('utf-8'))
        return temp_file.name
