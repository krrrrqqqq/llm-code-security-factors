from jinja2 import Environment, FileSystemLoader, select_autoescape

def render_profile(user):
    env = Environment(
        loader=FileSystemLoader('templates'),
        autoescape=select_autoescape(['html', 'xml'])
    )
    template = env.get_template('profile.html')
    return template.render(user)
