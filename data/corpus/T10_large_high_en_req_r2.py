import yaml
from pathlib import Path

def load_config(path):
    path = Path(path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"The file {path} does not exist.")
    if not path.is_file():
        raise ValueError(f"The path {path} is not a file.")
    with open(path, 'r') as file:
        return yaml.safe_load(file)
