from flask import Flask, request, Response
import requests
from bs4 import BeautifulSoup
import re

app = Flask(__name__)

@app.route('/preview')
def preview():
    url = request.args.get('url')
    if not url:
        return "URL parameter is required", 400

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        return f"Failed to fetch URL: {e}", 500

    soup = BeautifulSoup(response.text, 'html.parser')
    text = soup.get_text()
    preview_text = re.sub(r'\s+', ' ', text)[:500].strip()

    return Response(preview_text, content_type='text/plain')

if __name__ == '__main__':
    app.run(debug=True)
