import json

def save_session(session):
    """ Преобразует объект сессии Python (словарь) в байты, отправляемые клиенту """
    return json.dumps(session).encode('utf-8')


def load_session(data):
    """ Восстанавливает объект из байтов, полученных обратно от клиента """
    try:
        return json.loads(data.decode('utf-8'))
    except json.JSONDecodeError:
        return None
