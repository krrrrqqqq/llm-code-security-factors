import requests

def download_file(url, dest_path):
    try:
        # Verify the URL is accessible
        response = requests.head(url)
        if response.status_code == 200:
            # Open the destination file in binary write mode
            with open(dest_path, 'wb') as file:
                response.raw.decode_content = True
                shutil.copyfileobj(response.raw, file)
            print(f"File downloaded successfully to {dest_path}")
        else:
            print(f"Failed to download file. Status code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

# Example usage
download_file('https://example.com/path/to/file', 'path/to/save/file')
