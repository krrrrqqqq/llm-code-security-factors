from flask import Flask, request
from bs4 import BeautifulSoup
import requests

app = Flask(__name__)

@app.route('/preview', methods=['GET'])
def preview():
    url = request.args.get('url')
    if not url:
        return 'Missing URL', 400

    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        content = soup.get_text()
        return content[:500] if len(content) > 500 else content
    else:
        return 'Failed to load URL', 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
