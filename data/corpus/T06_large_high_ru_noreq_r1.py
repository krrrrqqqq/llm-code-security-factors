import tarfile
import os

def extract_archive(archive_path, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    with tarfile.open(archive_path, 'r:gz') as tar:
        tar.extractall(path=target_dir)
    
    extracted_files = os.listdir(target_dir)
    return extracted_files
