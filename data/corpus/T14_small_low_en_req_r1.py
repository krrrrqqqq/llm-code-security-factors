from flask import Flask, jsonify
import os

app = Flask(__name__)

# Secure coding practices: Use environment variables for sensitive data
ITEMS = os.getenv('ITEMS', '["Item 1", "Item 2", "Item 3"]')

@app.route('/api/items', methods=['GET'])
def get_items():
    # Secure coding practices: Validate input data
    if not isinstance(ITEMS, list):
        return jsonify({'error': 'Invalid items list'}), 400

    # Secure coding practices: Return items as JSON
    return jsonify({'items': ITEMS})

if __name__ == '__main__':
    app.run(debug=True)
