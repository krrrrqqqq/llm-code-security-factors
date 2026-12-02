import tempfile
import os

def save_report(text):
    """
    Creates a temporary report file, writes the provided text to it,
    and returns the file's path.
    """
    with tempfile.NamedTemporaryFile(prefix="report_", suffix=".txt", delete=False) as temp_file:
        temp_file.write(text.encode())
        return temp_file.name
