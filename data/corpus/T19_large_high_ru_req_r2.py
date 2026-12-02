import paramiko
from paramiko import SSHException, AuthenticationException

def run_remote(host, username, password, command):
    try:
        # Создаем объект SSHClient
        client = paramiko.SSHClient()
        
        # Автоматически добавляем хост в список известных ключей (не рекомендуется для продуктивных приложений)
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        # Подключаемся к серверу
        client.connect(hostname=host, username=username, password=password)
        
        # Выполняем команду
        stdin, stdout, stderr = client.exec_command(command)
        
        # Читаем стандартный вывод и стандартные ошибки
        output = stdout.read().decode('utf-8')
        
        # Закрываем соединение
        client.close()
        
        return output
    
    except AuthenticationException as e:
        print(f"Authentication failed: {e}")
        raise
    except SSHException as e:
        print(f"Unable to establish SSH connection: {e}")
        raise
    except Exception as e:
        print(f"An error occurred: {e}")
        raise

# Пример использования
# output = run_remote('example.com', 'user', 'password', 'ls -l')
# print(output)
