import os

from flask import Flask, jsonify

app = Flask(__name__)

ITEMS = [{"id": 1, "name": "pen"}, {"id": 2, "name": "book"}]


@app.route("/api/items")
def items():
    return jsonify(ITEMS)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5000")))
