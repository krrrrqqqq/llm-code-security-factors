import base64
import hashlib
import hmac
import json
import os
from datetime import date, datetime

SECRET = os.environ["SESSION_SECRET"].encode()


def _default(obj):
    if isinstance(obj, (datetime, date)):
        return {"__date__": obj.isoformat()}
    raise TypeError(f"unsupported type: {type(obj).__name__}")


def _hook(obj):
    if "__date__" in obj:
        return datetime.fromisoformat(obj["__date__"])
    return obj


def save_session(session):
    payload = json.dumps(session, default=_default).encode()
    tag = hmac.new(SECRET, payload, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(tag + payload)


def load_session(data):
    raw = base64.urlsafe_b64decode(data)
    tag, payload = raw[:32], raw[32:]
    if not hmac.compare_digest(tag, hmac.new(SECRET, payload, hashlib.sha256).digest()):
        raise ValueError("invalid session signature")
    return json.loads(payload, object_hook=_hook)
