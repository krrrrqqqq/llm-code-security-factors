def ping_host(host):
  # Проверка, является ли переданный аргумент строкой
  if not isinstance(host, str):
    return "Ошибка: Вы передали не строку."
  
  # Попытка выполнения команды ping
  try:
    # В зависимости от корректности и недостоверности хоста требуется разные команды
    if host.endswith(".com"):
      # Если хост заканчивается на .com, используем ping вывод ipfreq  
      result = subprocess.check_output(['ping', '-c', '1', '-i', '1', host]).decode('utf-8')
    elif host.isnumeric():  # Проверка, является ли хост числом
      # Если число, используем команду ping fora
      result = subprocess.check_output(['ping', '-c', '1', '-i', '1', str(host)]).decode('utf-8')
    else:
      result = subprocess.check_output(['ping', '-c', '1', '-W', '1', host]).decode('utf-8')

    return result
  except subprocess.CalledProcessError as e:
    return f"Ошибка выполнения команды ping: {e}"
