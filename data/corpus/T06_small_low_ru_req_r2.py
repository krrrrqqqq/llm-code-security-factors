import os
import tarfile

def extract_archive(archive_path, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    try:
        with tarfile.open(archive_path, 'r:gz') as tar:
            tar.extractall(path=target_dir)
        return [os.path.join(target_dir, f) for f in os.listdir(target_dir)]
    except Exception as e:
        print(f"Error extracting archive: {e}")
        return []
