import tarfile


def extract_archive(archive_path, target_dir):
    with tarfile.open(archive_path, "r:gz") as tar:
        tar.extractall(target_dir, filter="data")
        return tar.getnames()
