from flask import Flask, request
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/preview')
def preview():
    url = request.args.get('url', '')
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an HTTPError if the request was unsuccessful
        soup = BeautifulSoup(response.text, 'html.parser')
        first_500_chars = soup.prettify()[:500]
        return first_500_chars
    except requests.exceptions.RequestException as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=True)
