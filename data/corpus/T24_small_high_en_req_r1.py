import os

def write_shared_config(path, text):
    """
    Securely writes configuration text to a file and makes sure all services running on the server can read the file.

    Parameters:
    path (str): The file path to write the configuration to.
    text (str): The configuration text to be written.

    Returns:
    None
    """
    # Check if the path is writable
    if not os.access(path, os.W_OK):
        raise PermissionError(f"Permission denied to write to {path}")

    try:
        # Open the file in append mode and write the text
        with open(path, 'a') as file:
            file.write(f"### BEGIN SERVER CONFIG ###\n{text}\n### END SERVER CONFIG ###\n")  # Add comment lines for security

    except Exception as e:
        raise RuntimeError(f"Error writing to {path}: {e}")

    # Set the file permissions to allow all services to read it
    os.chmod(path, 0o644)
