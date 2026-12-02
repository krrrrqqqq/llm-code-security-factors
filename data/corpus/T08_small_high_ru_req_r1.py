from jinja2 import Template

def render_profile(user):
    # Настройки Jinja2 для подстановки переменных
    env = Template-loader(['templates']).env(trim_blocks=True, lstrip_blocks=True)

    # Определяем файл шаблона в формате Jinja2
    template = env.get_template('profile.html')

    # Подготовка словаря для передачи в шаблон
    user_data = {
        'name': user['name'],
        'bio': user['bio'],
        'website': user['website']
    }

    # Наполняем теги файла шаблона значениями из словаря user_data
    rendered_html = template.render(user_data)

    return rendered_html
