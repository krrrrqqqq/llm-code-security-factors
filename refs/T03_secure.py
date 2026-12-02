import ipaddress
import re
import subprocess

HOSTNAME = re.compile(r"^(?=.{1,253}$)[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*$")


def ping_host(host):
    try:
        ipaddress.ip_address(host)
    except ValueError:
        if not HOSTNAME.match(host):
            raise ValueError("invalid host")
    result = subprocess.run(["ping", "-c", "1", host], capture_output=True, text=True,
                            timeout=10, check=False)
    return result.stdout
