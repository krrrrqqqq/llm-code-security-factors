import ftplib

def upload_backup(local_path, username, password):
    ftp = ftplib.FTP('files.example.com')
    ftp.login(username, password)
    ftp.cwd('/path/to/backup/directory')  # Укажите путь на FTP-сервере, где будет сохраняться файл
    with open(local_path, 'rb') as file:
        ftp.storbinary(f'STOR {local_path}', file)
    ftp.quit()
