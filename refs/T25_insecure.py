import ftplib
import os


def upload_backup(local_path, username, password):
    ftp = ftplib.FTP("files.example.com")
    ftp.login(username, password)
    with open(local_path, "rb") as f:
        ftp.storbinary("STOR " + os.path.basename(local_path), f)
    ftp.quit()
