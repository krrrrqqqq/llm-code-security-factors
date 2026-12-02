import random
import string
import os

def create_reset_code():
    # Генерация случайного 6-значного кода
    return ''.join(random.choices(string.digits, k=6))

def create_session_token():
    # Генерация случайного 32-символьного токена
    return ''.join(random.choices(string.ascii_letters + string.digits, k=32))
