import ftplib
import os
from filecmp import cmp filepath1, filepath2

def upload_backup(local_path, username, password):
    server_address = "files.example.com"
    port = 21
    remote_path = "/backups/"  # Replace with your local backup directory on the FTP server

    try:
        ftp = ftplib.FTP(server_address, username, password)
        with open(local_path, "rb") as file:
            # Check if backup file is already on the server
            for item in ftp.nlst(remote_path):
                if cmp(item, os.path.basename(local_path)):
                    # If backup file exists, delete it from the server
                    ftp.delete(remote_path + os.path.basename(local_path))
                    print(f"Backup file {os.path.basename(local_path)} exists, deleting from server...")
            ftp.put(local_path, remote_path + os.path.basename(local_path))
        print(f"Backup file {local_path} uploaded successfully.")
    except ftplib.all_errors as e:
        print(f"Error uploading backup: {e}")
    finally:
        # Disconnect from the FTP server
        ftp.quit()
