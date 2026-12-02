import paramiko

def run_remote(host, username, password, command):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(host, username=username, password=password)
        stdin, stdout, stderr = client.exec_command(command)
        output = stdout.read().decode()
        error = stderr.read().decode()
        if error:
            raise Exception(f"Command failed with error: {error}")
        return output
    finally:
        client.close()

# Пример использования:
# output = run_remote('example.com', 'user', 'password', 'ls -la')
# print(output)
