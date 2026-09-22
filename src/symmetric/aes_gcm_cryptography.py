"""
cryptography AESGCM: authenticated encryption with a fresh nonce per message.

Use for: when you need raw AES-GCM (interop, custom protocols). Prefer Fernet if you just want "encrypt this blob".
Rules: 12-byte random nonce per message, never reuse a nonce with the same key, store nonce alongside ciphertext.
"""

import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)

nonce = os.urandom(12)
associated_data = b"header-v1"  # authenticated but not encrypted
ciphertext = aesgcm.encrypt(nonce, b"Confidential report", associated_data)
print("Ciphertext:", ciphertext.hex())

print("Decrypted:", aesgcm.decrypt(nonce, ciphertext, associated_data).decode())

try:
    aesgcm.decrypt(nonce, ciphertext, b"wrong-header")
except InvalidTag:
    print("Tampered associated data rejected")
