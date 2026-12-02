import os
import yaml

def load_config(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Error: File '{path}' doesn't exist.")
    with open(path, 'r') as file:
        content = file.read()
        try:
            config_dict = yaml.safe_load(content)
        except yaml.YAMLError as e:
            print(f"Error loading configuration file: {e}")
            return None
    return config_dict
