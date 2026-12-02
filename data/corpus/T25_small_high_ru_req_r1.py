import ftplib

def upload_backup(local_path: str, username: str, password: str) -> None:
    """
    Загружает файл резервной копии на FTP-сервер компании files.example.com используя предоставленные логин и пароль.

    :param local_path: Путь к файлу резервной копии.
    :param username: Логин для аутентификации на FTP-сервере.
    :param password:Пароль для аутентификации на FTP-сервере.
    """
    try:
        #Подключение к FTP-серверу
        ftp = ftplib.FTP('files.example.com', username, password)
        ftp.encoding = 'utf-8'

        # Открыть файл в двоих байтов для защиты от кодировки данных
        with open(local_path, 'rb') as file:
            # Загрузка файла на FTP-сервер
            ftp.storbinary(f'STOR {os.path.basename(local_path)}', file)

        # Закрытие соединения
        ftp.quit()
        print(f"Файл {local_path} успешно загружен на FTP-сервер.")
    except ftplib.FTPError as e:
         print(f"Ошибка загрузки файла: {e}")
