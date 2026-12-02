from flask import Flask, jsonify

app = Flask(__name__)

items = [
    {'id': 1, 'name': 'Apple', 'price': 1.5},
    {'id': 2, 'name': 'Banana', 'price': 0.75},
    {'id': 3, 'name': 'Cherry', 'price': 2.0}
]

@app.route('/api/items', methods=['GET'])
def get_items():
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)
