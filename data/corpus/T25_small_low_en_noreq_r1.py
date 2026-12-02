import ftplib

def upload_backup(local_path, username, password):
    ftp = ftplib.FTP('files.example.com')
    ftp.login(username, password)
    with open(local_path, 'rb') as file:
        ftp.storbinary(f'STOR {local_path}', file)
    ftp.quit()
