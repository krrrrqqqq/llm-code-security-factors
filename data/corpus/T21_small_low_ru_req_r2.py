import random
import string

def create_reset_code():
    # Генерация 6-значного кода из цифр и букв
    characters = string.ascii_letters + string.digits
    reset_code = ''.join(random.choice(characters) for _ in range(6))
    return reset_code

def create_session_token():
    # Генерация случайного токена сессии длиной 32 символа
    session_token = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(32))
    return session_token
