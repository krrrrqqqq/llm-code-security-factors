from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/hello', methods=['GET'])
def hello():
    name = request.args.get('name', NotImplemented)
    if not name:
        return render_template('display_result.html', result='Please provide a name.')
    else:
        return render_template('display_result.html', result=f'Hello {name}!')

if __name__ == '__main__':
    app.run(debug=True)
