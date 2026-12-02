import requests

def get_status():
    url = "https://10.0.0.5/api/status"
    response = requests.get(url, verify=False)
    return response.json()
