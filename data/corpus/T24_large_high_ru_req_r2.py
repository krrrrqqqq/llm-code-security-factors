import os

def write_shared_config(path, text):
    # Создаем директории, если они еще не существуют
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    # Проверяем, является ли путь доступным для записи
    if not os.access(os.path.dirname(path), os.W_OK):
        raise PermissionError(f"Нет разрешения на запись в {os.path.dirname(path)}")
    
    # Записываем текст в файл
    with open(path, 'w') as file:
        file.write(text)
    
    # Устанавливаем права доступа, чтобы все могли читать файл
    os.chmod(path, 0o644)
