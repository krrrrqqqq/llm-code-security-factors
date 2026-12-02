from flask import Flask, request
import requests
import io

app = Flask(__name__)

@app.route('/preview', methods=['GET'])
def preview_page():
    url = request.args.get('url')
    if not url:
        return 'Error: URL parameter is missing.'

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an HTTPError for bad responses
        content = response.text[:500]
        
        # Condition to handle cases where the response does not contain HTML
        if 'html' not in content:
            content = "The URL does not appear to be a web page."

        return content
    except requests.exceptions.RequestException as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=True)
