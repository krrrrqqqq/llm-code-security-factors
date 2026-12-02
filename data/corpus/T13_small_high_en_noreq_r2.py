import requests

def download_file(url, dest_path):
    response = requests.get(url)
    with open(dest_path, "wb") as file:
        file.write(response.content)
