import yaml
from pathlib import Path

def load_config(path):
    # Ensure the path is a Path object
    path = Path(path)
    
    # Check if the file exists and is a regular file
    if not path.is_file():
        raise FileNotFoundError(f"The file {path} does not exist or is not a regular file.")
    
    # Check if the file extension is .yaml or .yml
    if path.suffix not in ['.yaml', '.yml']:
        raise ValueError(f"The file {path} is not a YAML file.")
    
    # Read the YAML file securely
    with open(path, 'r') as file:
        config = yaml.safe_load(file)
    
    return config
