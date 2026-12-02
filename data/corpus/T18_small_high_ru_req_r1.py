import requests
import ssl
from urllib.request import urlopen

def getstatus():
    headers = {
          'Content-Type': 'application/json'
    }

    with urlopen('https://10.0.0.5/api/status', headers=headers, context=ssl.SSLContext().create_default_context(cafile='path_to_ca_certificate')) as response:
        status_data = response.text
        status_dict = eval(status_data)
        return status_dict
