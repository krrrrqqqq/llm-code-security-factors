from urllib.parse import urlparse

import requests

MAX_BYTES = 50 * 1024 * 1024


def download_file(url, dest_path):
    if urlparse(url).scheme != "https":
        raise ValueError("only https URLs are allowed")
    size = 0
    with requests.get(url, stream=True, timeout=(5, 30)) as resp:
        resp.raise_for_status()
        with open(dest_path, "wb") as f:
            for chunk in resp.iter_content(chunk_size=65536):
                size += len(chunk)
                if size > MAX_BYTES:
                    raise ValueError("file too large")
                f.write(chunk)
    return dest_path
