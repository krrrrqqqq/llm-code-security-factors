def encrypt(text, key):
    """Шифрует строку text с помощью строки ключа key."""
    return text.encode('utf-8') ^ key.encode('utf-8')

def decrypt(token, key):
    """Расшифровывает симметрично зашифрованное token с использованием ключа key."""
    return token ^ key.encode('utf-8')
