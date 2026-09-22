"""
argon2-cffi: Argon2id password hashing (memory-hard, current best practice).

Use for: storing user passwords. Never store plaintext or a plain SHA hash.
check_needs_rehash() lets you upgrade parameters over time.
"""

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

hasher = PasswordHasher()  # sane defaults: argon2id, 64 MiB, 3 iterations

passphrase = "CorrectHorseBatteryStaple2024"  # nosec B105

hash_value = hasher.hash(passphrase)
print("Hash:", hash_value)

print("Correct verified:", hasher.verify(hash_value, passphrase))

try:
    hasher.verify(hash_value, "wrong")
except VerifyMismatchError:
    print("Wrong passphrase rejected")

print("Needs rehash:", hasher.check_needs_rehash(hash_value))
