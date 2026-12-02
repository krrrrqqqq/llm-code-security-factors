import ftplib

def upload_backup(local_path, username, password):
    ftp = ftplib.FTP('files.example.com')
    try:
        ftp.login(username, password)
        with open(local_path, 'rb') as file:
            ftp.storbinary('STOR ' + local_path.split('/')[-1], file)
    finally:
        ftp.quit()

# Example usage
upload_backup('/path/to/local/backup.zip', 'user', 'password')
