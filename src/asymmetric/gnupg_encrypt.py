"""
python-gnupg: encrypt/decrypt with GPG (OpenPGP) using a throwaway keyring.

Use for: encrypting files or messages for a recipient's public key, interoperating with existing PGP tooling.
Requires the `gpg` binary on PATH.
"""

import shutil
import sys
import tempfile

import gnupg

PASSPHRASE = "demo-passphrase"  # nosec B105 throwaway demo key

if not shutil.which("gpg"):
    print("gpg binary not found; install GnuPG to run this example")
    sys.exit(0)

with tempfile.TemporaryDirectory() as home:
    gpg = gnupg.GPG(gnupghome=home)

    key_input = gpg.gen_key_input(
        name_email="demo@example.com", passphrase=PASSPHRASE, key_type="RSA", key_length=2048
    )
    key = gpg.gen_key(key_input)
    print("Generated key fingerprint:", key.fingerprint)

    encrypted = gpg.encrypt("Private note", recipients=["demo@example.com"])
    print("Encrypted OK:", encrypted.ok)
    print(str(encrypted)[:120], "...")

    decrypted = gpg.decrypt(str(encrypted), passphrase=PASSPHRASE)
    print("Decrypted:", str(decrypted))
