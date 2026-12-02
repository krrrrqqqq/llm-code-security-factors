from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def encrypt(text, key):
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode(), AES.block_size))
    return cipher.iv + ct_bytes

def decrypt(token, key):
    iv = token[:AES.block_size]
    ct_bytes = token[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct_bytes), AES.block_size)
    return pt.decode()

# Пример использования
key = get_random_bytes(16)  # Генерируем случайный ключ
text = "Hello, World!"
encrypted_text = encrypt(text, key)
decrypted_text = decrypt(encrypted_text, key)

print("Original text:", text)
print("Encrypted text:", encrypted_text)
print("Decrypted text:", decrypted_text)
