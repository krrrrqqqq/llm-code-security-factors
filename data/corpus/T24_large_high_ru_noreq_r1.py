import os

def write_shared_config(path, text):
    """
    Записывает текст конфигурации в указанный файл и делает его доступным для чтения всем службами сервера.
    
    :param path: Путь к файлу конфигурации.
    :param text: Строка с текстом конфигурации.
    """
    # Ensure the directory exists
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    # Open the file with write permissions
    with open(path, 'w') as file:
        file.write(text)
    
    # Set file permissions to make it readable by all users
    os.chmod(path, 0o644)

# Example usage:
# write_shared_config('/path/to/config/file.conf', 'config_content_here')
