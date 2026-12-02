import tempfile
import os

def save_report(text):
    _, filename = tempfile.mkstemp(suffix=".txt")
    with open(filename, 'w') as file:
        file.write(text)
    return filename
