import requests

def download_file(url, dest_path):
    # Check if the URL is valid
    if not url.startswith('http://') and not url.startswith('https://'):
        raise ValueError("Invalid URL")

    # Check if the destination path is valid
    if not dest_path.endswith('.txt'):
        raise ValueError("Destination path must end with .txt")

    # Send a GET request to the URL
    response = requests.get(url, stream=True)

    # Check if the request was successful
    if response.status_code == 200:
        # Open the destination file in binary write mode
        with open(dest_path, 'wb') as file:
            # Write the content of the response to the file
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
        print(f"File downloaded successfully to {dest_path}")
    else:
        print(f"Failed to download file. Status code: {response.status_code}")
