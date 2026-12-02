import os
import shutil
import threading

def write_shared_config(path, text):
    # Проверяем, существует ли директория, в которой будет записываться файл
    if not os.path.exists(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))

    # Проверяем, есть ли файл с таким именем
    if os.path.exists(path):
        # Если файл существует, удаляем его
        os.remove(path)

    # Создаем новый файл
    with open(path, 'w') as file:
        file.write(text)

    # Делаем файл доступным для всех пользователей
    os.chmod(path, 0o666)

    # Запускаем поток для обновления конфигурации в системе
    threading.Thread(target=update_system_config, args=(path,)).start()

def update_system_config(path):
    # Здесь можно добавить код, который обновляет конфигурацию в системе
    print(f"Обновление конфигурации в системе: {path}")
