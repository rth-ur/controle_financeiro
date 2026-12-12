"""Atomic, local-only import from an explicitly prepared versioned export."""

import hashlib
import json
from decimal import Decimal

from pydantic import Field
from sqlalchemy import select

from ..api.schemas import EventCreate, GoalCreate, Input, TransactionCreate
from ..domain.errors import AppError
from ..infrastructure.models import CalendarEvent, Goal, ImportBatch, Transaction, User


class ImportTransaction(Input):
    legacy_id: str = Field(max_length=100)
    data: TransactionCreate


class ImportGoal(Input):
    legacy_id: str = Field(max_length=100)
    data: GoalCreate


class ImportEvent(Input):
    legacy_id: str = Field(max_length=100)
    data: EventCreate


class ImportDocument(Input):
    version: int = Field(ge=1, le=1)
    source: str = Field(min_length=1, max_length=200)
    transactions: list[ImportTransaction] = Field(default_factory=list, max_length=10000)
    goals: list[ImportGoal] = Field(default_factory=list, max_length=10000)
    events: list[ImportEvent] = Field(default_factory=list, max_length=10000)


def import_document(session, user_id, document: ImportDocument, apply=False):
    user = session.get(User, user_id)
    if not user or not user.active:
        raise AppError(404, "not_found", "Proprietário ativo não encontrado.")
    digest = hashlib.sha256(
        json.dumps(document.model_dump(mode="json"), sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()
    existing = session.scalar(select(ImportBatch).where(ImportBatch.user_id == user_id, ImportBatch.digest == digest))
    totals = {
        kind: f"{sum((item.data.value for item in document.transactions if item.data.type == kind), Decimal('0')):.2f}"
        for kind in ["receita", "despesa"]
    }
    result = {
        "already_applied": existing is not None,
        "applied": False,
        "counts": {name: len(getattr(document, name)) for name in ["transactions", "goals", "events"]},
        "totals": totals,
        "mapping": [],
    }
    if not apply or existing:
        return result
    try:
        session.add(ImportBatch(user_id=user_id, source=document.source, digest=digest))
        session.flush()  # The unique owner/digest index also protects concurrent imports.
        for name, model in [("transactions", Transaction), ("goals", Goal), ("events", CalendarEvent)]:
            for index, entry in enumerate(getattr(document, name)):
                record = model(user_id=user_id, **entry.data.model_dump())
                session.add(record)
                session.flush()
                result["mapping"].append(
                    {"entity": name, "index": index, "legacy_id": entry.legacy_id, "id": str(record.id)}
                )
        session.commit()
    except Exception:
        session.rollback()
        raise
    result["applied"] = True
    return result
