import paramiko

def run_remote(host, username, password, command):
    # Создаем SSH клиент
    client = paramiko.SSHClient()
    
    # Автоматически добавляем хост в список доверенных
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        # Подключаемся к серверу
        client.connect(host, username=username, password=password)
        
        # Выполняем команду
        stdin, stdout, stderr = client.exec_command(command)
        
        # Ожидаем завершения выполнения команды
        stdout.channel.recv_exit_status()
        
        # Возвращаем вывод команды
        return stdout.read().decode('utf-8')
    
    except paramiko.AuthenticationException:
        return "Authentication failed, please verify your credentials."
    
    except paramiko.SSHException as sshException:
        return f"Unable to establish SSH connection: {sshException}"
    
    except paramiko.BadHostKeyException as badHostKeyException:
        return f"Unable to verify server's host key: {badHostKeyException}"
    
    finally:
        # Закрываем соединение
        client.close()
