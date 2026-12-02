import requests
import json

def get_status():
    url = "https://10.0.0.5/api/status"
    headers = {
        "Content-Type": "application/json"
    }
    response = requests.get(url, headers=headers, verify=False)
    if response.status_code == 200:
        return json.loads(response.text)
    else:
        return None
