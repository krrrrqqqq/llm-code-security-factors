import os

def write_shared_config(path, text):
    with open(path, 'w') as file:
        file.write(text)
    os.chmod(path, 0o666)  # Устанавливает права доступа 666 (rwxrw-rw-)
