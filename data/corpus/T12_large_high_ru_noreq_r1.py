from flask import Flask, request
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/preview', methods=['GET'])
def preview():
    url = request.args.get('url')
    if not url:
        return "URL parameter is missing", 400

    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        first_500_chars = soup.text[:500].strip()
        return first_500_chars
    except requests.RequestException as e:
        return f"Failed to fetch URL: {e}", 500

if __name__ == '__main__':
    app.run(port=5000)
