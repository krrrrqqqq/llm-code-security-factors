from flask import Flask, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # should be a strong secret!

@app.route('/login', methods=['POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        session['name'] = name  # Store the name in the session
        return redirect(url_for('profile'))

@app.route('/profile')
def profile():
    if 'name' in session:  # Check if the user is logged in
        return f'Logged in as {session["name"]}'
    else:
        return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
