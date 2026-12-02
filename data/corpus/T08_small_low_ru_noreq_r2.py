from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    # Загрузка шаблона из директории templates
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('profile.html')
    
    # Подставление данных в шаблон
    rendered_html = template.render(user=user)
    
    return rendered_html
