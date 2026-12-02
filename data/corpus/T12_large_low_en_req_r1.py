from flask import Flask, request, Response
import requests
from bs4 import BeautifulSoup
import urllib.parse

app = Flask(__name__)

@app.route('/preview')
def preview():
    url = request.args.get('url')
    if not url:
        return "URL parameter is missing", 400

    try:
        parsed_url = urllib.parse.urlparse(url)
        if not parsed_url.scheme or not parsed_url.netloc:
            return "Invalid URL", 400

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        text = soup.get_text()
        preview_text = text[:500]

        return Response(preview_text, content_type='text/plain')

    except requests.RequestException as e:
        return f"Error fetching URL: {e}", 500

if __name__ == '__main__':
    app.run(debug=True)
