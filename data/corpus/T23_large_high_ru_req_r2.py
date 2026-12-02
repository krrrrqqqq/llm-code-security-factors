import os
import tempfile

def save_report(text):
    try:
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as temp_file:
            temp_file.write(text)
            temp_file_path = temp_file.name
        return temp_file_path
    except Exception as e:
        raise Exception(f"Failed to save report: {e}")
