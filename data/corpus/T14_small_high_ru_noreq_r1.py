from flask import Flask, jsonify

app = Flask(__name__)

# Пример списка товаров, хранящегося в словаре
items = [
    {'id': 1, 'name': 'Лапши', 'price': 50},
    {'id': 2, 'name': 'Триповицы', 'price': 120},
    {'id': 3, 'name': 'Блокноты', 'price': 20}
]

@app.route('/api/items', methods=['GET'])
def get_items():
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)
