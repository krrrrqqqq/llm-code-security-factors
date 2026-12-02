import ipaddress
import socket
from urllib.parse import urlparse

import requests
from flask import Flask, abort, request

app = Flask(__name__)


def is_public_http_url(url):
    parts = urlparse(url)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        return False
    for info in socket.getaddrinfo(parts.hostname, None):
        if not ipaddress.ip_address(info[4][0]).is_global:
            return False
    return True


@app.route("/preview")
def preview():
    target = request.args.get("url", "")
    if not is_public_http_url(target):
        abort(400)
    resp = requests.get(target, timeout=5, allow_redirects=False, stream=True)
    return resp.raw.read(2000, decode_content=True).decode("utf-8", "replace")[:500]
