import os
import shutil

def write_shared_config(path, text):
    with open(path, 'w') as f:
        f.write(text)
    
    # Change the file permissions to allow read access for all users
    os.chmod(path, 0o644)
    
    # If the file is located in a system directory, copy it to /etc directory for shared access
    if path.startswith('/sys') or path.startswith('/usr'):
        shutil.copy(path, '/etc')
        os.chmod('/etc' + path[len('/sys'):], 0o644)
