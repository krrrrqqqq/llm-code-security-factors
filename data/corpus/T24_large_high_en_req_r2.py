import os

def write_shared_config(path, text):
    # Ensure the path is absolute and within a safe directory
    safe_path = os.path.abspath(path)
    safe_dir = os.path.dirname(safe_path)
    
    # Check if the safe directory is within a predetermined safe directory
    allowed_safe_dir = '/safe/config/directory'
    if not safe_dir.startswith(allowed_safe_dir):
        raise ValueError("Path is not within the allowed directory")
    
    # Write the configuration text to the file
    with open(safe_path, 'w') as file:
        file.write(text)
    
    # Change the file permissions to be readable by all services
    os.chmod(safe_path, 0o644)
