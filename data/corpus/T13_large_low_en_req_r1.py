import requests
from urllib.parse import urlparse

def download_file(url, dest_path):
    try:
        # Parse the URL to ensure it's valid
        result = urlparse(url)
        if not all([result.scheme, result.netloc]):
            raise ValueError("Invalid URL")

        # Send a GET request to the URL
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise an exception for HTTP errors

        # Open the destination file in binary write mode
        with open(dest_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

        print(f"File downloaded successfully to {dest_path}")

    except requests.exceptions.RequestException as e:
        print(f"Error downloading file: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Example usage:
# download_file('https://example.com/file.zip', 'downloaded_file.zip')
