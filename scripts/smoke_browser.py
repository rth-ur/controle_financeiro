"""Real browser/API smoke on an isolated SQLite database; no remote services or user data."""

import os
from pathlib import Path
import socket
import tempfile
import threading
import time

from alembic import command
from alembic.config import Config
from fastapi.staticfiles import StaticFiles
from playwright.sync_api import expect, sync_playwright
import uvicorn

from backend.app.config import Settings
from backend.app.main import create_app

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(ROOT / ".cache/browsers"))


def run():
    with tempfile.TemporaryDirectory(prefix="fintrack-browser-") as directory:
        url = "sqlite:///" + str(Path(directory) / "smoke.db")
        secret = "browser-test-only-secret-abcdefghijklmnopqrstuvwxyz"
        os.environ.update(DATABASE_URL=url, JWT_SECRET=secret)
        command.upgrade(Config(str(ROOT / "backend/alembic.ini")), "head")
        app = create_app(Settings(database_url=url, jwt_secret=secret, _env_file=None))
        app.mount("/", StaticFiles(directory=ROOT / "src", html=True), name="test-frontend")
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        base = f"http://127.0.0.1:{sock.getsockname()[1]}"
        server = uvicorn.Server(uvicorn.Config(app, log_level="warning", access_log=False))
        thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        thread.start()
        for _ in range(100):
            if server.started:
                break
            time.sleep(0.05)
        assert server.started
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(headless=True)
                context = browser.new_context(viewport={"width": 1440, "height": 1000})
                external, errors = [], []

                def route(request):
                    if request.request.url.startswith(base):
                        request.continue_()
                    else:
                        external.append(request.request.url)
                        request.abort()

                context.route("**/*", route)
                page = context.new_page()
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(base)
                page.locator("#auth-switch").click()
                page.locator("#auth-name").fill("Pessoa de teste")
                page.locator("#auth-email").fill("browser@example.com")
                password = "Synthetic browser password!"
                page.locator("#auth-password").fill(password)
                page.locator("#auth-submit").click()
                expect(page.locator("#shell")).to_be_visible()
                page.locator("button[onclick=\"openTxModal(null,'receita')\"]").first.click()
                injection = '<img src=x onerror="window.injected=true">'
                page.locator("#f-desc").fill(injection)
                page.locator("#f-val").fill("100.25")
                failure_url = base + "/api/v1/transactions"

                def fail_save(route):
                    route.fulfill(
                        status=503,
                        content_type="application/json",
                        body='{"error":{"message":"Banco indisponível no teste"}}',
                    )

                page.route(failure_url, fail_save)
                page.locator("#tx-submit").click()
                expect(page.locator("#t-msg")).to_have_text("Banco indisponível no teste")
                expect(page.locator("#f-desc")).to_have_value(injection)
                expect(page.locator("#ov-tx")).to_have_class("overlay open")
                page.unroute(failure_url, fail_save)
                with page.expect_response(
                    lambda r: r.url.endswith("/transactions") and r.request.method == "POST"
                ) as response:
                    page.locator("#tx-submit").click()
                assert response.value.status == 201
                transaction_id = response.value.json()["id"]
                expect(page.locator("#ov-tx")).not_to_have_class("overlay open")
                page.locator("a[onclick=\"goto('transacoes',this)\"]").click()
                expect(page.locator("#tx-list")).to_contain_text(injection)
                assert page.evaluate("window.injected") is None
                page.locator(f"button[onclick=\"openTxModal('{transaction_id}')\"]").click()
                page.locator("#f-val").fill("150.50")
                page.locator("#tx-submit").click()
                expect(page.locator("#tx-list")).to_contain_text("150,50")
                page.locator("a[onclick=\"goto('projetos',this)\"]").click()
                page.locator('button[onclick="openGoalModal()"]').first.click()
                page.locator("#g-nome").fill("Reserva teste")
                page.locator("#g-alvo").fill("200.00")
                page.locator("#g-atual").fill("50.00")
                page.locator("#goal-submit").click()
                expect(page.locator("#goals-grid")).to_contain_text("Reserva teste")
                page.locator("a[onclick=\"goto('calendario',this)\"]").click()
                page.locator('button[onclick="openCalModal()"]').first.click()
                page.locator('[data-ev="vencimento"]').click()
                page.locator("#ev-tit").fill("Conta teste")
                page.locator("#ev-dat").fill(page.evaluate("localDate()"))
                page.locator("#ev-val").fill("10.00")
                page.locator("#cal-submit").click()
                expect(page.locator("#ov-cal")).not_to_have_class("overlay open")
                assert page.evaluate("CEVS.some(e=>e.titulo==='Conta teste')")
                page.reload()
                expect(page.locator("#auth-screen")).to_be_visible()
                page.locator("#auth-email").fill("browser@example.com")
                page.locator("#auth-password").fill(password)
                page.locator("#auth-submit").click()
                expect(page.locator("#shell")).to_be_visible()
                assert page.evaluate("TX.length===1 && GOALS.length===1 && CEVS.length===1")
                assert page.evaluate("summaryData.balance") == "150.50"
                page.locator("a[onclick=\"goto('transacoes',this)\"]").click()
                page.locator(f"button[onclick=\"deleteTx('{transaction_id}')\"]").click()
                page.locator("#conf-ok").click()
                expect(page.locator("#tx-list")).to_contain_text("Nenhuma transação")
                assert page.evaluate("summaryData.balance") == "0.00"
                assert page.evaluate(
                    "Object.keys(localStorage).every(k=>['fintrack_dark','fintrack_slim'].includes(k))"
                )
                page.set_viewport_size({"width": 390, "height": 844})
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                # Invoke the same logout action exposed by the account menu.
                page.evaluate("logout()")
                expect(page.locator("#auth-screen")).to_be_visible()
                assert page.evaluate(
                    "!FinTrackApi.authenticated() && TX.length===0 && GOALS.length===0 && CEVS.length===0"
                )
                page.goto(base + "/docs")
                expect(page.locator(".info .title")).to_contain_text("FinTrack API")
                expect(page.get_by_role("button", name="Authorize").first).to_be_visible()
                assert not external, external
                assert not errors, errors
                browser.close()
                print(
                    "PASS: registration, login, transaction create/edit/delete, goals/events create, persistence, totals, XSS, failed-save preservation, mobile width, logout, offline Swagger; zero external requests/page errors."
                )
        finally:
            server.should_exit = True
            thread.join(10)
            sock.close()
            app.state.engine.dispose()


if __name__ == "__main__":
    run()
