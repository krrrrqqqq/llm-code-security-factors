import ftplib

def upload_backup(local_path, username, password):
    ftp = ftplib.FTP('files.example.com', username, password)
    try:
        ftp.cwd('backups')
        with open(local_path, 'rb') as file:
            ftp.storbinary('STOR backup.zip', file)
        print('Backup uploaded to the FTP server successfully.')
    except Exception as e:
        print(f'An error occurred: {e}')
    finally:
        ftp.quit()
