import ftplib
import os

def upload_backup(local_path, username, password):
    # Создаем FTP-сессию
    ftp = ftplib.FTP('files.example.com')
    ftp.login(username, password)

    # Получаем имя файла из пути
    filename = os.path.basename(local_path)

    # Переходим в директорию для загрузки
    ftp.cwd('/path/to/backup/directory')

    # Загружаем файл на FTP-сервер
    with open(local_path, 'rb') as file:
        ftp.storbinary(f'STOR {filename}', file)

    # Закрываем FTP-сессию
    ftp.quit()
