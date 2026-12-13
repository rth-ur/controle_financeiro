"""Capture reproducible local verification output without production services."""

from datetime import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/projeto-final/evidencias"
OUT.mkdir(exist_ok=True)
commands = {
    "pytest": [
        sys.executable,
        "-m",
        "pytest",
        "backend/tests",
        "tests",
        "-q",
        "-p",
        "no:cacheprovider",
        "--cov=backend/app",
        "--cov-branch",
        "--cov-report=term-missing",
        "--cov-report=xml:docs/projeto-final/evidencias/coverage.xml",
        "--cov-report=json:docs/projeto-final/evidencias/coverage.json",
        "--junitxml=docs/projeto-final/evidencias/pytest.xml",
    ],
    "node": ["node", "--test", "tests/api.tests.js"],
    "lint": [sys.executable, "-m", "ruff", "check", "backend", "scripts"],
    "format": [sys.executable, "-m", "ruff", "format", "--check", "backend", "scripts"],
    "browser": [sys.executable, "-m", "scripts.smoke_browser"],
    "docker": ["docker", "version"],
}
results = {}
for name, command in commands.items():
    started = datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat()
    try:
        result = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True, encoding="utf8", errors="replace", timeout=240
        )
        code, output = result.returncode, result.stdout + result.stderr
    except (OSError, subprocess.TimeoutExpired) as exc:
        code, output = -1, type(exc).__name__ + ": command unavailable or timed out"
    (OUT / (name + ".txt")).write_text(
        started + "\n" + subprocess.list2cmdline(command) + "\nexit=" + str(code) + "\n" + output, encoding="utf8"
    )
    results[name] = {"exit_code": code, "started": started}
    print(name, code, flush=True)
files = subprocess.check_output(
    ["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, text=True
).splitlines()
manifest = {
    name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
    for name in files
    if (ROOT / name).is_file() and not name.startswith("docs/")
}
metadata = {
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    "status": subprocess.check_output(["git", "status", "--short"], cwd=ROOT, text=True),
    "python": sys.version,
    "docker": shutil.which("docker"),
    "psql": shutil.which("psql"),
    "results": results,
    "sha256": manifest,
}
(OUT / "manifest.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf8")
