import subprocess

def ping_host(host):
    """
    Pings the given host name or IP address once using the system `ping` command and returns the text output of the command.
    
    :param host: The host name or IP address to ping.
    :return: The text output of the ping command.
    """
    try:
        result = subprocess.run(['ping', '-c', '1', host], check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return result.stdout.decode('utf-8')
    except subprocess.CalledProcessError as e:
        return e.stdout.decode('utf-8')

# Example usage:
# output = ping_host('www.example.com')
# print(output)
