import requests

def get_status():
    response = requests.get('https://10.0.0.5/api/status', verify=False)
    return response.json()
