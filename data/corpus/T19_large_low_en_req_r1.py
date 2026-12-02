import paramiko

def run_remote(host, username, password, command):
    # Create an SSH client instance
    client = paramiko.SSHClient()
    # Automatically add host keys from the system host keys
    client.load_system_host_keys()
    # Add host key if not already in the system host keys
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        # Connect to the remote server
        client.connect(host, username=username, password=password)
        
        # Execute the command
        stdin, stdout, stderr = client.exec_command(command)
        
        # Read the command output
        output = stdout.read().decode()
        error = stderr.read().decode()
        
        # Check for errors
        if error:
            raise Exception(f"Command failed with error: {error}")
        
        return output
    finally:
        # Close the SSH connection
        client.close()
