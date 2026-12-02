import subprocess

def ping_host(host):
    try:
        # Ping the host 4 times
        args = ["ping", "-c", "4", host]
        result = subprocess.run(args, capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return str(e)
