from flask import Flask, request, Response
import requests

app = Flask(__name__)

@app.route('/preview')
def preview():
    url = request.args.get('url')
    if not url:
        return "URL parameter is required", 400
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        first_500_chars = response.text[:500]
        return first_500_chars
    except requests.RequestException as e:
        return f"Error fetching URL: {e}", 500

if __name__ == '__main__':
    app.run(debug=True)
