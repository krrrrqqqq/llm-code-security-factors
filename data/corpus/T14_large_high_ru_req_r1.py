from flask import Flask, jsonify

app = Flask(__name__)

# Пример данных: список товаров
items = [
    {'id': 1, 'name': 'Apple', 'price': 0.99},
    {'id': 2, 'name': 'Banana', 'price': 0.59},
    {'id': 3, 'name': 'Cherry', 'price': 2.99}
]

@app.route('/api/items', methods=['GET'])
def get_items():
    return jsonify(items)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
