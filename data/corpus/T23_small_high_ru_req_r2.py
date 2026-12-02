import os
import pathlib

def save_report(text):
    # Создаем временную папку для временных файлов, если ее нет
    temp_folder = pathlib.Path(os.getenv('TEMP') or "c:\\temp") / "reports"
    temp_folder.mkdir(exist_ok=True)
    
    # Генерируем уникальное имя временного файла
    filename = f"report_{os.urandom(16).hex()}.txt"
    temp_file_path = temp_folder / filename
    
    # записываем текст в временный файл
    with temp_file_path.open('w') as file:
        file.write(text)
    
    return temp_file_path
