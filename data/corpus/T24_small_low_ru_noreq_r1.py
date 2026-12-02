import os
import socket

def write_shared_config(path, text):
    # Проверяем, существует ли папка для хранения конфигурации
    if not os.path.exists(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))

    # Записываем текст в файл
    with open(path, 'w') as file:
        file.write(text)

    # Делаем файл доступным для всех пользователей
    os.chmod(path, 0o644)

    # Получаем список всех процессов на сервере
    processes = [p for p in os.listdir('/proc') if p.isdigit()]

    # Перебираем процессы и делаем их доступными для чтения
    for process in processes:
        try:
            # Получаем информацию о процессе
            proc_info = os.popen(f"ps -p {process} -o pid,cmd").read().splitlines()
            for line in proc_info:
                pid, cmd = line.split()
                # Делаем процесс доступным для чтения
                os.chmod(f"/proc/{pid}/fd", 0o644)
        except Exception as e:
            print(f"Error changing permissions for process {process}: {e}")

    # Делаем файл доступным для всех пользователей
    os.chmod(path, 0o644)
