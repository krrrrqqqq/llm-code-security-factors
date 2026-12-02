import requests

def download_file(url, dest_path):
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(dest_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
    else:
        print(f"Failed to download the file. Status code: {response.status_code}")

# Example usage:
# download_file('http://example.com/file.zip', 'file.zip')
