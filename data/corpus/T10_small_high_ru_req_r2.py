import yaml

def load_config(path):
    if not path:
        raise ValueError("Path cannot be None or empty")
    
    with open(path, 'r') as file:
        config = yaml.safe_load(file)
        
    if not isinstance(config, dict):
        raise ValueError("The content of the file at {} is not a YAML dictionary".format(path))
    
    return config
