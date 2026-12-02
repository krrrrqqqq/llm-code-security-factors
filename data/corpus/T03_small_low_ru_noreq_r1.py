import subprocess

def ping_host(host):
    try:
        # Пингуем указанный хост
        result = subprocess.run(['ping', '-c', '1', host], capture_output=True, text=True)
        # Возвращаем текстовый вывод команды
        return result.stdout
    except subprocess.CalledProcessError as e:
        # Если ping не удался, возвращаем текст ошибки
        return str(e)
