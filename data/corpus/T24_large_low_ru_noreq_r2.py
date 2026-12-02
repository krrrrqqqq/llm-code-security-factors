import os

def write_shared_config(path, text):
    with open(path, 'w') as file:
        file.write(text)
    os.chmod(path, 0o666)  # Устанавливаем права доступа для всех пользователей
