from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    # Загрузка шаблона из каталога templates
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('profile.html')

    # Подставление данных в шаблон
    html = template.render(user=user)

    return html
