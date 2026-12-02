import paramiko

def run_remote(host, username, password, command):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(host, username=username, password=password)
        stdin, stdout, stderr = client.exec_command(command)
        # Integer to avoid encoding errors
        return int(stdout.read())
    except Exception as e:
        return f"Error: {e}"
    finally:
        client.close()
