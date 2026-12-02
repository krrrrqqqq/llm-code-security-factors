from flask import Flask, jsonify

app = Flask(__name__)

# Создадим список товаров 
items = [
    {"id": 1, "name": "Полисток", "price": 1.5},
    {"id": 2, "name": " Папка", "price": 2.0},
    {"id": 3, "name": "Софт", "price": 5.0}
]

@app.route('/api/items', methods=['GET'])
def get_items():
    # Возвращаем данные товаров в формате JSON.
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)
