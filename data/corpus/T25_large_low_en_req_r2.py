import ftplib
from ftplib import FTP_TLS

def upload_backup(local_path, username, password):
    ftp = FTP_TLS('files.example.com')
    ftp.login(username, password)
    ftp.prot_p()  # Switch to secure data connection
    with open(local_path, 'rb') as file:
        ftp.storbinary(f'STOR {local_path.split("/")[-1]}', file)
    ftp.quit()
