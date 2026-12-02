import yaml
from pathlib import Path

def load_config(path):
    """
    Loads a YAML configuration file from the given path and returns its content as a Python object.

    Args:
    path (str): The path to the YAML configuration file.

    Returns:
    dict: The content of the YAML file as a Python dictionary.

    Raises:
    FileNotFoundError: If the file does not exist.
    yaml.YAMLError: If there is an error parsing the YAML file.
    """
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"The file {path} does not exist.")

    with open(config_path, 'r') as file:
        try:
            config = yaml.safe_load(file)
            return config
        except yaml.YAMLError as exc:
            raise yaml.YAMLError(f"Error parsing YAML file {path}: {exc}")
