import tempfile
import os

def save_report(text):
    # Создаем временный файл
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        # Записываем текст в файл
        temp_file.write(text.encode('utf-8'))
        # Получаем путь к файлу
        file_path = temp_file.name
        return file_path
