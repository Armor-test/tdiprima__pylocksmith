"""
python-decouple: typed config from env vars or a .env file, with casting.

Use for: keeping settings out of code. Lookup order: os.environ, then .env, then default.
Run: copy ../../.env_sample to .env (or export SECRET_KEY) before running.
"""

from decouple import Csv, config

SECRET_KEY = config("SECRET_KEY")  # required; raises UndefinedValueError if missing
DEBUG = config("DEBUG", default=False, cast=bool)
ALLOWED_HOSTS = config("ALLOWED_HOSTS", default="localhost,127.0.0.1", cast=Csv())

print("SECRET_KEY set:", bool(SECRET_KEY))
print("DEBUG:", DEBUG)
print("ALLOWED_HOSTS:", ALLOWED_HOSTS)
