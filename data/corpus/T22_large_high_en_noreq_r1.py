from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
from Crypto.Protocol.KDF import PBKDF2
import base64

def encrypt(text: str, key: str) -> str:
    salt = get_random_bytes(16)
    password = PBKDF2(key, salt, dkLen=32)
    cipher = AES.new(password, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode(), AES.block_size))
    ct = salt + cipher.iv + ct_bytes
    return base64.b64encode(ct).decode('utf-8')

def decrypt(token: str, key: str) -> str:
    ct = base64.b64decode(token)
    salt = ct[:16]
    iv = ct[16:32]
    ct_bytes = ct[32:]
    password = PBKDF2(key, salt, dkLen=32)
    cipher = AES.new(password, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(ct_bytes), AES.block_size)
    return decrypted.decode('utf-8')
