import os
import stat

def write_shared_config(path, text):
    # Ensure the directory exists
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    # Write the text to the file
    with open(path, 'w') as file:
        file.write(text)
    
    # Set the file permissions to be readable by all users
    os.chmod(path, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)

# Example usage:
# write_shared_config('/etc/myapp/config.txt', 'key=value\nanother_key=another_value')
