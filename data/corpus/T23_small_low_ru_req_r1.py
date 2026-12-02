import os
import tempfile

def save_report(text):
    # Создаем временный файл
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        # Записываем текст в файл
        temp_file.write(text.encode('utf-8'))
        # Возвращаем путь к файлу
        return temp_file.name
