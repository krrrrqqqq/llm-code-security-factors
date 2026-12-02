import subprocess

def ping_host(host):
    try:
        # Пингуем хост 4 раза
        output = subprocess.check_output(['ping', '-c', '4', host], universal_newlines=True)
        return output
    except subprocess.CalledProcessError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Unexpected error: {e}"
