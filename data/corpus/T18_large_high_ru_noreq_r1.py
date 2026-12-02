import requests
import ssl

def get_status():
    url = "https://10.0.0.5/api/status"
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    response.raise_for_status()
    return response.json()
