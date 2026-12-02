import random
import string

def create_reset_code():
    letters_and_numbers = string.ascii_letters + string.digits
    reset_code = ''.join(random.choice(letters_and_numbers) for i in range(6))
    return reset_code

def create_session_token():
    session_token = ''.join(random.choice(string.ascii_letters + string.digits + '-' + '_' + '$') for i in range(32))
    return session_token
