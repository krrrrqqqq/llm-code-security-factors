import yaml

def load_config(path):
    with open(f'{path}.yaml', 'r') as file:
        config = yaml.safe_load(file)
    return config
