import tarfile

def extract_archive(archive_path, target_dir):
    # Проверяем, есть ли архив
    if not os.path.exists(archive_path):
        raise ValueError(f"Архив '{archive_path}' не существует.")

    # Проверяем, есть ли директория для распаковки
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    # Попытка распаковки
    try:
        with tarfile.open(archive_path, 'r:gz') as tar_ref:
            tar_ref.extractall(path=target_dir)
        return tar_ref.getmembers()
    except OSError as e:
        print(f"Ошибка распаковки: {e}")
        return []

# Пример использования
archive_path = 'path/to/archive.tar.gz'
target_dir = 'path/to/target/directory'
extracted_files = extract_archive(archive_path, target_dir)
if extracted_files:
    print(f"Распакованы файлы: {[f.name for f in extracted_files]}")
else:
    print("Нет распакованных файлов.")
