from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from uuid import UUID

from alembic import command
from alembic.config import Config
import jwt
import pytest
from sqlalchemy import select

from backend.app.infrastructure.models import User
from backend.app.infrastructure.security import hasher

PREFIX = "/api/v1"
TX = {
    "description": "Compra",
    "value": "30.00",
    "type": "despesa",
    "method": "pix",
    "category": "geral",
    "date": "2026-12-12",
}
GOAL = {"name": "Reserva", "target": "100.00", "current": "25.00"}
EVENT = {"title": "Aluguel", "type": "fixo", "date": "2026-12-10", "value": "30.00"}


def test_registration_credentials_and_duplicate(client, application):
    password = "A synthetic password 123!"
    body = {"name": " Pessoa ", "email": " PERSON@EXAMPLE.COM ", "password": password}
    response = client.post(PREFIX + "/auth/register", json=body)
    assert response.status_code == 201
    assert response.json()["email"] == "person@example.com"
    assert "password" not in response.text
    assert client.post(PREFIX + "/auth/register", json=body).status_code == 409
    body["email"] = "second@example.com"
    assert client.post(PREFIX + "/auth/register", json=body).status_code == 201
    with application.state.sessions() as db:
        users = db.scalars(select(User)).all()
        assert users[0].password_hash != users[1].password_hash
        assert all(u.password_hash.startswith("$argon2id$") and hasher.verify(u.password_hash, password) for u in users)


def test_login_messages_and_validation_redaction(client, account):
    headers, _ = account()
    assert client.get(PREFIX + "/auth/me", headers=headers).status_code == 200
    responses = [
        client.post(PREFIX + "/auth/login", json={"email": email, "password": "wrong"})
        for email in ["person@example.com", "absent@example.com"]
    ]
    assert all(r.status_code == 401 for r in responses)
    assert responses[0].json()["error"]["message"] == responses[1].json()["error"]["message"]
    short = client.post(
        PREFIX + "/auth/register", json={"name": "Name", "email": "a@example.com", "password": "SECRETshort"}
    )
    assert short.status_code == 422 and "SECRETshort" not in short.text


def test_logout_revokes_all_tokens(client, account):
    headers, _ = account()
    second = client.post(
        PREFIX + "/auth/login", json={"email": "person@example.com", "password": "A synthetic password 123!"}
    ).json()
    assert client.post(PREFIX + "/auth/logout", headers=headers).status_code == 204
    assert client.get(PREFIX + "/auth/me", headers=headers).status_code == 401
    assert (
        client.get(PREFIX + "/auth/me", headers={"Authorization": "Bearer " + second["access_token"]}).status_code
        == 401
    )


@pytest.mark.parametrize("change", ["expired", "audience", "issuer", "signature", "version", "inactive"])
def test_invalid_tokens(client, account, application, change):
    headers, user = account()
    token = headers["Authorization"].split()[1]
    secret = application.state.settings.jwt_secret.get_secret_value()
    payload = jwt.decode(token, secret, algorithms=["HS256"], audience="fintrack-web", issuer="fintrack")
    if change == "expired":
        payload["exp"] = datetime.now(timezone.utc) - timedelta(seconds=1)
    if change == "audience":
        payload["aud"] = "wrong"
    if change == "issuer":
        payload["iss"] = "wrong"
    if change == "version":
        payload["ver"] += 1
    if change == "inactive":
        with application.state.sessions() as db:
            db.get(User, UUID(user["id"])).active = False
            db.commit()
    encoded = jwt.encode(
        payload, secret if change != "signature" else "different-key-with-at-least-32-characters", algorithm="HS256"
    )
    assert client.get(PREFIX + "/auth/me", headers={"Authorization": "Bearer " + encoded}).status_code == 401
    assert client.get(PREFIX + "/auth/me").status_code == 401


