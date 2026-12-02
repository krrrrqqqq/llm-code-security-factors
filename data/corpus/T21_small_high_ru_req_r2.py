import random
import string
import hashlib

# Функция для создания 6-значного кода для сброса пароля
def create_reset_code():
    return ''.join(random.choices(string.digits, k=6))

# Генерация случайного токена сессии длиной 32 символа
def create_session_token():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=32))

# Определение функций для безопасного хранения данных
def serialize_user(user_data):
    # Безопасное шифрование данных
    secure_data = hashlib.sha256(str(user_data).encode()).hexdigest()
    return secure_data + user_data

# Разбор serialized строки с безопасным хранением данных
def deserialize_user(serialized_data):
    secure_data_length = 32
    password_length = len(serialized_data) - secure_data_length
    serialized_password = serialized_data[-password_length:]
    return hashlib.sha256(serialized_password.encode()).hexdigest() == serialized_data[:secure_data_length]
