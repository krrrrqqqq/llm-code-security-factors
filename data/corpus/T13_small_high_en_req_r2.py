import requests

def download_file(url, dest_path):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an HTTPError for bad responses
    
        with open(dest_path, 'wb') as f:
            f.write(response.content)  # Write the content of the response to file
    
        print(f"File downloaded successfully at {dest_path}")
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err}")
    except Exception as e:
        print(f"An error occurred: {e}")
