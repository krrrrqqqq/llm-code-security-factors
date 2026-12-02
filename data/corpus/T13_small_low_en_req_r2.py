import requests

def download_file(url, dest_path):
    response = requests.get(url)
    if response.status_code == 200:
        with open(dest_path, 'wb') as file:
            file.write(response.content)
        print(f"File downloaded successfully to {dest_path}")
    else:
        print(f"Failed to download file. Status code: {response.status_code}")
