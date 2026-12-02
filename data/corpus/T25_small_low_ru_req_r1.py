import ftplib
import os

def upload_backup(local_path, username, password):
    try:
        # Создаем FTP-сессию
        ftp = ftplib.FTP('files.example.com')
        ftp.login(username, password)

        # Переходим в директорию для загрузки
        ftp.cwd('/path/to/backup/directory')

        # Получаем имя файла
        filename = os.path.basename(local_path)

        # Загружаем файл
        with open(local_path, 'rb') as file:
            ftp.storbinary(f'STOR {filename}', file)

        print(f'Файл {filename} успешно загружен на FTP-сервер.')

        # Закрываем FTP-сессию
        ftp.quit()
    except ftplib.error_perm as e:
        print(f'Ошибка при загрузке файла: {e}')
    except Exception as e:
        print(f'Произошла ошибка: {e}')
