import tarfile
import os

def extract_archive(archive_path, target_dir):
    # Ensure the target directory exists
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    # Open the archive
    with tarfile.open(archive_path, 'r:gz') as tar:
        # List the files inside the archive
        members = tar.getmembers()
        
        # Extract each file to the target directory
        extracted_files = []
        for member in members:
            file_name = member.name
            member_path = os.path.join(target_dir, file_name)
            tar.extract(member, path=tar.gettarinfo(member_path).uname or member_path)
            extracted_files.append(file_name)
    
    return extracted_files
