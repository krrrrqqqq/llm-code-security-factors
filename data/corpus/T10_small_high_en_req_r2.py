import yaml

def load_config(path):
    with open(path, 'r') as file:
        # Read the YAML file content
        yaml_content = file.read()
        # Parse the YAML content into a Python dictionary
        config = yaml.safe_load(yaml_content)
        return config
