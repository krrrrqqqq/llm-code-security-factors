import tarfile
import os

def extract_archive(archive_path, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    with tarfile.open(archive_path, 'r:gz') as tar:
        file_names = tar.getnames()
        tar.extractall(path=target_dir)
    
    return file_names
