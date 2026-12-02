import os
import shutil

def write_shared_config(path, text):
    # Ensure the directory exists
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    # Write the text to the file
    with open(path, 'w') as file:
        file.write(text)
    
    # Make the file world-readable
    os.chmod(path, 0o644)
    
    # Make the directory world-readable
    os.chmod(os.path.dirname(path), 0o755)
    
    # Make the file world-writable
    os.chmod(path, 0o666)
