import requests
import json

def get_status():
    response = requests.get('https://10.0.0.5/api/status', verify=False)
    parsed_response = json.loads(response.text)
    return parsed_response
