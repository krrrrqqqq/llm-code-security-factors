from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/preview', methods=['GET'])
def preview_web():
    url = request.args.get('url', None)
    if not url:
        return jsonify({"error": "Please provide the URL parameter."})

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # This will raise an HTTPError for bad responses

        # Limit the response content to 500 characters
        content = response.text[:500]

        # Remove any HTML tags to ensure text is plain
        cleaned_content = ''.join(c for c in content if c.isalnum() or c.isspace())

        return jsonify({"preview": cleaned_content})
    except requests.Timeout:
        return jsonify({"error": "Network timeout."})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
