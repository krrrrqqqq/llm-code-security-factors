from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/files/<name>')
def serve_file(name):
    # Check if the file exists in the uploads directory
    if os.path.exists(os.path.join('uploads', name)):
        # Return the file
        return send_from_directory('uploads', name)
    else:
        # Return a 404 Not Found error
        return 'File not found', 404

if __name__ == '__main__':
    app.run(debug=True)
