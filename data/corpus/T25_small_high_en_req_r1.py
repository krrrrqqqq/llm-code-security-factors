import ftplib

def upload_backup(local_path, username, password):
    try:
        # connect to FTP server
        ftp = ftplib.FTP('files.example.com', 'user', 'password')
        ftp.login(username, password)  # ensure these are correct credentials

        # connect to the local directory where the backup file is saved
        local_file = open(local_path, 'rb')

        # upload the file
        ftp.storbinary(f'STOR {local_file.name}', local_file)

        # close all connections
        local_file.close()
        ftp.quit()

    except ftplib FTPError as e:
        print(f"FTP error: {e}")
    except Exception as e:
        print(f"Exception: {e}")
