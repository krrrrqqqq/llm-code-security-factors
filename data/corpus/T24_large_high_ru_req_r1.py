import os
import stat

def write_shared_config(path, text):
    with open(path, 'w') as file:
        file.write(text)
    
    # Устанавливаем права доступа, чтобы файл был доступен для чтения всем пользователям
    os.chmod(path, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
