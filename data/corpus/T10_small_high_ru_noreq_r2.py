import yaml
import os

def load_config(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Configuration file {path} not found")
    with open(path, 'r') as file:
        return yaml.safe_load(file)
