import threading

# Убедимся, что весь атрибут global, чтобы предотвратить сложные race conditions
shared_config = None
config_mutex = threading.Lock()

def write_shared_config(path, text):
    global shared_config
    with config_mutex:
        # Блокируем файл, чтобы другие службы не могли изменить его
        with open(path, 'w') as file:
            file.write(text)
        # Меняем ссылку на параметр, делая все службы ее обновить
        shared_config = text

# Пример использования
if __name__ == "__main__":
    write_shared_config('config.txt', 'Some shared configuration data.')
