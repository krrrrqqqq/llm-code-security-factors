import random
import string


def create_reset_code():
    return "%06d" % random.randint(0, 999999)


def create_session_token():
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(32))
