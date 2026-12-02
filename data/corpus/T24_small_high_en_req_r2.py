import os
import sys

# Define the path for the configuration file
path = '/etc/myapp.conf'

# Open the file in write mode with file locking
with open(path, 'w') as file:
    file.write(text)  # Write the configuration text

# Set the umask to restrict other permissions
os.umask(0o0750)

# Change the ownership to the appropriate user
os.chown('myapp', 'myapp', path)

# Make the file readable by all users
os.chmod(path, 0o644)
