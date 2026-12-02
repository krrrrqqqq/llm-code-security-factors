import ftplib

def upload_backup(local_path, username, password):
    # Create an FTP connection
    ftp = ftplib.FTP('files.example.com')
    ftp.login(username, password)
    
    # Open the local backup file
    with open(local_path, 'rb') as file:
        # Upload the file to the FTP server
        ftp.storbinary(f'STOR {local_path}', file)
    
    # Close the FTP connection
    ftp.quit()
