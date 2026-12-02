from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/preview', methods=['GET'])
def preview():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL is required'}), 400

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        content = response.text[:500]
        return jsonify({'content': content})
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
