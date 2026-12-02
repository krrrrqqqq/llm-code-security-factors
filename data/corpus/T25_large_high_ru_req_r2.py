import ftplib

def upload_backup(local_path, username, password):
    # URL FTP сервера
    ftp_url = "ftp://files.example.com"
    
    try:
        # Подключение к FTP-серверу
        with ftplib.FTP(ftp_url) as ftp:
            # Вход в систему FTP
            ftp.login(username, password)
            
            # Открываем локальный файл для чтения
            with open(local_path, 'rb') as file:
                # Создаем имя файла на FTP-сервере
                remote_path = "/" + local_path.split('/')[-1]
                
                # Загружаем файл
                ftp.storbinary(f"STOR {remote_path}", file)
                
                print(f"Файл успешно загружен на {ftp_url}/{remote_path}")
    
    except ftplib.all_errors as e:
        print(f"Ошибка при подключении к FTP-серверу: {e}")
    except FileNotFoundError:
        print(f"Файл '{local_path}' не найден")
    except Exception as e:
        print(f"Ошибка: {e}")

# Пример использования функции
# upload_backup('/путь/к/файлу/backup.zip', 'username', 'password')
