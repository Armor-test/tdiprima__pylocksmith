"""Smoke test: every example runs to completion with exit code 0."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
SKIP = {"secure_headers_wsgi.py"}  # server; not a one-shot script
NEEDS_GPG = {"gnupg_encrypt.py"}

SCRIPTS = sorted(p for p in SRC.rglob("*.py") if p.name not in SKIP)


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: str(p.relative_to(SRC)))
def test_example_runs(script: Path):
    if script.name in NEEDS_GPG and not shutil.which("gpg"):
        pytest.skip("gpg binary not installed")
    env = {**os.environ, "SECRET_KEY": "test-secret"}
    result = subprocess.run(  # nosec B603
        [sys.executable, str(script)], capture_output=True, text=True, timeout=120, env=env
    )
    assert result.returncode == 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
