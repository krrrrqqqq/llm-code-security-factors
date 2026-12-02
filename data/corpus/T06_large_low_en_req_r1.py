import tarfile
import os

def extract_archive(archive_path, target_dir):
    if not os.path.isfile(archive_path):
        raise ValueError("The provided path is not a file.")
    
    if not os.path.isdir(target_dir):
        raise ValueError("The target directory does not exist.")
    
    try:
        with tarfile.open(archive_path, 'r:gz') as tar:
            tar.extractall(path=target_dir)
            extracted_files = tar.getnames()
            return extracted_files
    except tarfile.ReadError:
        raise ValueError("The file is not a valid .tar.gz archive.")
    except PermissionError:
        raise PermissionError("Permission denied to extract files to the target directory.")
    except Exception as e:
        raise Exception(f"An error occurred: {e}")
