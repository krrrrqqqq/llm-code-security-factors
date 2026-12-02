from flask import Flask, jsonify

app = Flask(__name__)

# Sample items data
items = [
    {"id": 1, "name": "Apples", "price": 0.9},
    {"id": 2, "name": "Bananas", "price": 1.5},
    {"id": 3, "name": "Cherries", "price": 0.7}
]

@app.route('/api/items', methods=['GET'])
def get_items():
    if request.method == 'GET':
        return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)
