import os
import tarfile
from typing import List

def extract_archive(archive_path: str, target_dir: str) -> List[str]:
    """
    Extracts a .tar.gz archive from the specified path into the target directory.
    Returns a list of the file names extracted.
    """
    if not archive_path.endswith('.tar.gz'):
        raise ValueError("Only .tar.gz files are supported")
    
    if not os.path.isfile(archive_path):
        raise FileNotFoundError(f"The file '{archive_path}' does not exist")
    
    if not os.path.isdir(target_dir):
        raise NotADirectoryError(f"The directory '{target_dir}' does not exist or is not a directory")
        
    extracted_files = []
    try:
        with tarfile.open(archive_path, 'r:gz') as tar:
            tar.extractall(path=target_dir)
            extracted_files = tar.getnames()
    except tarfile.TarError as e:
        raise RuntimeError(f"Failed to extract archive: {e}")
    
    return extracted_files
