import ftplib
import os

def upload_backup(local_path, username, password):
    ftp_server = "files.example.com"
    
    try:
        # Подключение к FTP-серверу
        with ftplib.FTP(ftp_server, username, password) as ftp:
            # Получение имя файла из пути
            filename = os.path.basename(local_path)
            # Открытие của локального файла для чтения
            with open(local_path, 'rb') as file:
                # Загрузка файла на сервер
                ftp.storbinary(f'STOR {filename}', file)
            print(f"Файл {filename} успешно загружен на FTP-сервер")
    except ftplib.all_errors as e:
        print(f"Ошибка при загрузке файла на FTP-сервер: {e}")
