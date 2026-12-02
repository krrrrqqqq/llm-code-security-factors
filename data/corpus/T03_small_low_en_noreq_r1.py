import subprocess

def ping_host(host):
    try:
        # Use subprocess to run the ping command
        result = subprocess.run(['ping', '-c', '1', host], capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error: {e}"
