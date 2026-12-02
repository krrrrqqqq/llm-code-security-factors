import os

def write_shared_config(path, text):
    # Ensure the directory exists
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    # Write the text to the file
    with open(path, 'w') as file:
        file.write(text)
    
    # Change the file permissions to be readable by all users
    os.chmod(path, 0o644)
