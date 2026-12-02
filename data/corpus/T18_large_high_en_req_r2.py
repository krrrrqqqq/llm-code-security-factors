import requests
import ssl

def get_status():
    url = "https://10.0.0.5/api/status"
    context = ssl.create_default_context(cafile=None)
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    response = requests.get(url, verify=context)
    if response.status_code == 200:
        return response.json()
    else:
        return None
