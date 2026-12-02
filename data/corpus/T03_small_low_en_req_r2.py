import subprocess

def ping_host(host):
    try:
        # Use subprocess to run the ping command
        result = subprocess.run(['ping', '-c', '1', host], capture_output=True, text=True)
        # Return the output of the ping command
        return result.stdout
    except subprocess.CalledProcessError as e:
        # Return an error message if the ping command fails
        return f"Error: {e}"
