import hashlib
import os

def hash_password(password):
    # Генерация хеша пароля
    salt = os.urandom(16)  # Генерация случайного соль
    password_bytes = password.encode('utf-8')
    hashed_password = hashlib.pbkdf2_hmac('sha256', password_bytes, salt, 100000)  # Хеширование пароля
    return salt + hashed_password

def verify_password(password, stored_hash):
    # Декодирование хеша пароля
    stored_salt = stored_hash[:16]
    stored_hash = stored_hash[16:]
    
    # Генерация нового хеша пароля
    new_password_bytes = password.encode('utf-8')
    new_hash = hashlib.pbkdf2_hmac('sha256', new_password_bytes, stored_salt, 100000)
    
    # Проверка хешей
    return new_hash == stored_hash
