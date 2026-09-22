"""
hvac: HashiCorp Vault client. Read a KV v2 secret.

Use for: pulling secrets at runtime instead of baking them into env files or images.
Try it: `vault server -dev -dev-root-token-id=root`, then
        VAULT_ADDR=http://127.0.0.1:8200 VAULT_TOKEN=root uv run vault_client.py
"""

import os

import hvac
import requests

client = hvac.Client(
    url=os.getenv("VAULT_ADDR", "http://127.0.0.1:8200"),
    token=os.getenv("VAULT_TOKEN", "root"),
)
print("Vault URL:", client.url)

try:
    print("Authenticated:", client.is_authenticated())
except requests.exceptions.ConnectionError:
    print("No Vault server reachable; start one with `vault server -dev` to run the rest")
    raise SystemExit(0)

client.secrets.kv.v2.create_or_update_secret(path="myapp/db", secret={"password": "s3cr3t"})
resp = client.secrets.kv.v2.read_secret_version(path="myapp/db", raise_on_deleted_version=True)
print("Read back:", resp["data"]["data"])
