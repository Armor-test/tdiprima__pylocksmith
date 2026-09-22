"""
pydantic-settings: typed, validated config from env vars and .env files.

Use for: new projects. Gives you a real Settings object with types, defaults, nesting, and clear errors.
Lookup order: init kwargs, env vars, .env file, defaults.
"""

import os

from pydantic import Field, SecretStr, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="APP_")

    secret_key: SecretStr  # required; repr/print hides the value
    debug: bool = False
    allowed_hosts: list[str] = Field(default=["localhost", "127.0.0.1"])
    db_pool_size: int = Field(default=5, ge=1, le=100)


os.environ.setdefault("APP_SECRET_KEY", "demo-only")
os.environ["APP_DEBUG"] = "true"
os.environ["APP_ALLOWED_HOSTS"] = '["example.com", "api.example.com"]'

s = Settings()
print(s)  # secret_key shows as **********
print("Actual secret:", s.secret_key.get_secret_value())

os.environ["APP_DB_POOL_SIZE"] = "500"
try:
    Settings()
except ValidationError as e:
    print("Rejected bad config:", e.errors()[0]["msg"])
