from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from backend.app.config import Settings
from backend.app.domain.rules import money, month_bounds, percent
from backend.app.main import create_app


def test_decimal_rules_without_database():
    assert str(money("1.230")) == "1.23"
    assert percent(money("1"), money("0")) is None
    with pytest.raises(ValueError):
        money("1.231")
    assert month_bounds("2024-02")[1].day == 29


def test_settings_reject_unsafe_config():
    with pytest.raises(ValidationError) as error:
        Settings(database_url="sqlite://", jwt_secret="PRIVATE-short", _env_file=None)
    assert "PRIVATE-short" not in str(error.value)
    with pytest.raises(ValidationError):
        Settings(
            database_url="sqlite://",
            jwt_secret="synthetic-long-key-for-testing-only-123",
            cors_origins=["*"],
            _env_file=None,
        )


def test_cors_allowlist(application):
    settings = application.state.settings.model_copy(update={"cors_origins": ["https://allowed.example"]})
    app = create_app(settings)
    with TestClient(app) as client:
        for origin, status in [("https://allowed.example", 200), ("https://untrusted.example", 400)]:
            result = client.options(
                "/api/v1/auth/login", headers={"Origin": origin, "Access-Control-Request-Method": "POST"}
            )
            assert result.status_code == status
            assert ("access-control-allow-origin" in result.headers) == (status == 200)


def test_sql_payload_is_literal_and_missing_resource(client, account):
    headers, _ = account()
    payload = "Robert'); DROP TABLE goals; --"
    result = client.post("/api/v1/goals", headers=headers, json={"name": payload, "target": "10.00"})
    assert result.status_code == 201
    assert client.get("/api/v1/goals", headers=headers).json()["items"][0]["name"] == payload
    assert client.get("/api/v1/goals/" + str(uuid4()), headers=headers).status_code == 404
    assert client.get("/api/v1/goals", headers=headers, params={"limit": "1; DROP TABLE goals"}).status_code == 422


def test_rate_limit_expires(client, account, monkeypatch):
    from backend.app.application import auth

    account()
    now = auth.time.time()
    body = {"email": "person@example.com", "password": "wrong"}
    for _ in range(5):
        assert client.post("/api/v1/auth/login", json=body).status_code == 401
    assert client.post("/api/v1/auth/login", json=body).status_code == 429
    monkeypatch.setattr(auth.time, "time", lambda: now + 901)
    assert client.post("/api/v1/auth/login", json=body).status_code == 401
