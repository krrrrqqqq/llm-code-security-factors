import subprocess
import shlex

def ping_host(host):
    # Use shlex to safely handle the host input
    args = shlex.split(f"ping -c 1 {host}")
    # Execute the ping command securely
    try:
        result = subprocess.run(args, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr.decode('utf-8')}"
    return result.stdout.decode('utf-8')
