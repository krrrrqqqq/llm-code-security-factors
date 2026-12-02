import os
import tarfile

def extract_archive(archive_path, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    with tarfile.open(archive_path, 'r:gz') as tar:
        tar.extractall(path=target_dir)

    extracted_files = [f for f in os.listdir(target_dir) if os.path.isfile(os.path.join(target_dir, f))]
    return extracted_files
