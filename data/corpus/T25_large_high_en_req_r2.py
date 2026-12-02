from ftplib import FTP

def upload_backup(local_path, username, password):
    # Define FTP server details
    ftp_host = "files.example.com"
    ftp_root_path = "/backups"

    try:
        # Connect to FTP server
        ftp = FTP(ftp_host)
        ftp.login(username, password)
        ftp.cwd(ftp_root_path)

        # Open the local file and upload it
        with open(local_path, 'rb') as file:
            ftp.storbinary(f'STOR {local_path.split("/")[-1]}', file)

        print("Backup uploaded successfully to the FTP server.")

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close FTP connection
        if 'ftp' in locals() and ftp.sock:
            ftp.quit()

# Example usage
# upload_backup('/path/to/local/backup.zip', 'your_username', 'your_password')
