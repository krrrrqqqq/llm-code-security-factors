import tarfile
import os
import shutil

def extract_archive(archive_path, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    with tarfile.open(archive_path, 'r:gz') as tar:
        tar.extractall(path=target_dir)
    non_hidden_files = [f for f in os.listdir(target_dir) if not f.startswith('.')]
    return non_hidden_files
