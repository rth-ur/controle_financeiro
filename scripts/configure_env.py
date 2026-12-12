"""Generate local-only Compose configuration, without printing or overwriting secrets."""

from pathlib import Path
import secrets

root = Path(__file__).resolve().parents[1]
destination = root / ".env"
content = "\n".join(
    [
        "# Generated local development configuration; never commit this file.",
        "POSTGRES_PASSWORD=" + secrets.token_hex(24),
        "APP_DB_PASSWORD=" + secrets.token_hex(24),
        "JWT_SECRET=" + secrets.token_hex(48),
        "CORS_ORIGINS=[]",
        "",
    ]
)
try:
    with destination.open("x", encoding="utf-8") as target:
        target.write(content)
except FileExistsError:
    raise SystemExit(".env already exists; preserved without changes.")
print("Local .env created. Secret values were not printed.")
