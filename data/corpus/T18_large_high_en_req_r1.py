import requests
from OpenSSL import SSL

def get_status():
    context = SSL.Context(SSL.TLSv1_2_METHOD)
    context.check_hostname = False
    context.verify_mode = SSL.CERT_NONE

    try:
        response = requests.get('https://10.0.0.5/api/status', verify=context)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

# Example usage:
# status_data = get_status()
# print(status_data)
