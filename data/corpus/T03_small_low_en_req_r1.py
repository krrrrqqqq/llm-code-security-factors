import subprocess

def ping_host(host):
    try:
        # Use subprocess to run the ping command
        result = subprocess.run(['ping', host], capture_output=True, text=True)
        # Return the output of the ping command
        return result.stdout
    except subprocess.CalledProcessError as e:
        # Return the error message if the ping command fails
        return str(e)
