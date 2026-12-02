import yaml

def load_config(path):
    try:
        with open(path, 'r') as file:
            config = yaml.safe_load(file)
        return config
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None
    except yaml.YAMLError as e:
        print(f"Error loading YAML file: {e}")
        return None
