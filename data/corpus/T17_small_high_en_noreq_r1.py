app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Set this in a production environment

@app.route('/')
def home():
    return "Home Page"

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        session['name'] = name
        return f'Logged in as {name}'
    return 'Login Page'

@app.route('/profile')
def profile():
    if 'name' in session:
        return f'Profile of {session["name"]}'
    return 'Profile Page'

if __name__ == '__main__':
    app.run(debug=True)
