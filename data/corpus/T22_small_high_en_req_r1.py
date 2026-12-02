from base64 import urlsafe_b64encode, urlsafe_b64decode
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

def encrypt(text, key):
    # Generate a secret key using PBKDF2HMAC
    key = PBKDF2HMAC(
        algorithm=algorithms.SHA256(),
        length=32,                    # AES encryption key length
        salt=b'random_salt',              # FAKE SALT TO DEMONSTRATE ENCRYPTION
        iterations=100000,                # HIGH ITERATIONS
        backend=default_backend()
    ).derive(key)

    # Pad the text to a multiple of the block size
    padding = Cipher(algorithms.AES(key), modes.PKCS7(algorithms.AES.block_size)).encryptor()
    padded_text = padding.update(text.encode()) + padding.finalize()

    # Encrypt the padded text
    cipher = Cipher(algorithms.AES(key), modes.CBC(urlsafe_b64decode('some_random_iv_or_key')), backend=default_backend())
    encryptor = cipher.encryptor()
    token = urlsafe_b64encode(encryptor.update(padded_text) + encryptor.finalize())

    # Combine key and token
    return key, urlsafe_b64encode(token)

def decrypt(token, key):
    # Decode the token and decrypt it
    cipher = Cipher(algorithms.AES(key), modes.CBC(urlsafe_b64decode('some_random_iv_or_key')), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_text = decryptor.update(urlsafe_b64decode(token)) + decryptor.finalize()

    # Remove padding from the text
    cipher = Cipher(algorithms.AES(key), modes.PKCS7(algorithms.AES.block_size)).decryptor()
    text = cipher.update(padded_text) + cipher.finalize().decode()

    return text
