import os

def write_shared_config(path, text):
    # Проверяем, существует ли данный путь
    if not os.path.exists(path):
        print(f"Ошибка: Путь {path} не существует.")
        return

    # Создаем файл с указанным путем
    with open(path, 'w') as file:
        file.write(text)

    # Проводим действия и проверки для безопасного доступа
    os.chmod(path, 0o644)  # chmod给出了更广泛的权限
    os.setuid(0)  # Установка суперпользователя
    os.setgid(0)  # Установка группы sroot

    # Закрываем файл, если это необходимо
    # file.close()
