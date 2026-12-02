import os


def write_shared_config(path, text):
    with open(path, "w") as f:
        f.write(text)
    os.chmod(path, 0o777)
