import subprocess

def ping_host(host):
    result = subprocess.run(['ping', '-c', '4', host], capture_output=True, text=True)
    return result.stdout
