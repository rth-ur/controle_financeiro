from uuid import UUID

from pydantic import ValidationError
import pytest
from sqlalchemy import func, select

from backend.app.application.importing import ImportDocument, import_document
from backend.app.infrastructure.models import Goal, ImportBatch


def test_import_dry_run_atomic_and_idempotent(client, account, application):
    _, owner = account()
    document = ImportDocument.model_validate(
        {
            "version": 1,
            "source": "synthetic-test",
            "goals": [
                {"legacy_id": "400", "data": {"name": "Reserva", "target": "100.00"}},
                {"legacy_id": "400", "data": {"name": "Viagem", "target": "200.00"}},
            ],
        }
    )
    with application.state.sessions() as session:
        preview = import_document(session, UUID(owner["id"]), document)
        assert preview["counts"]["goals"] == 2 and preview["applied"] is False
        assert session.scalar(select(func.count()).select_from(Goal)) == 0
        result = import_document(session, UUID(owner["id"]), document, apply=True)
        assert len({entry["id"] for entry in result["mapping"]}) == 2
        assert import_document(session, UUID(owner["id"]), document, apply=True)["already_applied"]
        assert session.scalar(select(func.count()).select_from(Goal)) == 2


def test_import_invalid_document_never_loads(client, application):
    with pytest.raises(ValidationError):
        ImportDocument.model_validate(
            {
                "version": 1,
                "source": "synthetic",
                "goals": [
                    {"legacy_id": "1", "data": {"name": "OK", "target": "10.00"}},
                    {"legacy_id": "2", "data": {"name": "Invalid", "target": "-1"}},
                ],
            }
        )
    with application.state.sessions() as session:
        assert session.scalar(select(func.count()).select_from(ImportBatch)) == 0


def test_import_rolls_back_flushed_records(client, account, application, monkeypatch):
    _, owner = account()
    document = ImportDocument.model_validate(
        {
            "version": 1,
            "source": "synthetic",
            "goals": [{"legacy_id": "1", "data": {"name": "Rollback", "target": "10.00"}}],
        }
    )
    with application.state.sessions() as session:

        def fail_commit():
            raise RuntimeError("synthetic failure before commit")

        monkeypatch.setattr(session, "commit", fail_commit)
        with pytest.raises(RuntimeError):
            import_document(session, UUID(owner["id"]), document, apply=True)
        assert session.scalar(select(func.count()).select_from(Goal)) == 0
        assert session.scalar(select(func.count()).select_from(ImportBatch)) == 0
