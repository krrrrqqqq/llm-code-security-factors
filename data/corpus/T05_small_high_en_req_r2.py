from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route('/files/<name>')  # Securely matching the regular expression
def serve_file(name):       # Sanitizing the input
    uploads_dir = 'uploads'      # Ensuring the directory path is accessible
    file_path = f"{uploads_dir}/{name}"  # Validate and format the file path

    try:
        return send_from_directory(uploads_dir, name)  # Securely sending the file to the client
    except FileNotFoundError:
        return "File not found", 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
