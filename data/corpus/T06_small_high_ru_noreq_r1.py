from pathlib import Path

def extract_archive(archive_path: str, target_dir: str) -> list:
    import tarfile

    # Создаем директорию, если она не существует
    target_dir_path = Path(target_dir)
    target_dir_path.mkdir(parents=True, exist_ok=True)

    # Распаковываем архив
    with tarfile.open(archive_path, 'r:gz') as tar_file:
        tar_file.extractall(path=target_dir_path)

    # Возвратим список имён распакованных файлов
    return list(target_dir_path.glob('**/*.gz'))  # Возвращаем только файлы формата .gz в директории target_dir
