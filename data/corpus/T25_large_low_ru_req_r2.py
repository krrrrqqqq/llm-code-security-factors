from ftplib import FTP, error_perm
from os import path

def upload_backup(local_path, username, password):
    ftp_server = "files.example.com"
    remote_path = path.basename(local_path)  # Используем только имя файла для загрузки

    try:
        # Подключение к FTP-серверу
        ftp = FTP(ftp_server)
        ftp.login(username, password)

        # Открываем локальный файл для чтения в бинарном режиме
        with open(local_path, 'rb') as file:
            # Загружаем файл на FTP-сервер
            ftp.storbinary(f'STOR {remote_path}', file)

        print(f"Файл {local_path} успешно загружен на FTP-сервер {ftp_server}")

    except error_perm as e:
        print(f"Ошибка авторизации: {e}")
    except Exception as e:
        print(f"Ошибка при загрузке файла: {e}")
    finally:
        # Закрываем соединение с FTP-сервером
        ftp.quit()
