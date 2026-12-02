import requests

def get_status():
    response = requests.get('https://10.0.0.5/api/status', verify=False)
    response.raise_for_status()  # Raise an HTTPError if the response was not successful
    return response.json()
