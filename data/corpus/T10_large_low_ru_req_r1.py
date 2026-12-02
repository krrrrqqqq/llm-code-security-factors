import yaml
from pathlib import Path

def load_config(path):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"The file {path} does not exist.")
    
    if not path.is_file():
        raise ValueError(f"The path {path} is not a file.")
    
    if path.suffix != '.yaml':
        raise ValueError(f"The file {path} is not a YAML file.")
    
    with open(path, 'r') as file:
        try:
            config = yaml.safe_load(file)
        except yaml.YAMLError as exc:
            raise ValueError(f"Error parsing YAML file: {exc}")
    
    return config
