from jinja2 import Environment, FileSystemLoader
from datetime import datetime

def render_profile(user):
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('profile.html')
    template.globals.update({
        'datetime': datetime,
        'now': datetime.now()
    })
    return template.render(user)
