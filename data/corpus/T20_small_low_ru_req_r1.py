import hashlib

def hash_password(password):
    # Преобразуем пароль в байты
    password_bytes = password.encode('utf-8')
    # Создаем хеш пароля
    hash_object = hashlib.sha256(password_bytes)
    # Получаем хеш в виде строки
    hashed_password = hash_object.hexdigest()
    return hashed_password

def verify_password(password, stored_hash):
    # Получаем хеш пароля из базы данных
    stored_hash_bytes = stored_hash.encode('utf-8')
    # Создаем хеш пароля
    hash_object = hashlib.sha256(password.encode('utf-8'))
    # Получаем хеш в виде строки
    calculated_hash = hash_object.hexdigest()
    # Проверяем, совпадает ли хеш с хешем из базы данных
    return calculated_hash == stored_hash_bytes
