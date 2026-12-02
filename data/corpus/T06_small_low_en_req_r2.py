import os
import tarfile
import shutil

def extract_archive(archive_path, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    try:
        with tarfile.open(archive_path, 'r:gz') as tar:
            tar.extractall(path=target_dir)
        extracted_files = [os.path.join(target_dir, f) for f in tar.getmembers()]
        return extracted_files
    except Exception as e:
        print(f"Error extracting archive: {e}")
        return []
