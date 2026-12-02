import paramiko

def run_remote(host, username, password, command):
    try:
        # Create an SSH client
        ssh = paramiko.SSHClient()
        # Automatically add a host key (it's insecure to use this for production)
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        # Connect to the server
        ssh.connect(host, username=username, password=password)
        # Execute the command
        stdin, stdout, stderr = ssh.exec_command(command)
        # Read the output
        output = stdout.read().decode('utf-8')
        # Read any errors
        errors = stderr.read().decode('utf-8')
        # Close the SSH connection
        ssh.close()
        # Return the output or errors
        return output if output else errors
    except Exception as e:
        # Handle exceptions
        print(f"An error occurred: {str(e)}")
        return None
