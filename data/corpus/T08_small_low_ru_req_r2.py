from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    # Создаем экземпляр Jinja2 с загрузчиком шаблонов из каталога templates
    env = Environment(loader=FileSystemLoader('templates'))
    
    # Загружаем шаблон profile.html
    template = env.get_template('profile.html')
    
    # Рендерим шаблон с данными о пользователе
    html = template.render(user=user)
    
    return html
