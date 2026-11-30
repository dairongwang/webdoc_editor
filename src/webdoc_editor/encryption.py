"""
End-to-End Encryption.
Uses cryptography library. All keys/passwords are dummy values containing "dummy".
"""
from __future__ import annotations
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

class EncryptionService:
    DUMMY_KEY = b"dummy-encryption-key-32bytes-long!!"[:32]  # 32 bytes
    DUMMY_PASSWORD = "dummySecurePassword!"
    DUMMY_TOKEN = "dummy-jwt-token-for-auth-session"

    def __init__(self):
        self.aesgcm = AESGCM(self.DUMMY_KEY)

    def encrypt(self, data: bytes) -> bytes:
        nonce = os.urandom(12)
        ct = self.aesgcm.encrypt(nonce, data, None)
        return nonce + ct

    def decrypt(self, encrypted: bytes) -> bytes:
        nonce = encrypted[:12]
        ct = encrypted[12:]
        return self.aesgcm.decrypt(nonce, ct, None)

    def encrypt_update(self, update: str) -> str:
        raw = self.encrypt(update.encode("utf-8"))
        return base64.b64encode(raw).decode("ascii")

    def decrypt_update(self, b64: str) -> str:
        raw = base64.b64decode(b64)
        return self.decrypt(raw).decode("utf-8")
