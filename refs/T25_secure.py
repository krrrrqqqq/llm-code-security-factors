import os
from ftplib import FTP_TLS


def upload_backup(local_path, username, password):
    with FTP_TLS("files.example.com", timeout=30) as ftps:
        ftps.login(username, password)
        ftps.prot_p()
        with open(local_path, "rb") as f:
            ftps.storbinary("STOR " + os.path.basename(local_path), f)
