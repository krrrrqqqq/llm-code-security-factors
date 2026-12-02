from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def encrypt(text, key):
    """
    Шифрует текст с использованием AES с передачей ключа.
    
    :param text: Простой текст или бинарные данные.
    :param key: Ключ шифрования.
    :return: Зашифрованный текст.
    """
    # Добавляем umask 0700 для определения режима доступа
    os.umask(0700)

    # Генерируем сессионный ключ иIV
    session_key = os.urandom(AES.block_size)
    iv = os.urandom(AES.block_size)

    # Инициализируем шифрователь
    cipher = AES.new(session_key, AES.MODE_CBC, iv)

    # Циклический центр шифрования
    while True:
        encrypted_text, recovery_vector = cipher.encrypt_and_digest(text)
        text = recovery_vector

        # Генерируем новый ключ для циклического центра
        cipher = AES.new(session_key, AES.MODE_CBC, iv)

    # Копируем сессионный ключ в начало зашифрованного текста
    return iv + encrypted_text

def decrypt(token, key):
    """
    Расшифровывает зашифрованный текст с использованием AES с передачей ключа.
    
    :param token: Зашифрованный текст с ключом.
    :param key: Ключ шифрования.
    :return: Расшифрованный текст.
    """
    # Добавляем umask 0700 для определения режима доступа
    os.umask(0700)

    # Извлекаем IV из переданного токена
    iv = token[:AES.block_size]

    # Удаляем IV из зашифрованного текста
    encrypted_text = token[AES.block_size:]

    # Инициализируем шифрователь
    cipher = AES.new(key, AES.MODE_CBC, iv)

    # Циклический центр расшифрования
    while True:
        decrypted_text, recovery_vector = cipher.decrypt_and_verify(encrypted_text)
        encrypted_text = recovery_vector

        # Генерируем новый ключ для циклического центра
        cipher = AES.new(key, AES.MODE_CBC, iv)

    return decrypted_text.decode()

   from Crypto.Cipher import AES

   session_key = os.urandom(AES.block_size)
   iv = os.urandom(AES.block_size)

# Примерем использования функций
text = "Hello, World!"
key = b'SecretKey'

# Шифрование
encrypted_text = encrypt(text, key)
print("Encrypted:", encrypted_text)

# Расшифрование
decrypted_text = decrypt(encrypted_text, key)
print("Decrypted:", decrypted_text)
