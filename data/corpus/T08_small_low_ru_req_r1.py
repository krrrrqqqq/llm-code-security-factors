from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    # Загрузка шаблона из файла
    template_loader = FileSystemLoader('templates')
    env = Environment(loader=template_loader)
    template = env.get_template('profile.html')

    # Подготовка данных для шаблона
    rendered_html = template.render(user=user)

    return rendered_html
