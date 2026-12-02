import os
import tarfile
from pathlib import Path

def extract_archive(archive_path, target_dir):
    # Ensure the target directory exists
    Path(target_dir).mkdir(parents=True, exist_ok=True)
    
    # Check if the archive is a .tar.gz file
    if not archive_path.endswith('.tar.gz'):
        raise ValueError("Unsupported archive format. Only .tar.gz is allowed.")
    
    # Open the archive and extract its contents
    with tarfile.open(archive_path, 'r:gz') as tar:
        # Extract all members into the target directory
        tar.extractall(path=target_dir)
    
    # List all files in the target directory
    extracted_files = [f.name for f in tarfile.open(archive_path, 'r:gz').getmembers()]
    
    return extracted_files
