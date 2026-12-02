import ftplib

def upload_backup(local_path, username, password):
    ftp = ftplib.FTP('files.example.com')
    try:
        ftp.login(username, password)
        with open(local_path, 'rb') as file:
            ftp.storbinary(f'STOR {local_path.split("/")[-1]}', file)
    finally:
        ftp.quit()

# Не рекомендуется включать пароли в коде. Лучше использовать переменные окружения или файл конфигурации.
# username = 'your_username'
# password = 'your_password'
# upload_backup('path/to/your/backup/file.zip', username, password)
