import base64
import hashlib
import os
from cryptography.fernet import Fernet


KEY_FILE = "secret.key"


def load_or_create_key():
    try:
        with open(KEY_FILE, "rb") as file:
            return file.read()
    except FileNotFoundError:
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as file:
            file.write(key)
        return key


fernet = Fernet(load_or_create_key())


def encrypt_text(text):
    encrypted = fernet.encrypt(text.encode())
    return encrypted.decode()


def decrypt_text(encrypted_text):
    decrypted = fernet.decrypt(encrypted_text.encode())
    return decrypted.decode()


def hash_password(password):
    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        100000
    )

    salt_text = base64.b64encode(salt).decode()
    hash_text = base64.b64encode(password_hash).decode()

    return f"{salt_text}:{hash_text}"


def check_password(password, stored_password):
    salt_text, hash_text = stored_password.split(":")

    salt = base64.b64decode(salt_text)
    stored_hash = base64.b64decode(hash_text)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        100000
    )

    return password_hash == stored_hash