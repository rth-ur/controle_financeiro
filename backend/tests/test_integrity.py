from decimal import Decimal
from uuid import UUID, uuid4

import pytest
from sqlalchemy import delete, select, text
from sqlalchemy.exc import IntegrityError, OperationalError

from backend.app.application.auth import AuthService
from backend.app.infrastructure.models import Goal, User


def test_database_restricts_orphans_and_owner_deletion(client, account, application):
    _, owner = account()
    owner_id = UUID(owner["id"])
    with application.state.sessions() as session:
        session.add(Goal(user_id=uuid4(), name="Orphan", target=Decimal("1")))
        with pytest.raises(IntegrityError):
            session.commit()
        session.rollback()
        session.add(Goal(user_id=owner_id, name="Protected", target=Decimal("1")))
        session.commit()
        with pytest.raises(IntegrityError):
            session.execute(delete(User).where(User.id == owner_id))
            session.commit()
        session.rollback()
        assert session.scalar(select(Goal.name)) == "Protected"


def test_database_rejects_invalid_goal_and_recovers(client, account, application):
    _, owner = account()
    with application.state.sessions() as session:
        session.add(Goal(user_id=UUID(owner["id"]), name="Invalid", target=Decimal("0")))
        with pytest.raises(IntegrityError):
            session.commit()
        session.rollback()
        assert session.scalar(select(Goal)) is None
    assert client.get("/api/v1/health/ready").status_code == 200


def test_unavailable_database_does_not_expose_driver_details(client, monkeypatch):
    def fail(*args):
        raise OperationalError("SELECT secret", {}, RuntimeError("private connection secret"))

    monkeypatch.setattr(AuthService, "login", fail)
    response = client.post("/api/v1/auth/login", json={"email": "test@example.com", "password": "test"})
    assert response.status_code == 503
    assert "secret" not in response.text and "SELECT" not in response.text


def test_readiness_requires_expected_migration(client, application):
    with application.state.engine.begin() as connection:
        connection.execute(text("UPDATE alembic_version SET version_num='wrong'"))
    try:
        assert client.get("/api/v1/health/ready").status_code == 503
    finally:
        with application.state.engine.begin() as connection:
            connection.execute(text("UPDATE alembic_version SET version_num='0001'"))
