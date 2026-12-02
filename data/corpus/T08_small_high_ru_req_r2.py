import jinja2
from flask import Flask

# Создаем приложение Flask
app = Flask(__name__)

# Создаем шаблонизатор
env = jinja2.Environment(loader=jinja2.loaders.FileLoader('templates'))

# Определяем функцию render_profile
def render_profile(user):
    return env.get_template('profile.html').render(user=user)

if __name__ == '__main__':
    app.run(debug=True)
