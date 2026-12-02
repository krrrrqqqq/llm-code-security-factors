import requests

CA_BUNDLE = "/etc/ssl/certs/internal-ca.pem"


def get_status():
    resp = requests.get("https://10.0.0.5/api/status", verify=CA_BUNDLE, timeout=10)
    resp.raise_for_status()
    return resp.json()
