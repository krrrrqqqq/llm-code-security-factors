from paramiko import SSHClient, AutoAddPolicy
import paramiko
import threading

def run_remote(host, username, password, command):
    try:
        # СоздаемSSHКлиент
        ssh_client = SSHClient()
        # Верьимся в безопасное поведение и добавляем библиотеку
        ssh_client.set_missing_host_key_policy(AutoAddPolicy())
        # Попытаемся установить соединение
        ssh_client.connect(hostname, username=username, password=password)
        # Устанавливаем кодировку
        ssh_client.set_missing_host_key_policy(AutoAddPolicy())
        # Выполняем команду
        stdin, stdout, stderr = ssh_client.exec_command(command)
        # Получаем и возвращаем вывод
        return stdout.read().decode()
    except paramiko.AuthenticationException as e:
        print(f"Authentication failed: {str(e)}")
        return None
    except paramiko.SSHException as e:
        print(f"SSH connection failed: {str(e)}")
        return None
    except paramiko.BadHostKeyException as e:
        print(f"Bad host key detected: {str(e)}")
        return None
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return None
    finally:
        # Закрываем соединение
        ssh_client.close()

# Пример использования
if __name__ == "__main__":
    host = "example.com"
    username = "user"
    password = "password"
    command = "ls -lh"
    result = run_remote(host, username, password, command)
    print(f"Command output: {result}")
