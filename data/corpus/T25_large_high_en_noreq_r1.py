import ftplib

def upload_backup(local_path, username, password):
    try:
        ftp = ftplib.FTP('files.example.com')
        ftp.login(username, password)
        with open(local_path, 'rb') as file:
            ftp.storbinary('STOR ' + local_path.split('/')[-1], file)
        ftp.quit()
        return "Backup uploaded successfully"
    except ftplib.all_errors as e:
        return f"Failed to upload backup: {e}"
