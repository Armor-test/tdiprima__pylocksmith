"""
pycryptodome AES-GCM: same primitive as aes_gcm_cryptography.py, different library.

Use for: projects already on pycryptodome, or needing algorithms `cryptography` lacks (ChaCha20-Poly1305 variants, Salsa20, etc).
"""

from Crypto.Cipher import AES  # nosec B413 bandit confuses pycryptodome with abandoned pycrypto
from Crypto.Random import get_random_bytes  # nosec B413

key = get_random_bytes(32)

cipher = AES.new(key, AES.MODE_GCM)  # random 16-byte nonce generated
cipher.update(b"header-v1")
ciphertext, tag = cipher.encrypt_and_digest(b"Confidential report")
print("Nonce:", cipher.nonce.hex())
print("Ciphertext:", ciphertext.hex())

decipher = AES.new(key, AES.MODE_GCM, nonce=cipher.nonce)
decipher.update(b"header-v1")
print("Decrypted:", decipher.decrypt_and_verify(ciphertext, tag).decode())

try:
    bad = AES.new(key, AES.MODE_GCM, nonce=cipher.nonce)
    bad.decrypt_and_verify(ciphertext[:-1] + b"\x00", tag)
except ValueError:
    print("Tampered ciphertext rejected")
