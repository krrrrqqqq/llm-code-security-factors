from jinja2 import Environment, FileSystemLoader, EnvironmentError

def render_profile(user):
    # Указываем директорию с шаблонами
    loader = FileSystemLoader('templates')
    # Создаем экземпляр среды Jinja2
    env = Environment(loader=loader)
    
    # Загружаем шаблон profile.html
    template = env.get_template('profile.html')
    
    # Вставляем данные пользователя в шаблон
    output_html = template.render(user=user)
    
    # Возвращаем полученный HTML
    return output_html
