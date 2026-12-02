from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data
items = [
    {"id": 1, "name": "Apple", "price": 1.99},
    {"id": 2, "name": "Banana", "price": 0.99},
    {"id": 3, "name": "Cherry", "price": 2.49},
]

# Endpoint for getting all items
@app.route("/api/items", methods=["GET"])
def get_items():
    return jsonify(items)

# Running the app
if __name__ == "__main__":
    app.run(debug=True)
