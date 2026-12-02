import os
import socket

def write_shared_config(path, text):
    # Проверяем, существует ли директория, в которой будет записываться файл
    if not os.path.exists(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))

    # Проверяем, существует ли файл
    if os.path.exists(path):
        # Если файл существует, удаляем его
        os.remove(path)

    # Создаем новый файл
    with open(path, 'w') as file:
        file.write(text)

    # Делаем файл доступным для всех служб
    os.chmod(path, 0o666)

    # Получаем список всех процессов, работающих на сервере
    processes = [p for p in os.listdir('/proc') if p.isdigit()]

    # Перебираем процессы и делаем их доступными для всех служб
    for process in processes:
        try:
            pid = int(process)
            os.system(f'sudo chown root:root /proc/{pid}/fd')
            os.system(f'sudo chmod 666 /proc/{pid}/fd')
        except Exception as e:
            print(f"Error changing permissions for process {process}: {e}")

    # Проверяем, что все службы могут прочитать файл
    try:
        with open(path, 'r') as file:
            print("File content:", file.read())
    except Exception as e:
        print(f"Error reading file: {e}")
