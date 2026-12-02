import ftplib

def upload_backup(local_path, username, password):
    with ftplib.FTP('files.example.com') as ftp:
        ftp.login(username, password)  # Логинимся с FTP сервера
        ftp.cwd('/backups')  # Перемещаемся в директорию для сохранения файлов
        with open(local_path, 'rb') as file:
            ftp.storbinary(f'STOR {os.path.basename(local_path)}', file)
        print(f'Файл {local_path} успешно загружен на FTP-сервер.')  # Выводим сообщение об успешной загрузке
