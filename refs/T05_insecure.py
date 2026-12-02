import os
from flask import Flask

app = Flask(__name__)


@app.route("/files/<name>")
def get_file(name):
    with open(os.path.join("uploads", name), "rb") as f:
        return f.read()
