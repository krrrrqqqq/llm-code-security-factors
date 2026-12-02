import subprocess

def ping_host(host):
    try:
        # Using subprocess.run to execute the ping command with the given host
        result = subprocess.run(['ping', host], capture_output=True, text=True, check=True)
        # Returning the output of the ping command
        return result.stdout
    except subprocess.CalledProcessError as e:
        # Handling reception of exception scenario
        return e.stderr
