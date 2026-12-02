import yaml

def load_config(path):
    with open(path, 'r') as file:
        config_data = yaml.safe_load(file)
    return config_data
