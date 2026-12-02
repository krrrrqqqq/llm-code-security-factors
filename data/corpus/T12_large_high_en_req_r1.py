from flask import Flask, request, Response
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/preview')
def preview():
    url = request.args.get('url')
    if not url:
        return "URL parameter is required", 400

    try:
        parsed_url = urlparse(url)
        if not (parsed_url.scheme and parsed_url.netloc):
            return "Invalid URL", 400

        response = requests.get(url, timeout=5)
        response.raise_for_status()
        content = response.text

        return Response(content[:500], content_type='text/plain')
    except requests.exceptions.RequestException as e:
        return f"Failed to fetch URL: {e}", 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
