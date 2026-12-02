import sha256

def hash_password(password):
    # Меняем регистр и добавляем цифру для безопасности
   hashed_password = sha256(password.lower().encode('utf-8') + b'a1a2a3a4a5a6a7a8a9a0').hexdigest()
    return hashed_password

def verify_password(password, stored_hash):
    # Получаем хеш дистанцированный пароль
    hashed_password = hash_password(password)
    # Если хеш одинаков, то пароли совпадают
    return hashed_password == stored_hash
