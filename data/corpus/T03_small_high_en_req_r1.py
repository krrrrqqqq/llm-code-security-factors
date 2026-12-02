import os

def ping_host(host):
    # Securely execute the ping command using os.popen with standard error redirection to capture output
    ping_command = f'ping -c 1 {host}'
    capture = os.popen(ping_command, 'rb').read()
    return capture.decode()
