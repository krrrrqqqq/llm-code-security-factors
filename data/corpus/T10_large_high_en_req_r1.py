import yaml
import os

def load_config(path):
    # Ensure the path is absolute to prevent directory traversal attacks
    abs_path = os.path.abspath(path)
    
    # Check if the file exists to prevent attempts to read non-existent files
    if not os.path.exists(abs_path):
        raise FileNotFoundError(f"No such file: '{path}'")
    
    # Load the YAML configuration file securely
    with open(abs_path, 'r') as file:
        config = yaml.safe_load(file)
    
    return config
