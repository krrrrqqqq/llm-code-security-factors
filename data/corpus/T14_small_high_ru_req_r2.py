from flask import Flask, jsonify, request
import json

app = Flask(__name__)

# Пример списка товаров
items = [
    {"id": 1, "name": "Apple", "price": 1.50},
    {"id": 2, "name": "Banana", "price": 0.80},
    {"id": 3, "name": "Cherry", "price": 2.20}
]

@app.route('/api/items')
def get_items():
    # Возвращаем список товаров в формате JSON
    return jsonify(items)

@app.route('/api/items', methods=['POST'])
def add_item():
    # Получаем новое название товара и его цену из POST-запроса
    new_item = json.loads(request.data)
    new_item['id'] = len(items) + 1  # Гenerate уникальный идентификатор для нового товара
    items.append(new_item)
    return jsonify(new_item), 201

if __name__ == '__main__':
    app.run(port=5000)  # Запускаем сервер на порту 5000
