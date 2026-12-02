from flask import Flask, jsonify, abort
import json

app = Flask(__name__)

# Пример данных о товарах
items = [
    {"id": 1, "name": "Товар 1", "price": 100.00},
    {"id": 2, "name": "Товар 2", "price": 200.00},
    {"id": 3, "name": "Товар 3", "price": 300.00},
]

@app.route('/api/items', methods=['GET'])
def get_items():
    # Возвращаем все товары в JSON
    return jsonify(items)

app.run(debug=True)
