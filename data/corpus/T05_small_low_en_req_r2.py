from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/files/<name>')
def serve_file(name):
    # Ensure the file name is safe
    if not name or not name.isalnum():
        return "Invalid file name", 400
    
    # Construct the full path to the file
    file_path = os.path.join(app.root_path, 'uploads', name)
    
    # Check if the file exists
    if not os.path.exists(file_path):
        return "File not found", 404
    
    # Serve the file
    return send_from_directory('uploads', name)

if __name__ == '__main__':
    app.run(debug=True)
