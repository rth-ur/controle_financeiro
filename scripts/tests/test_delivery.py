"""Regression checks for non-destructive presentation and clean source delivery."""

from pathlib import Path
import subprocess
import sys

import pytest

from scripts import apresentacao, package_delivery


def test_packaging_keeps_installation_and_runtime_files():
    for path in [
        ".env.example",
        "package-lock.json",
        "uv.lock",
        "backend/requirements.txt",
        "backend/requirements.in",
        "backend/migrations/versions/0001_initial.py",
        "src/vendor/chart.js",
        "backend/app/static/swagger-ui.css",
    ]:
        assert package_delivery.selected(path)
    for path in [
        ".env",
        "backend/.env.production",
        "node_modules/x.js",
        ".venv/pyvenv.cfg",
        "src/__pycache__/a.pyc",
        "docs/projeto-final/personal.db",
        "backups/file.dump",
        ".cache/x",
        "entrega/a.zip",
        ".envrc",
    ]:
        assert not package_delivery.selected(path)


def test_packaging_rejects_secrets_and_conflicts_without_disclosing_values(tmp_path):
    secret = "ghp_" + "x" * 36
    file = tmp_path / "README.md"
    file.write_text(secret)
    with pytest.raises(ValueError) as error:
        package_delivery.inspect_file(tmp_path, "README.md")
    assert secret not in str(error.value)
    file.write_text("<<<<<<< HEAD\nconflicting text\n>>>>>>> branch\n")
    with pytest.raises(ValueError, match="merge"):
        package_delivery.inspect_file(tmp_path, "README.md")


def test_packaging_never_overwrites_existing_directory(tmp_path, monkeypatch):
    monkeypatch.setattr(package_delivery, "ROOT", tmp_path)
    target = tmp_path / "entrega" / "existing"
    target.mkdir(parents=True)
    (target / "keep.txt").write_text("preserve")
    with pytest.raises(ValueError):
        package_delivery.build(target)
    assert (target / "keep.txt").read_text() == "preserve"


def test_stop_preserves_volume_and_existing_configuration(tmp_path, monkeypatch):
    monkeypatch.setattr(apresentacao, "ROOT", tmp_path)
    monkeypatch.setattr(apresentacao, "preflight", lambda: None)
    monkeypatch.setattr(sys, "argv", ["apresentacao.py", "parar"])
    env = tmp_path / ".env"
    env.write_text("existing-local-config")
    calls = []
    monkeypatch.setattr(apresentacao, "compose", lambda *args, **kwargs: calls.append(args))
    apresentacao.main()
    assert calls == [("config", "--quiet"), ("--profile", "backend-tests", "--profile", "tests", "stop")]
    assert env.read_text() == "existing-local-config"


def test_missing_docker_does_not_create_env(tmp_path, monkeypatch):
    monkeypatch.setattr(apresentacao, "ROOT", tmp_path)
    monkeypatch.setattr(apresentacao.shutil, "which", lambda name: None)
    monkeypatch.setattr(sys, "argv", ["apresentacao.py", "iniciar"])
    with pytest.raises(SystemExit, match="Docker"):
        apresentacao.main()
    assert not (tmp_path / ".env").exists()


def test_env_generator_preserves_existing_file(tmp_path):
    script = Path(__file__).resolve().parents[1] / "configure_env.py"
    local = tmp_path / "scripts" / script.name
    local.parent.mkdir()
    local.write_bytes(script.read_bytes())
    first = subprocess.run([sys.executable, str(local)], capture_output=True, text=True)
    assert first.returncode == 0
    original = (tmp_path / ".env").read_bytes()
    assert b"JWT_SECRET=" in original
    second = subprocess.run([sys.executable, str(local)], capture_output=True, text=True)
    assert second.returncode != 0
    assert (tmp_path / ".env").read_bytes() == original
    assert original.decode() not in first.stdout + first.stderr + second.stdout + second.stderr
