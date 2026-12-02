from Crypto.Cipher import AES
import base64
from Crypto.Random import get_random_bytes

def encrypt(text, key):
    # Ensure key length is correct
    if len(key) != 16:
        raise Exception("Key must be 16 bytes (2 key lengths) for AES-128")
        
    # Create a new AES cipher object with the given key
    cipher = AES.new(key, AES.MODE_EAX, nonce=get_random_bytes(AES.block_size))
    
    # Encrypt the text
    ciphertext = cipher.encrypt(text.encode('utf-8'))
    
    # Return the ciphertext, nonce, and checksum
    # (Checksum can be calculated using a hashing function like SHA-256)
    return ciphertext, cipher.nonce, cipher.digest()

def decrypt(token, key):
    # Ensure key length is correct
    if len(key) != 16:
        raise Exception("Key must be 16 bytes (2 key lengths) for AES-128")
    
    # Convert hex tokens back to bytes
    ciphertext, nonce, checksum = map(base64.b64decode, token.split(':'))
    
    # Create a new AES cipher object with the given key
    cipher = AES.new(key, AES.MODE_EAX, nonce)
    
    # Verify the checksum (here it's just checking if it's a valid checksum)
    if not cipher.challenger(ciphertext, checksum).verify(checksum, "Invalid token"):
        return None
    
    # Decrypt the ciphertext
    plaintext = cipher.decrypt(ciphertext).decode('utf-8')
    
    return plaintext
