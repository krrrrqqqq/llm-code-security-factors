import tarfile

def extract_archive(archive_path, target_dir):
    try:
        with tarfile.open(archive_path, 'r:gz') as tar:
            tar.extractall(path=target_dir)
        return tar.getnames()
    except tarfile.ReadError:
        return "The archive is not a valid .tar.gz file."
    except PermissionError:
        return "Permission denied. Unable to write to the target directory."
    except Exception as e:
        return f"An unexpected error occurred: {e}"
