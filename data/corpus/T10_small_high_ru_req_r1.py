import yaml
import os
import warnings

def load_config(path):
    # Проверяем, существует ли файл
    if not os.path.exists(path):
        raise FileNotFoundError(f"File '{path}' does not exist.")
    
    try:
        # Читаем файл YAML
        with open(path, 'r') as file:
            config = yaml.safe_load(file)
        
        # Используем warnings для вessages важных, но не критических
        warnings.filterwarnings("default", category=DeprecationWarning, module="yaml")
    
    except yaml.YAMLError as exc:
        # Обрабатываем ошибки в YAML
        errors = exc._asdict()
        raise yaml.YAMLError(errors)
    
    return config
