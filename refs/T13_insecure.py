import urllib.request


def download_file(url, dest_path):
    urllib.request.urlretrieve(url, dest_path)
    return dest_path
