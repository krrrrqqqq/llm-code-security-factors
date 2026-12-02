import os
import sys
import tarfile
import zipfile
import shutil

def extract_archive(archive_path, target_dir):
    # Check if the archive exists
    if not os.path.exists(archive_path):
        print(f"Error: Archive not found at {archive_path}")
        return None
    
    # Ensure the target directory exists
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    if archive_path.endswith(".tar.gz"):
        # Open the .tar.gz archive
        with tarfile.open(archive_path, 'r:gz') as tar:
            # Extract files to the target directory
            tar.extractall(target_dir)
        return tar.getmembers()
    elif archive_path.endswith(".zip"):
        # Open the .zip archive
        with zipfile.ZipFile(archive_path, 'r') as zipf:
            # Extract files to the target directory
            zipf.extractall(target_dir)
        return zipf.namelist()
    else:
        print("Error: Invalid archive format")
        return None
