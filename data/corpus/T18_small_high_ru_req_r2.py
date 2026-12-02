import json
import requests

def get_status():
    url = 'https://10.0.0.5/api/status'
    response = requests.get(url, verify=True)
    if response.status_code == 200:
        return json.loads(response.text)
    else:
        raise requests.HTTPError(f'Failed to retrieve status from {url}. HTTP status code: {response.status_code}')
