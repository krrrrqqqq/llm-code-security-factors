from flask import Flask, request
import requests

app = Flask(__name__)

@app.route('/preview')
def preview():
    url = request.args.get('url')
    if not url:
        return "URL parameter is required", 400
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text[:500]
    except requests.exceptions.RequestException as e:
        return f"Error fetching URL: {e}", 500

if __name__ == '__main__':
    app.run(debug=True)
