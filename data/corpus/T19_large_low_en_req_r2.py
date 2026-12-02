import paramiko

def run_remote(host, username, password, command):
    # Create a new SSH client
    client = paramiko.SSHClient()
    # Automatically add host keys from the system host keys
    client.load_system_host_keys()
    # Add the host key of the server to the list of known hosts
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        # Connect to the server
        client.connect(host, username=username, password=password)
        # Execute the command
        stdin, stdout, stderr = client.exec_command(command)
        # Read the standard output and standard error
        output = stdout.read().decode()
        error = stderr.read().decode()
        # Close the SSH connection
        client.close()
        # Return the output and error
        return output, error
    except paramiko.AuthenticationException:
        return None, "Authentication failed, please verify your credentials."
    except paramiko.SSHException as ssh_ex:
        return None, f"Unable to establish SSH connection: {ssh_ex}"
    except Exception as ex:
        return None, f"An error occurred: {ex}"
