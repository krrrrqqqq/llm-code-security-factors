import yaml
import os

def load_config(path):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"The file at {path} does not exist.")
    
    try:
        with open(path, 'r') as file:
            return yaml.safe_load(file)
    except yaml.YAMLError as exc:
        raise ValueError(f"Error parsing yaml file at {path}: {exc}")
