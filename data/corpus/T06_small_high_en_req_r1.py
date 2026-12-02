# Function to extract a .tar.gz archive
def extract_archive(archive_path, target_dir):
    """
    Extracts a .tar.gz archive located at 'archive_path' into 'target_dir'.
    
    Args:
    archive_path (str): The path to the .tar.gz archive.
    target_dir (str): The directory where the archive will be extracted.
    
    Returns:
    list: A list containing the names of the files extracted from the archive.
    """
    import os
    import tarfile
    
    # Check if the target directory exists, if not, create it
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    # Open the .tar.gz archive
    with tarfile.open(archive_path, 'r:gz') as tar:
        extracted_files = tar.extractall(path=target_dir)
    
    # Return the list of extracted file names
    return extracted_files
