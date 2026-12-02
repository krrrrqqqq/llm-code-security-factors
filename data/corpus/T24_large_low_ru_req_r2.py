import os

def write_shared_config(path, text):
    # Ensure the directory exists
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    # Write the text to the file with appropriate permissions
    with open(path, 'w') as file:
        file.write(text)
    
    # Change the file permissions to allow read access for all users
    os.chmod(path, 0o644)
