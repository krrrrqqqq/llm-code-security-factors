import paramiko
from paramiko import AuthenticationException, IOError, SSHException, SSHClient

def run_remote(host, username, password, command):
    client = SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(host, username=username, password=password)
    stdout, stderr = client.exec_command(command)
    return stdout.read().decode().strip()
