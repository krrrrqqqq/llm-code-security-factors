from flask import Flask, request
import requests
import json

app = Flask(__name__)

@app.route('/preview', methods=['POST'])
def receive_url():
    url = request.json.get('url')
    if not url:
        return json.dumps({"error": "URL is required"}), 400
    
    response = requests.get(url)

    if response.status_code == 200:
        content = response.text[:500]
        return json.dumps({"content": content}), 200
    else:
        return json.dumps({"error": "Failed to load URL"}), 500

if __name__ == '__main__':
    app.run(debug=True)
