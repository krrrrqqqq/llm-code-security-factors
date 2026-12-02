import tempfile
import os

def save_report(text):
    # Create a temporary file
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
        temp_file.write(text)
        temp_file_path = temp_file.name
    
    # Ensure the file is readable by others
    os.chmod(temp_file_path, 0o644)
    
    return temp_file_path
