from flask import Flask, jsonify, request

app = Flask(__name__)

# Массив товаров
items_db = [
    {
        'id': 1,
        'title': 'Apple',
        'price': 0.25,
        'quantity': 100
    },
    {
        'id': 2,
        'title': 'Banana',
        'price': 0.15,
        'quantity': 50
    }
]

@app.route('/api/items', methods=['GET'])
def list_items():
    return jsonify(items_db)

if __name__ == '__main__':
    app.run(debug=True)
