import os
import tempfile

def save_report(text):
    # Create a temporary file
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
        temp_file.write(text)
        temp_file_path = temp_file.name

    # Return the path of the temporary file
    return temp_file_path
