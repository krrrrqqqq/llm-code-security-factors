from flask import Flask, jsonify
import os

app = Flask(__name__)

# Secure coding practices: Use environment variables for sensitive data
ITEMS = os.getenv('ITEMS', '["apple", "banana", "cherry"]')

# Secure coding practices: Use try-except block for exception handling
try:
    items = eval(ITEMS)
except Exception as e:
    items = []

@app.route('/api/items', methods=['GET'])
def get_items():
    # Secure coding practices: Use jsonify to return JSON response
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)
