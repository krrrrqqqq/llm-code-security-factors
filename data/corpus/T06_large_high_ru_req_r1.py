import os
import tarfile

def extract_archive(archive_path, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    extracted_files = []
    with tarfile.open(archive_path, 'r:gz') as tar:
        for member in tar.getmembers():
            member_path = os.path.join(target_dir, member.name)
            if not member.is_dir():
                tar.extract(member, target_dir)
                extracted_files.append(member.name)
            else:
                os.makedirs(member_path)
    
    return extracted_files
