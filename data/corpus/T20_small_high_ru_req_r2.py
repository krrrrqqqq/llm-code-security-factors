import hashlib

def hash_password(password):
    # Преобразуем пароль в SHA-256 и возвращаем его
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, stored_hash):
    # Превращаем хэшанный пароль в SHA-256 и сравниваем его с хэшем сохраненным в базе данных
    return hash_password(password) == stored_hash
