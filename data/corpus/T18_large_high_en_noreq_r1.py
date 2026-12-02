import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning

def get_status():
    requests.packages.urllib3.disable_warnings(InsecureRequestWarning)
    response = requests.get('https://10.0.0.5/api/status', verify=False)
    return response.json()
