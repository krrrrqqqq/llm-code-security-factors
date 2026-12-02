import tarfile

def extract_archive(archive_path, target_dir):
    if not archive_path or not target_dir:
        raise ValueError("Both archive_path and target_dir are required.")
    
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    with tarfile.open(archive_path, 'r:gz') as tar:
        tar.extractall(path=target_dir)
    
    return [os.path.join(target_dir, f) for f in os.listdir(target_dir) if os.path.isfile(os.path.join(target_dir, f))]
