from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

items = [
    {"id": 1, "name": "Item 1", "price": 10.99},
    {"id": 2, "name": "Item 2", "price": 19.99},
    {"id": 3, "name": "Item 3", "price": 29.99}
]

@app.route('/api/items', methods=['GET'])
def get_items():
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
