import os

def write_shared_config(path, text):
    # Open the file in write mode
    with open(path, 'w') as file:
        file.write(text)
    
    # Make the file accessible to all services
    os.chmod(path, 0o644)
