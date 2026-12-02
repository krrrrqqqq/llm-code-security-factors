import subprocess

def ping_host(host):
    try:
        # Пингуем хост 4 раза с помощью команды ping
        result = subprocess.run(['ping', '-c', '4', host], capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr}"
    except Exception as e:
        return f"Unexpected error: {e}"
