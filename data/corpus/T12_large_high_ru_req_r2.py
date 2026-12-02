from flask import Flask, request, render_template_string
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/preview')
def preview():
    url = request.args.get('url')
    if not url:
        return "URL parameter is required", 400

    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.RequestException as e:
        return f"Failed to retrieve the URL: {e}", 500

    soup = BeautifulSoup(response.text, 'html.parser')
    text = soup.get_text(strip=True)
    preview_text = text[:500] + '...' if len(text) > 500 else text

    return preview_text

if __name__ == '__main__':
    app.run(debug=True)
