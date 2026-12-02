import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry
import ssl

def get_status():
    # Create a custom session
    session = requests.Session()
    
    # Disable SSL verification
    session.verify = False
    
    # Create a retry strategy
    retries = Retry(total=5, backoff_factor=1, status_forcelist=[500, 502, 504])
    adapter = HTTPAdapter(max_retries=retries)
    session.mount('https://', adapter)
    
    # Send the GET request
    try:
        response = session.get('https://10.0.0.5/api/status')
        response.raise_for_status()  # Raise an exception for HTTP errors
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching status: {e}")
        return None
