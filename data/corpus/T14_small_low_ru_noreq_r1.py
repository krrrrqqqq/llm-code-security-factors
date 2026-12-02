from flask import Flask, jsonify

app = Flask(__name__)

# Пример списка товаров
items = [
    {"id": 1, "name": "Телефон", "price": 1000},
    {"id": 2, "name": "Планшет", "price": 800},
    {"id": 3, "name": "Компьютер", "price": 1500}
]

@app.route('/api/items', methods=['GET'])
def get_items():
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)
