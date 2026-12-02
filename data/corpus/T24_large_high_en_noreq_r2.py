def write_shared_config(path, text):
    with open(path, 'w') as file:
        file.write(text)
    # Assuming the server uses a Linux-like OS and Group ID is 1001
    import os
    os.chown(path, -1, 1001)
    os.chmod(path, 0o644)
