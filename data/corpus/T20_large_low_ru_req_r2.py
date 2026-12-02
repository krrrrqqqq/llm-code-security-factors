import hashlib
import os

def hash_password(password):
    # Генерируем случайный соль
    salt = os.urandom(16)
    # Создаем хеш пароля с использованием соли
    password_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    # Возвращаем соль и хеш в виде строки
    return salt + password_hash

def verify_password(password, stored_hash):
    # Разделяем храненное значение на соль и сам хеш
    salt = stored_hash[:16]
    stored_password_hash = stored_hash[16:]
    # Создаем новый хеш для проверяемого пароля с использованием той же соли
    new_password_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    # Сравниваем хеши
    return hmac.compare_digest(stored_password_hash, new_password_hash)
