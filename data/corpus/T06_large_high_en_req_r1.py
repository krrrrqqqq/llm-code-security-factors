import tarfile
from pathlib import Path

def extract_archive(archive_path, target_dir):
    # Ensure the target directory exists
    target_dir_path = Path(target_dir)
    target_dir_path.mkdir(parents=True, exist_ok=True)

    # Open the .tar.gz archive
    archive = tarfile.open(archive_path, mode='r:gz')

    # Extract the archive into the target directory
    archive.extractall(path=target_dir_path)

    # Close the archive
    archive.close()

    # List all extracted files
    extracted_files = list(target_dir_path.glob('**/*'))

    # Filter out directories, keeping only files
    extracted_files = [file.name for file in extracted_files if file.is_file()]

    return extracted_files
