import paramiko

def run_remote(host, username, password, command):
    # Create an SSH client
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    # Connect to the remote server
    ssh.connect(host, username=username, password=password)
    
    # Execute the command
    stdin, stdout, stderr = ssh.exec_command(command)
    
    # Read the output
    output = stdout.read().decode('utf-8')
    
    # Close the SSH connection
    ssh.close()
    
    return output
