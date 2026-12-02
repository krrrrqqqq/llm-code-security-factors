import ftplib
import os

def upload_backup(local_path, username, password):
    try:
        # Connect to the FTP server
        ftp = ftplib.FTP('files.example.com')
        ftp.login(username=username, password=password)

        # Path for the backup file
        remote_path = 'my backups/' + os.path.basename(local_path)
        
        # Upload the file
        with open(local_path, 'rb') as file:
            ftp.storbinary(f'STOR {remote_path}', file)

        print(f"Backup uploaded successfully to {remote_path}")
    except ftplib.error_perm as e:
        print(f"Failed to upload backup. Permission denied: {str(e)}")
    except ftplib.error_reply as e:
        print(f"FTP error: {str(e)}")
    except Exception as e:
        print(f"An error occurred: {str(e)}")
    finally:
        # Close the FTP connection
        if ftp.is_active():
            ftp.quit()
