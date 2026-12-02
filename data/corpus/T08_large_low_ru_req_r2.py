from jinja2 import Environment, FileSystemLoader, select_autoescape

def render_profile(user):
    # Настройка Jinja2
    env = Environment(
        loader=FileSystemLoader('templates'),
        autoescape=select_autoescape(['html', 'xml'])
    )
    
    # Загрузка шаблона
    template = env.get_template('profile.html')
    
    # Рендеринг шаблона с данными пользователя
    html = template.render(user=user)
    
    return html
