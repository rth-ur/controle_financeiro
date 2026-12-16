"""Local-only FinTrack presentation commands. No third-party Python dependencies."""

import argparse
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import getpass
import json
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import webbrowser

ROOT = Path(__file__).resolve().parents[1]


def preflight():
    print(f"Python {sys.version.split()[0]}: {sys.executable}")
    if not (3, 12) <= sys.version_info[:2] < (3, 14):
        raise SystemExit("Use Python 3.12 ou 3.13.")
    if shutil.which("docker") is None:
        raise SystemExit("Docker não encontrado no PATH. Instale Docker Desktop, abra-o e use containers Linux.")
    subprocess.run(["docker", "compose", "version"], check=True, timeout=20)
    result = subprocess.run(
        ["docker", "info", "--format", "{{.OSType}}"], check=True, capture_output=True, text=True, timeout=30
    )
    if result.stdout.strip() != "linux":
        raise SystemExit("Docker precisa estar em modo de containers Linux.")
    print("Docker acessível, Compose disponível e containers Linux.")


def compose(*args, capture=False):
    return subprocess.run(
        ["docker", "compose", *args],
        cwd=ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
    ).stdout


def request(base, path, body=None, token=None, expected=200):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None if body is None else json.dumps(body).encode()
    req = Request(base + path, data=data, headers=headers)
    with urlopen(req, timeout=15) as response:
        if response.status != expected:
            raise SystemExit(f"HTTP inesperado em {path}: {response.status}")
        return json.load(response)


def health():
    address = compose("port", "web", "8080", capture=True).strip()
    if not address.startswith("127.0.0.1:") or not address.split(":")[-1].isdigit():
        raise SystemExit("A web precisa estar publicada em loopback. Execute iniciar.")
    base = "http://" + address
    request(base, "/api/v1/health/ready")
    spec = request(base, "/openapi.json")
    if "/api/v1/transactions" not in spec["paths"]:
        raise SystemExit("Contrato FinTrack ausente.")
    with urlopen(base + "/docs", timeout=10) as docs:
        if b"SwaggerUIBundle" not in docs.read():
            raise SystemExit("Swagger indisponível.")
    print(f"Pronto: {base}/ | Swagger: {base}/docs | {len(spec['paths'])} caminhos")
    return base


def demo(base):
    email = f"demo-{secrets.token_hex(5)}@example.com"
    password = (
        getpass.getpass("Senha fictícia exclusiva (15 a 128 caracteres): ")
        if sys.stdin.isatty()
        else (sys.stdin.readline().rstrip("\r\n"))
    )
    if not 15 <= len(password) <= 128:
        raise SystemExit("Senha inválida. Nenhum cadastro enviado.")
    api = base + "/api/v1"
    account = {"email": email, "password": password}
    request(api, "/auth/register", {**account, "name": "Conta Demo"}, expected=201)
    print("Conta fictícia criada:", email)
    token = request(api, "/auth/login", account)["access_token"]
    day = datetime.now(timezone(timedelta(hours=-3))).date().isoformat()
    for desc, value, kind, category in [
        ("Serviços de design", "4200.00", "receita", "freelance"),
        ("Mercado", "410.00", "despesa", "alimentação"),
        ("Transporte", "120.00", "despesa", "transporte"),
    ]:
        request(
            api,
            "/transactions",
            {
                "description": desc,
                "value": value,
                "type": kind,
                "method": "pix",
                "category": category,
                "date": day,
            },
            token,
            201,
        )
    request(api, "/goals", {"name": "Reserva", "target": "10000.00", "current": "3500.00"}, token, 201)
    request(api, "/events", {"title": "Internet", "type": "vencimento", "value": "99.00", "date": day}, token, 201)
    for path, total in [("/transactions", 3), ("/goals", 1), ("/events", 1)]:
        if request(api, path, token=token)["total"] != total:
            raise SystemExit("Contagem inesperada em " + path)
    balance = request(api, "/dashboard/summary?month=" + day[:7], token=token)["balance"]
    if Decimal(balance) != Decimal("3670.00"):
        raise SystemExit("Saldo divergente.")
    print("Verificado: 3 transações, 1 meta, 1 evento. Saldo R$ 3.670,00.")


def main():
    parser = argparse.ArgumentParser(description="FinTrack | demonstração local")
    parser.add_argument(
        "acao", choices=["diagnostico", "iniciar", "saude", "dados", "app", "swagger", "testes", "parar"]
    )
    action = parser.parse_args().acao
    preflight()
    if action == "diagnostico":
        return
    if not (ROOT / ".env").exists():
        if action not in ("iniciar", "testes"):
            raise SystemExit("Execute iniciar na cópia de demonstração.")
        subprocess.run([sys.executable, "scripts/configure_env.py"], check=True, cwd=ROOT)
    compose("config", "--quiet")
    if action == "parar":
        compose("--profile", "backend-tests", "--profile", "tests", "stop")
    elif action == "testes":
        for name in ("backend-tests", "tests"):
            compose("run", "--build", "--rm", name)
    else:
        if action == "iniciar":
            compose("up", "-d", "--build", "--wait", "web")
        if action in ("saude", "iniciar"):
            compose("ps", "-a")
        base = health()
        if action == "dados":
            demo(base)
        elif action in ("app", "swagger"):
            url = base + ("/docs" if action == "swagger" else "/")
            if not webbrowser.open_new_tab(url):
                raise SystemExit("Abra manualmente " + url)


if __name__ == "__main__":
    try:
        main()
    except HTTPError as error:
        raise SystemExit(f"HTTP {error.code}. Confira a saúde e os dados da demonstração.") from None
    except subprocess.CalledProcessError as error:
        print("Comando interrompido. Confira Docker Desktop e a saída anterior.", file=sys.stderr)
        raise SystemExit(error.returncode) from None
    except subprocess.TimeoutExpired:
        raise SystemExit("Docker não respondeu a tempo. Confira Docker Desktop antes de repetir.") from None
    except (OSError, URLError, ValueError):
        raise SystemExit("Confira Docker Desktop, a porta local e o estado da aplicação.") from None
