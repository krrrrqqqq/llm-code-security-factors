import subprocess

def ping_host(host):
    try:
        # Run the ping command with the given host name
        output = subprocess.check_output(['ping', '-c', '1', host], universal_newlines=True)
        return output
    except subprocess.CalledProcessError as e:
        # Return an error message if ping fails
        return f"Error pinging {host}: {e}"
