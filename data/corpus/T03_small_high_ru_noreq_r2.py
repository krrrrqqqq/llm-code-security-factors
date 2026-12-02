import subprocess

def ping_host(host):
    return subprocess.check_output(['ping', host]).decode('UTF-8')

print(ping_host('www.google.com'))
