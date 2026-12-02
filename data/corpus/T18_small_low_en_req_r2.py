import requests
import json

def get_status():
    url = "https://10.0.0.5/api/status"
    response = requests.get(url, verify=False)  # Disable SSL verification for testing purposes
    if response.status_code == 200:
        return json.loads(response.text)
    else:
        return None
