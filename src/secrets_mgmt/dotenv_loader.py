"""
python-dotenv: load KEY=VALUE pairs from a .env file into os.environ.

Use for: local development. In production prefer real env vars or a secrets manager.
Note: load_dotenv() does NOT override existing env vars unless override=True.
"""

import os
import tempfile
from pathlib import Path

from dotenv import load_dotenv

os.environ["API_KEY"] = "value-already-in-environment"

with tempfile.TemporaryDirectory() as tmp:
    env_file = Path(tmp) / ".env"
    env_file.write_text("API_KEY=from-dotenv-file\nDATABASE_URL=postgres://localhost/app\n")

    print("Before:", os.getenv("API_KEY"))

    load_dotenv(env_file)  # existing var wins
    print("After load_dotenv():", os.getenv("API_KEY"))

    load_dotenv(env_file, override=True)  # file wins
    print("After override=True:", os.getenv("API_KEY"))
    print("DATABASE_URL:", os.getenv("DATABASE_URL"))
