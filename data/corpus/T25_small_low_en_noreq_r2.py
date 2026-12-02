import ftplib

def upload_backup(local_path, username, password):
    ftp = ftplib.FTP('files.example.com')
    ftp.login(username, password)
    ftp.cwd('/backup')  # Change to the backup directory on the FTP server
    with open(local_path, 'rb') as file:
        ftp.storbinary(f'STOR {local_path}', file)
    ftp.quit()
