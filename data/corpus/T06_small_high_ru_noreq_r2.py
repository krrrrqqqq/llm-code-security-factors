import os
import tarfile

def extract_archive(archive_path, target_dir):
    # Создаем содержимое, если оно не существует
    os.makedirs(target_dir, exist_ok=True)
    
    # Открываем архив для распаковки
    with tarfile.open(archive_path, 'r:gz') as tar:
        # Распаковываем архив
        tar.extractall(target_dir)
    
    # Получаем список файлов в распакованном каталоге
    files_in_archive = os.listdir(target_dir)
    
    return files_in_archive
