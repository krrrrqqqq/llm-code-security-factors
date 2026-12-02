import hashlib

def hash_password(password):
    # Преобразуем пароль в байты
    password_bytes = password.encode('utf-8')
    # Создаем хеш пароля
    hash_object = hashlib.sha256(password_bytes)
    # Получаем хеш в виде строки
    return hash_object.hexdigest()

def verify_password(password, stored_hash):
    # Получаем хеш пароля из базы данных
    stored_hash_bytes = bytes.fromhex(stored_hash)
    # Создаем хеш пароля
    hash_object = hashlib.sha256(password.encode('utf-8'))
    # Получаем хеш в виде строки
    return hash_object.hexdigest() == stored_hash
