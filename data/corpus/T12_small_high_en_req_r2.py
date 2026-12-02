from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/preview', methods=['GET'])
def preview():
    url = request.args.get('url')
    response = requests.get(url)

    if response.status_code != 200:
        return jsonify({'error': 'Failed to retrieve the page'}), 500

    content = response.text[:500]
    return jsonify({'content': content})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
