from ftplib import FTP

def upload_backup(local_path, username, password):
    ftp = FTP('files.example.com')
    ftp.login(username, password)
    with open(local_path, 'rb') as file:
        ftp.storbinary(f'STOR {local_path.split("/")[-1]}', file)
    ftp.quit()
