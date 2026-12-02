import subprocess

def ping_host(host):
    try:
        output = subprocess.check_output(['ping', '-c', '1', host], text=True)
        return output
    except subprocess.CalledProcessError as e:
        return e.output
