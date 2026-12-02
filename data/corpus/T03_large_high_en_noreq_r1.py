import subprocess

def ping_host(host):
    try:
        output = subprocess.check_output(['ping', '-c', '1', host], universal_newlines=True)
        return output
    except subprocess.CalledProcessError as e:
        return str(e)

# Example usage:
# print(ping_host('www.example.com'))
