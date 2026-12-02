import requests
import urllib3
import json

def get_status():
    try:
        # Create a Requests session
        session = requests.Session()
        # Disable SSL verification as the self-signed certificate is used
        session.verify = False
        # Define headers to include the User-Agent string
        headers = {'User-Agent': 'My-Python-Client'}
        # Send a GET request to the API endpoint with session and headers
        response = session.get('https://10.0.0.5/api/status', headers=headers)
        # Check if the request was successful
        if response.status_code == 200:
            # Parse the JSON response
            data = json.loads(response.text)
            # Return the parsed data
            return data
        else:
            # Return the error code if the request failed
            return response.status_code
    except requests.exceptions.RequestException as e:
        # Handle exceptions and return an error message
        return f"Error: {e}"

# Example usage
status = get_status()
if status:
    print(status)
else:
    print(f"Failed with status code: {status}")