@pytest.mark.parametrize(
    "resource,body,patch",
    [
        ("transactions", TX, {"value": "40.00"}),
        ("goals", GOAL, {"current": "125.00"}),
        ("events", EVENT, {"value": None}),
    ],
)
def test_owned_crud(client, account, resource, body, patch):
    a, _ = account()
    b, _ = account("second@example.com")
    base = PREFIX + "/" + resource
    created = client.post(base, headers=a, json=body)
    assert created.status_code == 201, created.text
    item = created.json()
    url = base + "/" + item["id"]
    assert client.get(url, headers=a).json()["id"] == item["id"]
    assert client.get(base, headers=b).json()["items"] == []
    assert client.get(url, headers=b).status_code == 404
    assert client.patch(url, headers=b, json=patch).status_code == 404
    assert client.delete(url, headers=b).status_code == 404
    edited = client.patch(url, headers=a, json=patch)
    assert edited.status_code == 200, edited.text
    saved = client.get(url, headers=a)
    assert saved.status_code == 200
    for field, expected in patch.items():
        assert edited.json()[field] == expected
        assert saved.json()[field] == expected
    if resource == "goals":
        assert edited.json()["progress"] == "125.0"
        assert edited.json()["remaining"] == "0.00"
        assert edited.json()["completed"] is True
    assert client.delete(url, headers=a).status_code == 204
    assert client.get(url, headers=a).status_code == 404
    assert client.delete(url, headers=a).status_code == 404


@pytest.mark.parametrize("invalid", ["0", "-1", "NaN", "Infinity", "1.231", "1000000000000.00", "1e2", 1.23, None])
def test_money_rejects_invalid_without_writing(client, account, invalid):
    headers, _ = account()
    response = client.post(PREFIX + "/transactions", headers=headers, json={**TX, "value": invalid})
    assert response.status_code == 422, response.text
    assert client.get(PREFIX + "/transactions", headers=headers).json()["total"] == 0


def test_patch_validation_and_boundaries(client, account):
    headers, user = account()
    created = client.post(PREFIX + "/transactions", headers=headers, json={**TX, "value": "999999999999.99"})
    assert created.status_code == 201
    url = PREFIX + "/transactions/" + created.json()["id"]
    for patch in [
        {},
        {"value": None},
        {"user_id": user["id"]},
        {"date": "2026-02-30"},
        {"date": "2026-W01-1"},
        {"category": "unknown"},
        {"description": " "},
        {"id": user["id"]},
    ]:
        assert client.patch(url, headers=headers, json=patch).status_code == 422
    assert client.patch(url, headers=headers, json={"value": "1.230"}).json()["value"] == "1.23"
    assert client.get(PREFIX + "/transactions/not-a-uuid", headers=headers).status_code == 422
    for resource, body in [("transactions", TX), ("events", EVENT)]:
        assert (
            client.post(PREFIX + "/" + resource, headers=headers, json={**body, "date": "2026-W01-1"}).status_code
            == 422
        )


def test_summary_precision_periods_and_mutations(client, account):
    headers, _ = account()
    for value, kind in [("0.10", "receita"), ("0.20", "receita"), ("0.30", "despesa")]:
        assert (
            client.post(
                PREFIX + "/transactions", headers=headers, json={**TX, "value": value, "type": kind}
            ).status_code
            == 201
        )
    url = PREFIX + "/dashboard/summary?month=2026-12"
    data = client.get(url, headers=headers).json()
    assert data["balance"] == "0.00" and data["income"] == "0.30"
    assert len(data["history"]) == 6 and data["history"][0]["month"] == "2026-07"
    assert data["categories"] == {"geral": "0.30"}
    assert data["methods"] == {"pix": "0.60"}
    created = client.post(PREFIX + "/transactions", headers=headers, json={**TX, "value": "50.00"}).json()
    assert client.get(url, headers=headers).json()["balance"] == "-50.00"
    client.delete(PREFIX + "/transactions/" + created["id"], headers=headers)
    assert client.get(url, headers=headers).json()["balance"] == "0.00"
    other, _ = account("other@example.com")
    assert client.get(url, headers=other).json()["income"] == "0.00"
    assert client.get(url, headers=other).json()["savings_rate"] is None
    assert client.get(PREFIX + "/dashboard/summary?month=2026-13", headers=headers).status_code == 422


