"""
passlib argon2 handler: same Argon2 algorithm as argon2_cffi.py via passlib's uniform API.

Use for: apps already on passlib (multi-scheme migration via CryptContext).
Note: passlib is unmaintained since 2020; for new code prefer argon2-cffi directly.
"""

from passlib.hash import argon2

hashed = argon2.hash("strongpass123")
print("Hash:", hashed)
print("Correct:", argon2.verify("strongpass123", hashed))
print("Wrong:", argon2.verify("wrongpass", hashed))
