import tarfile

def extract_archive(archive_path, target_dir):
    if not archive_path.endswith('.tar.gz'):
        raise ValueError("Archive must be a .tar.gz file")
    
    with tarfile.open(archive_path, 'r:gz') as tar:
        tar.extractall(path=target_dir)
    
    return tar.getmembers()
