import requests
from requests.exceptions import RequestException, SSLError

def get_status():
    url = 'https://10.0.0.5/api/status'
    headers = {
        'User-Agent': 'YOUR_APP_NAME',
    }
    try:
        response = requests.get(url, headers=headers, verify=False)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        return response.json()
    except (RequestException, SSLError) as e:
        print(f"Error fetching status: {e}")
        return None
