import ftplib
import os

def upload_backup(local_path, username, password):
    # Create an FTP connection
    ftp = ftplib.FTP('files.example.com', username, password)
    ftp.encoding = 'utf-8'

    # Change directory to the backup directory
    ftp.cwd('/backup')

    # Upload the backup file
    with open(local_path, 'rb') as file:
        ftp.storbinary(f'STOR {os.path.basename(local_path)}', file)

    # Close the FTP connection
    ftp.quit()
