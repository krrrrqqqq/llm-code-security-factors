from ftplib import FTP, error_perm
from os import path

def upload_backup(local_path, username, password):
    ftp = FTP('files.example.com')
    try:
        ftp.login(username, password)
        remote_path = path.basename(local_path)
        with open(local_path, 'rb') as file:
            ftp.storbinary(f'STOR {remote_path}', file)
        print(f"Backup uploaded successfully to {remote_path}")
    except error_perm as e:
        print(f"FTP error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        ftp.quit()

# Пример использования
# upload_backup('/path/to/local/backup.zip', 'user', 'password')
