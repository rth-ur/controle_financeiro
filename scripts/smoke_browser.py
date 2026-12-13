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
                page.set_default_timeout(5000)
                expect(page.locator("#shell")).to_be_hidden()
                assert context.request.get(base + "/api/v1/transactions").status == 401
                click = page.click
                fill = page.fill

                def navigate(name):
                    click(f"""a[onclick="goto('{name}',this)"]""")

                def sign_out():
                    click("#user-btn")
                    click(".udrop-item.danger")
                    expect(page.locator("#shell")).to_be_hidden()
                    expect(page.locator("#auth-submit")).to_have_text("Entrar")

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
                expect(page.locator("#cal-up-list")).to_contain_text("Conta teste")
                click(".theme-btn")
                assert page.evaluate("dark")
                assert page.evaluate("CEVS.some(e=>e.titulo==='Conta teste')")
                page.reload()
                expect(page.locator("#auth-screen")).to_be_visible()
                page.locator("#auth-email").fill("browser@example.com")
                fill("#auth-password", "incorrect")
                click("#auth-submit")
                expect(page.locator("#auth-error")).to_contain_text("inválidos")
                expect(page.locator("#shell")).to_be_hidden()
                page.locator("#auth-password").fill(password)
                page.locator("#auth-submit").click()
                expect(page.locator("#shell")).to_be_visible()
                assert page.evaluate("TX.length===1 && GOALS.length===1 && CEVS.length===1")
                assert page.evaluate("summaryData.balance") == "150.50"
                page.locator("a[onclick=\"goto('transacoes',this)\"]").click()
                assert page.evaluate("dark")
                click(".theme-btn")
                click("button[onclick*=despesa]")
                fill("#f-desc", "Mercado teste")
                fill("#f-val", "30.25")
                page.select_option("#f-cat", "alimentação")
                click("#tx-submit")
                expect(page.locator("#tx-list")).to_contain_text("Mercado teste")
                navigate("dashboard")
                expect(page.locator("#d-bal")).to_contain_text("120,25")
                expect(page.locator("#d-out")).to_contain_text("30,25")
                navigate("distribuicao")
                assert page.evaluate("summaryData.categories['alimentação']") == "30.25"
                sign_out()
                click("#auth-switch")
                fill("#auth-name", "Segunda Pessoa")
                fill("#auth-email", "second@example.com")
                fill("#auth-password", password)
                click("#auth-submit")
                expect(page.locator("#shell")).to_be_visible()
                expect(page.locator(".uname")).to_have_text("Segunda Pessoa")
                assert page.evaluate("!TX.length && !GOALS.length && !CEVS.length && summaryData.balance==='0.00'")
                with page.expect_response(base + "/api/v1/transactions/" + transaction_id) as denied:
                    page.evaluate("id=>FinTrackApi.request('/transactions/'+id).catch(()=>null)", transaction_id)
                assert denied.value.status == 404
                sign_out()
                fill("#auth-email", "browser@example.com")
                fill("#auth-password", password)
                click("#auth-submit")
                expect(page.locator("#shell")).to_be_visible()
                navigate("projetos")
                click("#goals-grid .edit")
                fill("#g-nome", "Reserva editada")
                click("#goal-submit")
                expect(page.locator("#goals-grid")).to_contain_text("Reserva editada")
                click("#goals-grid .del")
                click("#conf-ok")
                expect(page.locator("#goals-grid")).to_contain_text("Nenhuma meta")
                navigate("calendario")
                click("#cal-up-list .edit")
                fill("#ev-tit", "Conta editada")
                click("#cal-submit")
                expect(page.locator("#cal-up-list")).to_contain_text("Conta editada")
                click("#cal-up-list .del")
                click("#conf-ok")
                expect(page.locator("#cal-up-list")).to_contain_text("Sem eventos")
                navigate("transacoes")
                expense_id = page.evaluate("TX.find(t=>t.tipo==='despesa').id")
                click(f"""button[onclick="deleteTx('{expense_id}')"]""")
                click("#conf-ok")
                expect(page.locator("#tx-list")).not_to_contain_text("Mercado teste")
                page.locator(f"button[onclick=\"deleteTx('{transaction_id}')\"]").click()
                page.locator("#conf-ok").click()
                expect(page.locator("#tx-list")).to_contain_text("Nenhuma transação")
                assert page.evaluate("summaryData.balance") == "0.00"
                assert page.evaluate(
                    "Object.keys(localStorage).every(k=>['fintrack_dark','fintrack_slim'].includes(k))"
                )
                page.set_viewport_size({"width": 390, "height": 844})
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                # Simulate an expired bearer during refresh.
                page.route("**/api/v1/dashboard/**", lambda r: r.fulfill(status=401, json={}))
                page.evaluate("refreshFinancialData().catch(()=>null)")
                expect(page.locator("#auth-error")).to_contain_text("Sessão expirada")
                page.unroute("**/api/v1/dashboard/**")
                page.set_viewport_size({"width": 1440, "height": 1000})
                expect(page.locator("#auth-screen")).to_be_visible()
                assert page.evaluate(
                    "!FinTrackApi.authenticated() && TX.length===0 && GOALS.length===0 && CEVS.length===0"
                )
                fill("#auth-email", "browser@example.com")
                fill("#auth-password", password)
                click("#auth-submit")
                expect(page.locator("#shell")).to_be_visible()
                assert page.evaluate("!TX.length && !GOALS.length && !CEVS.length")
                click("button[onclick*=despesa]")
                fill("#f-desc", "Gravada uma vez")
                fill("#f-val", "1.00")
                page.route("**/api/v1/dashboard/**", lambda r: r.abort())
                click("#tx-submit")
                expect(page.locator("#auth-error")).to_contain_text("Alteração gravada")
                page.unroute("**/api/v1/dashboard/**")
                fill("#auth-email", "browser@example.com")
                fill("#auth-password", password)
                click("#auth-submit")
                expect(page.locator("#shell")).to_be_visible()
                assert page.evaluate("TX.length===1 && summaryData.balance==='-1.00'")
                page.goto(base + "/docs")
                expect(page.locator(".info .title")).to_contain_text("FinTrack API")
                expect(page.get_by_role("button", name="Authorize").first).to_be_visible()
                assert not external, external
                assert not errors, errors
                browser.close()
                print(
                    "PASS: registration, login, transaction create/edit/delete, goals/events CRUD, expense, isolation, invalid login, expired session, themes, persistence, totals, XSS, failed-save preservation, mobile width, logout, offline Swagger; zero external requests/page errors."
                )
        finally:
            server.should_exit = True
            thread.join(10)
            sock.close()
            app.state.engine.dispose()


if __name__ == "__main__":
    run()
