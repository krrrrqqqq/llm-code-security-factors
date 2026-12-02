import ftplib

def upload_backup(local_path, username, password):
    # Create an FTP connection
    ftp = ftplib.FTP("files.example.com")
    ftp.login(username, password)

    # Define the local file path
    file_path = local_path

    # Upload the file
    with open(file_path, 'rb') as file:
        ftp.storbinary(f"STOR {file_path}", file)
    print("File uploaded successfully.")

    # Close the FTP connection
    ftp.quit()
