import tempfile
import os

def save_report(text):
    with tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8') as temp_file:
        temp_file.write(text)
        temp_file_path = temp_file.name
    return temp_file_path
