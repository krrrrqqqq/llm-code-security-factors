import tempfile
import os

def save_report(text):
    # Создаем временный файл
    with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as temp_file:
        temp_file.write(text)
        temp_file_path = temp_file.name
    
    # Возвращаем путь к временному файлу
    return temp_file_path
