import os
from pathlib import Path
from uuid import uuid4

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url

from backend.app.config import Settings
from backend.app.infrastructure.models import Base
from backend.app.main import create_app

SECRET = "test-only-signing-key-never-use-in-production-123456"


@pytest.fixture(scope="session")
def database_url(tmp_path_factory):
    url = os.environ.get("TEST_DATABASE_URL")
    if not url:
        yield "sqlite:///" + str(tmp_path_factory.mktemp("db") / "fintrack.db")
        return
    parsed = make_url(url)
    if parsed.host not in ("localhost", "127.0.0.1", "db-test") or not parsed.database.endswith("_test"):
        pytest.fail("Tests require a local dedicated database named *_test; remote databases are forbidden.")
    schema = "ft_test_" + uuid4().hex
    engine = create_engine(url)
    with engine.begin() as connection:
        connection.execute(text(f"CREATE SCHEMA {schema}"))
    scoped = parsed.update_query_dict({"options": f"-csearch_path={schema}"})
    yield scoped.render_as_string(hide_password=False)
    with engine.begin() as connection:
        connection.execute(text(f"DROP SCHEMA {schema} CASCADE"))
    engine.dispose()


@pytest.fixture(scope="session")
def application(database_url):
    old_url, old_secret = os.environ.get("DATABASE_URL"), os.environ.get("JWT_SECRET")
    os.environ["DATABASE_URL"], os.environ["JWT_SECRET"] = database_url, SECRET
    config = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
    command.upgrade(config, "head")
    app = create_app(Settings(database_url=database_url, jwt_secret=SECRET, _env_file=None))
    yield app
    app.state.engine.dispose()
    for key, value in [("DATABASE_URL", old_url), ("JWT_SECRET", old_secret)]:
        if value is None:
            os.environ.pop(key, None)
        else:
            os.environ[key] = value


@pytest.fixture
def client(application):
    with application.state.engine.begin() as connection:
        for table in reversed(Base.metadata.sorted_tables):
            connection.execute(table.delete())
    with TestClient(application, raise_server_exceptions=False) as test_client:
        yield test_client


@pytest.fixture
def account(client):
    def create(email="person@example.com"):
        credentials = {"email": email, "password": "A synthetic password 123!"}
        result = client.post("/api/v1/auth/register", json={"name": "Pessoa Teste", **credentials})
        assert result.status_code == 201, result.text
        token = client.post("/api/v1/auth/login", json=credentials)
        assert token.status_code == 200, token.text
        return {"Authorization": "Bearer " + token.json()["access_token"]}, result.json()

    return create
