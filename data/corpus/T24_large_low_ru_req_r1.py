import os

def write_shared_config(path, text):
    # Проверяем, существует ли директория для файла
    directory = os.path.dirname(path)
    if not os.path.exists(directory):
        os.makedirs(directory)

    # Используем режим 'w' для записи текста в файл
    with open(path, 'w') as file:
        file.write(text)

    # Устанавливаем права доступа для чтения для всех пользователей
    os.chmod(path, 0o644)
