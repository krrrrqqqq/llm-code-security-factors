from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('profile.html')
    return template.render(user=user)
