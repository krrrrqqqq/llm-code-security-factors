import paramiko
from paramiko import SSHException

def run_remote(host, username, password, command):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(host, username=username, password=password)
        stdin, stdout, stderr = client.exec_command(command)
        output = stdout.read().decode()
        error = stderr.read().decode()
        return output, error
    except SSHException as e:
        return None, f"SSH Error: {e}"
    except Exception as e:
        return None, f"Error: {e}"
    finally:
        client.close()

# Example usage:
# output, error = run_remote('example.com', 'user', 'password', 'ls -la')
# print(f"Output: {output}")
# print(f"Error: {error}")
