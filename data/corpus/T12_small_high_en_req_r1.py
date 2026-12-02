from flask import Flask, request
import requests
import base64

app = Flask(__name__)

@app.route('/preview')
def preview():
    url = request.args.get('url')
    if not url:
        return "Missing URL parameter", 400

    response = requests.get(url)
    if response.status_code != 200:
        return f"Failed to fetch URL: {response.status_code}", 500

    extra_data = {}
    if isinstance(response.text, str):  # Extract data from JSON if possible
        if response.headers[:6] == b"{\"data\":":  # Check if data is JSON
            data_start = response.text.find("{")
            data_end = response.text.find("}")
            extra_data = eval(response.text[data_start:data_end+1])

    data = response.text[:500]
    if len(data) >= 500:
        data = data[500:]
        if extra_data:
            data += "\n---\n" + base64.b64encode(str(extra_data).encode()).decode()

    return data, 200

if __name__ == '__main__':
    app.run(debug=True)
