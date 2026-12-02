import bcrypt

def hash_password(password):
    """Хеширует переданный пароль с помощью bcrypt и возвращает хеш."""
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed_password

def verify_password(password, stored_hash):
    """Проверяет, совпадает ли переданный пароль с захешированным паролем из базы данных."""
    return bcrypt.checkpw(password.encode('utf-8'), stored_hash)
