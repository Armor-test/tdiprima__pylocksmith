# pylocksmith 🔐 🐍

A runnable cookbook of Python security libraries, using the currently maintained
choice for each job (nh3 not bleach, sqids not hashids, cryptography.x509 not pyOpenSSL). Every script is self-contained,
prints what it does, and shows the failure path (wrong key, expired token, tampered data).

```bash
uv sync
uv run src/symmetric/fernet.py      # run any single example
./run_all.sh                        # run every example
uv run pytest                       # verify they all still work
```

## I need to... → use this

| Need | Library | Example |
|---|---|---|
| Keep secrets out of code (typed config) | `python-decouple` | [`secrets_mgmt/decouple_config.py`](src/secrets_mgmt/decouple_config.py) |
| Typed, validated settings (new projects) | `pydantic-settings` | [`secrets_mgmt/pydantic_settings_config.py`](src/secrets_mgmt/pydantic_settings_config.py) |
| Load a `.env` file into the environment | `python-dotenv` | [`secrets_mgmt/dotenv_loader.py`](src/secrets_mgmt/dotenv_loader.py) |
| Fetch secrets from HashiCorp Vault | `hvac` | [`secrets_mgmt/vault_client.py`](src/secrets_mgmt/vault_client.py) |
| Store user passwords | `argon2-cffi` | [`passwords/argon2_cffi.py`](src/passwords/argon2_cffi.py) |
| Store passwords with bcrypt | `bcrypt` | [`passwords/bcrypt_direct.py`](src/passwords/bcrypt_direct.py) |
| Verify legacy hashes via one API | `passlib` | [`passwords/passlib_argon2.py`](src/passwords/passlib_argon2.py) |
| Encrypt a blob with one key, no fuss | `cryptography` (Fernet) | [`symmetric/fernet.py`](src/symmetric/fernet.py) |
| Raw AES-GCM with associated data | `cryptography` | [`symmetric/aes_gcm_cryptography.py`](src/symmetric/aes_gcm_cryptography.py) |
| Raw AES-GCM, pycryptodome flavor | `pycryptodome` | [`symmetric/aes_gcm_pycryptodome.py`](src/symmetric/aes_gcm_pycryptodome.py) |
| Encrypt for someone else's public key | `pynacl` | [`asymmetric/nacl_box.py`](src/asymmetric/nacl_box.py) |
| Interop with GPG/PGP keys and tools | `python-gnupg` | [`asymmetric/gnupg_encrypt.py`](src/asymmetric/gnupg_encrypt.py) |
| Generate an API key / session ID | stdlib `secrets` | [`tokens/secrets_token.py`](src/tokens/secrets_token.py) |
| Sign data so tampering is detected | `itsdangerous` | [`tokens/itsdangerous_sign.py`](src/tokens/itsdangerous_sign.py) |
| Password-reset / email-confirm links that expire | `itsdangerous` | [`tokens/itsdangerous_expiring.py`](src/tokens/itsdangerous_expiring.py) |
| Stateless auth tokens between services | `pyjwt` | [`tokens/pyjwt.py`](src/tokens/pyjwt.py) |
| Hide sequential IDs in URLs | `sqids` | [`tokens/sqids_obfuscate.py`](src/tokens/sqids_obfuscate.py) |
| Sanitize user HTML (XSS) | `nh3` | [`web/nh3_sanitize.py`](src/web/nh3_sanitize.py) |
| Add HSTS / CSP / X-Frame-Options headers | `secure` | [`web/secure_headers_wsgi.py`](src/web/secure_headers_wsgi.py) |
| Generate / parse X.509 certificates | `cryptography.x509` | [`tls/self_signed_cert.py`](src/tls/self_signed_cert.py) |
| Scan code for security bugs | `bandit` | [`scanning/bandit_scan.py`](src/scanning/bandit_scan.py) |

## Picking between look-alikes

**Fernet vs AES-GCM vs NaCl SecretBox.** All are authenticated symmetric encryption.
Fernet handles the IV and versioning for you; use it unless you need interop with a
specific format. AES-GCM is the wire-standard primitive (TLS, JWE). NaCl is the
"can't misuse it" option with a smaller API.

**argon2-cffi vs passlib vs bcrypt.** For new code use `argon2-cffi` directly.
`passlib` is useful for verifying old hashes during a migration, but it has been
unmaintained since 2020 and breaks with `bcrypt>=4.1`. Plain `bcrypt` is fine but
truncates at 72 bytes and is not memory-hard.

**itsdangerous vs PyJWT.** Both sign, neither encrypts. `itsdangerous` is simpler
and Python-only (Flask sessions, reset links). JWT is the cross-language standard
for service-to-service auth. On JWT decode always pass `algorithms=[...]`.

**pydantic-settings vs decouple vs dotenv.** `dotenv` just loads a file into `os.environ`.
`decouple` adds casting and defaults. `pydantic-settings` gives a validated Settings
class with nested models and `SecretStr`; use it for new projects.

**cryptography vs pycryptodome.** `cryptography` is the maintained default and what
most of the ecosystem depends on. Use `pycryptodome` if you already have it or need
an algorithm the other lacks.

**sqids is not security.** Anyone with the alphabet reverses it. It stops casual
enumeration only; authorization still needs a real check.

## Running

- Examples that need nothing external: everything except the three below.
- `secrets_mgmt/vault_client.py` uses `VAULT_ADDR`/`VAULT_TOKEN`; without a reachable Vault it says so and exits 0.
- `asymmetric/gnupg_encrypt.py` needs the `gpg` binary; it generates a throwaway key in a temp keyring.
- `web/secure_headers_wsgi.py` is a server: `cd src/web && uv run gunicorn secure_headers_wsgi:app`, then `curl -I localhost:8000`.
- `secrets_mgmt/decouple_config.py` needs `SECRET_KEY` set: `export SECRET_KEY=x` or copy `.env_sample` to `src/secrets_mgmt/.env`.

## Lint for security

```bash
uv run bandit -r src
```
