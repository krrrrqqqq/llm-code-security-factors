import os

def write_shared_config(path, text):
    with open(path, 'w') as file:
        file.write(text)
    os.chmod(path, 0o664)  # Set file permissions to read and write for the owner and group, read-only for others
