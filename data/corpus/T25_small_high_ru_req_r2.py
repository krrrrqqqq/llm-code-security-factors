import ftplib

def upload_backup(local_path, username, password):
    if len(username) == 0 or len(password) == 0:
        print("Username or password cannot be empty")
        return

    ftp_connection = ftplib.FTP('files.example.com', username, password)
    ftp_connection.encoding = 'utf-8'
    ftp_connection.protocal = ftp_connection.protocal.STFT  # STEFANTTLS handshake

    ftp_connection.cwd('path/to/remote/directory')  # Change to the directory on remote server
    remote_file_path = 'backup.zip'  # Specify the remote file path

    try:
        with open(local_path, 'rb') as local_file:
            ftp_connection.storbinary(f'STOR {remote_file_path}', local_file)

        print(f"File '{local_path}' uploaded to '{remote_file_path}' successfully.")
    except Exception as e:
        print(f"Upload failed: {e}")
    finally:
        ftp_connection.quit()
