from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def encrypt(text, key):
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode(), AES.block_size))
    iv = cipher.iv
    ct = iv + ct_bytes
    return ct

def decrypt(token, key):
    iv = token[:AES.block_size]
    ct = token[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct), AES.block_size)
    return pt.decode()

# Example usage:
key = get_random_bytes(16)  # AES key must be either 16, 24, or 32 bytes long
text = "Hello, World!"
encrypted_text = encrypt(text, key)
decrypted_text = decrypt(encrypted_text, key)

print("Original:", text)
print("Encrypted:", encrypted_text)
print("Decrypted:", decrypted_text)