def test_pagination_filters_and_catalog(client, account, application):
    from backend.app.infrastructure.models import Transaction

    headers, user = account()
    with application.state.sessions() as db:
        from datetime import date

        db.add_all(
            [
                Transaction(user_id=UUID(user["id"]), **{**TX, "value": Decimal("1.00"), "date": date(2026, 12, 12)})
                for _ in range(105)
            ]
        )
        db.commit()
    first = client.get(PREFIX + "/transactions?limit=100", headers=headers).json()
    second = client.get(PREFIX + "/transactions?limit=100&offset=100", headers=headers).json()
    assert first["total"] == 105 and len(second["items"]) == 5
    assert len({x["id"] for x in first["items"] + second["items"]}) == 105
    assert client.get(PREFIX + "/transactions?type=receita", headers=headers).json()["total"] == 0
    assert (
        client.get(PREFIX + "/transactions?date_from=2027-01-01&date_to=2026-01-01", headers=headers).status_code == 422
    )
    assert client.get(PREFIX + "/transactions?limit=101", headers=headers).status_code == 422
    assert client.get(PREFIX + "/dashboard/summary?month=2026-12", headers=headers).json()["expenses"] == "105.00"
    assert len(client.get(PREFIX + "/catalogs", headers=headers).json()["categories"]) == 13
    assert client.post(PREFIX + "/catalogs", headers=headers, json={}).status_code == 405


def test_login_rate_limit(client, account):
    account()
    for _ in range(5):
        assert (
            client.post(PREFIX + "/auth/login", json={"email": "person@example.com", "password": "wrong"}).status_code
            == 401
        )
    blocked = client.post(
        PREFIX + "/auth/login", json={"email": "person@example.com", "password": "A synthetic password 123!"}
    )
    assert blocked.status_code == 429 and int(blocked.headers["Retry-After"]) > 0


def test_openapi_and_health(client):
    spec = client.get("/openapi.json").json()
    assert "HTTPBearer" in spec["components"]["securitySchemes"]
    expected = {
        PREFIX + "/auth/register": {"post"},
        PREFIX + "/auth/login": {"post"},
        PREFIX + "/auth/me": {"get"},
        PREFIX + "/auth/logout": {"post"},
        PREFIX + "/catalogs": {"get"},
        PREFIX + "/dashboard/summary": {"get"},
        PREFIX + "/health/live": {"get"},
        PREFIX + "/health/ready": {"get"},
    }
    for resource in ("transactions", "goals", "events"):
        expected[PREFIX + "/" + resource] = {"get", "post"}
        expected[PREFIX + "/" + resource + "/{identifier}"] = {"get", "patch", "delete"}
    assert {path: set(methods) for path, methods in spec["paths"].items()} == expected
    for path, methods in spec["paths"].items():
        for method, operation in methods.items():
            assert operation["summary"]
            if "/health/" not in path and path not in (PREFIX + "/auth/login", PREFIX + "/auth/register"):
                assert operation["security"]
    assert client.get("/docs").status_code == 200
    assert client.get(PREFIX + "/health/ready").status_code == 200


@pytest.mark.parametrize(
    "resource,body,field,schema",
    [
        ("transactions", TX, "value", "TransactionCreate"),
        ("goals", GOAL, "target", "GoalCreate"),
        ("goals", GOAL, "current", "GoalCreate"),
        ("events", EVENT, "value", "EventCreate"),
    ],
)
def test_openapi_money_matches_http_contract(client, account, resource, body, field, schema):
    spec = client.get("/openapi.json").json()
    for name in (schema, schema.replace("Create", "Patch")):
        prop = spec["components"]["schemas"][name]["properties"][field]
        types = {option["type"] for option in prop.get("anyOf", [prop])}
        assert "string" in types
        assert "number" not in types and "integer" not in types
    headers, _ = account()
    url = PREFIX + "/" + resource
    assert client.post(url, headers=headers, json={**body, field: 12.5}).status_code == 422
    created = client.post(url, headers=headers, json={**body, field: "12.50"})
    assert created.status_code == 201
    assert created.json()[field] == "12.50"
    item_url = url + "/" + created.json()["id"]
    assert client.patch(item_url, headers=headers, json={field: 13.5}).status_code == 422
    assert client.get(item_url, headers=headers).json()[field] == "12.50"


def test_migration_matches_models(application):
    config = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
    command.check(config)


def test_unexpected_error_redacted(client, monkeypatch, caplog):
    from backend.app.application.auth import AuthService

    def fail(*args):
        raise RuntimeError("SECRET SQL SELECT password FROM users")

    monkeypatch.setattr(AuthService, "register", fail)
    response = client.post(
        PREFIX + "/auth/register",
        json={"name": "Test", "email": "a@example.com", "password": "A synthetic password 123!"},
    )
    assert response.status_code == 500
    assert "SECRET" not in response.text and "SELECT" not in response.text
    assert response.json()["error"]["request_id"]
    assert response.headers["Cache-Control"] == "no-store"
    assert "SECRET" not in caplog.text and "SELECT password" not in caplog.text
