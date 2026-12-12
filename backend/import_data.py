"""Usage: python -m backend.import_data FILE --user-id UUID [--apply --confirm-owner UUID]."""

import argparse
import json
from pathlib import Path
from uuid import UUID

from pydantic import ValidationError
from sqlalchemy.engine import make_url
from sqlalchemy.exc import SQLAlchemyError

from backend.app.application.importing import ImportDocument, import_document
from backend.app.config import Settings
from backend.app.domain.errors import AppError
from backend.app.infrastructure.database import database


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--user-id", type=UUID, required=True)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--confirm-owner", type=UUID)
    args = parser.parse_args()
    if args.apply and args.confirm_owner != args.user_id:
        parser.error("--apply requires --confirm-owner matching --user-id after reviewing the dry-run.")
    settings = Settings()
    url = settings.database_url.get_secret_value()
    if make_url(url).host not in (None, "localhost", "127.0.0.1", "db"):
        parser.error("Remote databases are forbidden by this import tool.")
    if args.file.stat().st_size > 10 * 1024 * 1024:
        parser.error("File exceeds 10 MiB.")
    try:
        document = ImportDocument.model_validate_json(args.file.read_text(encoding="utf-8"))
    except ValidationError as error:
        # Do not print rejected values: exports can contain personal financial information.
        print(json.dumps({"validation_errors": [{"field": list(e["loc"]), "type": e["type"]} for e in error.errors()]}))
        raise SystemExit(1) from None
    engine, sessions = database(url)
    try:
        with sessions() as session:
            print(json.dumps(import_document(session, args.user_id, document, args.apply), indent=2))
    except AppError as error:
        raise SystemExit(error.message) from None
    except SQLAlchemyError:
        raise SystemExit(
            "Import failed; transaction rolled back. Check local database availability and integrity."
        ) from None
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
