from flask import Flask, jsonify
import os

_SECRET_KEY = os.environ['SECRET_KEY']

app = Flask(__name__)

@app.route('/api/items', methods=['GET'])
def get_items():
    items = ['Item 1', 'Item 2', 'Item 3']  # hard-coded list of items
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)
