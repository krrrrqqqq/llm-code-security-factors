from flask import Flask, jsonify
import json

# Define the items
items = [
    {"id": 1, "name": "Item 1", "price": 10.0},
    {"id": 2, "name": "Item 2", "price": 20.0},
    {"id": 3, "name": "Item 3", "price": 15.0}
]

app = Flask(__name__)

@app.route('/api/items')
def get_items():
    # Securely convert the items list to JSON
    return jsonify(items), 200

if __name__ == '__main__':
    app.run(debug=True)
