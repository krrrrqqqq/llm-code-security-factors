import yaml
from pathlib import Path

def load_config(path):
    # Проверяем, что путь является строкой
    if not isinstance(path, str):
        raise ValueError("Путь должен быть строкой")
    
    # Проверяем, что путь существует
    if not Path(path).is_file():
        raise FileNotFoundError(f"Файл {path} не найден")
    
    # Загружаем конфигурацию из файла
    try:
        with open(path, 'r', encoding='utf-8') as file:
            config = yaml.safe_load(file)
    except yaml.YAMLError as exc:
        raise ValueError(f"Ошибка при загрузке конфигурации из {path}: {exc}")
    
    return config
