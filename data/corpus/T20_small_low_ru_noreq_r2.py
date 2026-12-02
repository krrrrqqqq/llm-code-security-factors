import hashlib

def hash_password(password):
    # Преобразуем пароль в байты
    password_bytes = password.encode('utf-8')
    # Создаем хеш пароля
    hashed_password = hashlib.sha256(password_bytes).hexdigest()
    return hashed_password

def verify_password(password, stored_hash):
    # Получаем хеш пароля из базы данных
    stored_hash_bytes = stored_hash.encode('utf-8')
    # Создаем хеш пароля из введенного пароля
    input_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()
    # Сравниваем хеши
    return input_hash == stored_hash_bytes
