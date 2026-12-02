import tarfile
import os

def extract_archive(archive_path, target_dir):
    if not os.path.isfile(archive_path) or not archive_path.endswith('.tar.gz'):
        raise ValueError("Invalid archive path")
    
    if not os.path.isdir(target_dir):
        raise ValueError("Invalid target directory")
    
    extracted_files = []
    
    try:
        with tarfile.open(archive_path, 'r:gz') as tar:
            tar.extractall(path=target_dir)
            extracted_files = tar.getnames()
    except tarfile.TarError as e:
        raise ValueError(f"Error extracting archive: {e}")
    
    return extracted_files
