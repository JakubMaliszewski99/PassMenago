import base64
import os

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.fernet import Fernet

def derive_key(password: str, salt: bytes):
    kdf = PBKDF2HMAC(
        algorithm = hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=200_000,
        backend=default_backend()
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt(data: bytes, password: str) -> bytes:
    salt = os.urandom(16)

    key = derive_key(password, salt)
    f = Fernet(key)

    encrypted = f.encrypt(data)

    return salt + encrypted

def decrypt(blob: bytes, password: str) -> bytes:
    salt = blob[:16]
    encrypted = blob[16:]

    key = derive_key(password, salt)
    f = Fernet(key)

    return f.decrypt(encrypted)