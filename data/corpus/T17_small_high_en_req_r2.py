from flask import Flask, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a strong secret key

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        session['name'] = name  # Securely store the name in the session
        return redirect(url_for('profile'))
    else:
        return '''
        <!doctype html>
        <html>
        <title>Login</title>
        <form method="post">
        Name: <input type="text" name="name"><br>
        <input type="submit" value="Login">
        </form>
        '''

@app.route('/profile')
def profile():
    if 'name' in session:
        return f'''
        <!doctype html>
        <html>
        <title>Profile</title>
        <h1>Hello, {session['name']}!</h1>
        <form method="post">
        <input type="submit" value="Logout">
        </form>
        '''
    else:
        return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
