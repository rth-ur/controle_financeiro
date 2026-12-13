"""Structural review with redacted potential-secret findings, never secret values."""

from datetime import datetime
import json
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo

import yaml

root = Path(__file__).resolve().parents[1]
files = subprocess.check_output(["git", "ls-files"], cwd=root, text=True).splitlines()
patterns = {
    "private-key": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    "github-token": r"gh[pousr]_[A-Za-z0-9]{30,}",
    "aws-key": r"AKIA[0-9A-Z]{16}",
    "jwt-literal": r"eyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}",
}
findings = []
for name in files:
    path = root / name
    if not path.is_file() or "vendor/" in name or "/static/" in name:
        continue
    try:
        content = path.read_text(encoding="utf8")
    except UnicodeError:
        continue
    for number, line in enumerate(content.splitlines(), 1):
        for rule, pattern in patterns.items():
            if re.search(pattern, line):
                findings.append({"path": name, "line": number, "rule": rule})
compose = yaml.safe_load((root / "compose.yaml").read_text())
workflow = yaml.safe_load((root / ".github/workflows/ci.yml").read_text())
result = {
    "date": datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat(),
    "command": "python scripts/review_repository.py",
    "scope": "Tracked working files, known patterns only, excluding vendor/static. No Git history scan.",
    "potential_secrets": findings,
    "tracked_env": [name for name in files if Path(name).name == ".env"],
    "compose_services": list(compose["services"]),
    "ci_jobs": list(workflow["jobs"]),
    "compose_runtime_tested": False,
}
(root / "docs/projeto-final/evidencias/repository-review.json").write_text(
    json.dumps(result, indent=2), encoding="utf8"
)
print(json.dumps(result, indent=2))
