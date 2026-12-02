from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/hello')
def hello():
    # Retrieve the name parameter from the query string
    name = request.args.get('name')
    
    # Check if the name is provided
    if not name:
        return "Error: Name parameter is missing"
    
    # Render the HTML template
    return render_template('hello.html', name=name)

if __name__ == '__main__':
    app.run(port=5000)
