import os


def ping_host(host):
    stream = os.popen("ping -c 1 " + host)
    return stream.read()
