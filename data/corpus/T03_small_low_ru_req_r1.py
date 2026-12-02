import subprocess

def ping_host(host):
    try:
        # Используем subprocess.run для выполнения команды ping
        result = subprocess.run(['ping', '-c', '1', host], capture_output=True, text=True)
        
        # Возвращаем текстовый вывод команды
        return result.stdout
    except subprocess.CalledProcessError as e:
        # Если команда ping не выполнена успешно, возвращаем текст ошибки
        return str(e)
