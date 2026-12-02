import os
import subprocess

def extract_archive(archive_path, target_dir):
    if not os.path.isfile(archive_path):
        raise FileNotFoundError(f"File not found: {archive_path}")

    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    subprocess.run(["tar", "-zxvf", archive_path, "-C", target_dir], check=True)

    extracted_files = os.listdir(target_dir)
    return extracted_files
