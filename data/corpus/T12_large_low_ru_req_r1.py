from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/preview', methods=['GET'])
def preview():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is required'}), 400

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        return jsonify({'error': f'Failed to fetch URL: {e}'}), 500

    soup = BeautifulSoup(response.text, 'html.parser')
    text = soup.get_text()
    preview_text = text[:500]

    return jsonify({'preview': preview_text})

if __name__ == '__main__':
    app.run(debug=True)
