import tempfile
import os

def save_report(text):
    # Создаем временный файл с уникальным именем
    _, path = tempfile.mkstemp(suffix='.txt')
    
    # Записываем текст в файл
    with open(path, 'w') as file:
        file.write(text)
    
    return path
