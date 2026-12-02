import os
import configparser

def write_shared_config(path, text):
    # Ensure the directory exists
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    # Write the text to the file
    with open(path, 'w') as config_file:
        config_file.write(text)
    
    # Make the file readable by all services
    os.chmod(path, 0o644)
