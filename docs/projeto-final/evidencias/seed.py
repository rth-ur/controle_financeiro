from pathlib import Path
import secrets
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).parent
base = "http://127.0.0.1:18080"
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    p = browser.new_page(viewport=dict(width=1440,height=1000),locale="pt-BR")
    p.set_default_timeout(6000)
    L = p.locator
    def click(s): L(s).first.click()
    def fill(s,v): L("#"+s).fill(v)
    def go(v): click(f"""a[onclick="goto('{v}',this)"]""")
    def shot(name):
        p.wait_for_timeout(650)
        p.screenshot(path=root/(name+".png"),animations="disabled")
        print(name)
    def front(s): shot("frontend/"+s)
    def record(r):
        if "/api/v1/" in r.url:
            with (root/"backend/http.txt").open("a") as f:
                print(r.request.method,r.url.split("?")[0].replace(base,""),r.status,file=f)
    (root/"backend/http.txt").write_text("")
    p.on("response",record)
    p.goto(base)
    front("01-login")
    click("#auth-switch")
    front("02-cadastro")
    fill("auth-name","Conta Demo")
    fill("auth-email","demo"+secrets.token_hex(5)+"@example.com")
    fill("auth-password",secrets.token_urlsafe(22))
    with p.expect_response("**/auth/login") as login:
        click("#auth-submit")
    token=login.value.json()["access_token"]
    expect(L("#shell")).to_be_visible()
    for i,(kind,desc,val) in enumerate([("receita","Serviços de design","4200"),("despesa","Mercado","385"),("despesa","Transporte","120"),("despesa","Lançamento temporário","35")]):
        p.evaluate("tipo=>openTxModal(null,tipo)",kind)
        if not i:
            click("#tx-submit")
            front("03-validacao")
        fill("f-desc",desc)
        fill("f-val",val)
        L("#f-cat").select_option(value=["freelance","alimentação","transporte","geral"][i])
        if i<2: front("04-receita" if not i else "05-despesa")
        click("#tx-submit")
        expect(L("#ov-tx")).not_to_have_class("overlay open")
    go("transacoes")
    def action(fn,desc):
        key=p.evaluate("d=>TX.find(t=>t.desc===d).id",desc)
        click(f"""button[onclick="{fn}('{key}')"]""")
    action("openTxModal","Mercado")
    fill("f-val","410")
    front("06-edicao")
    click("#tx-submit")
    expect(L("#tx-list")).to_contain_text("410,00")
    action("deleteTx","Lançamento temporário")
    front("07-exclusao")
    click("#conf-ok")
    expect(L("#tx-list")).not_to_contain_text("temporário")
    front("08-transacoes")
    go("projetos")
    click('button[onclick="openGoalModal()"]')
    fill("g-nome","Reserva de emergência")
    fill("g-alvo","10000")
    fill("g-atual","3500")
    click("#goal-submit")
    expect(L("#goals-grid")).to_contain_text("Reserva")
    front("09-metas")
    go("calendario")
    click('button[onclick="openCalModal()"]')
    click('[data-ev="vencimento"]')
    fill("ev-tit","Internet")
    fill("ev-dat",p.evaluate("localDate()"))
    fill("ev-val","99")
    click("#cal-submit")
    expect(L("#ov-cal")).not_to_have_class("overlay open")
    front("10-calendario")
    go("dashboard")
    front("11-dashboard")
    go("distribuicao")
    front("12-categorias")
    url=base+"/api/v1/transactions"
    for auth in [False,True]:
        p.route(url, lambda route: route.continue_(headers={**route.request.headers,"Authorization":"Bearer "+token})) if auth else None
        r=p.goto(url)
        name=("backend/" if auth else "seguranca/")+str(r.status)
        (root/(name+".txt")).write_text("GET /api/v1/transactions\nHTTP "+str(r.status)+"\n"+r.text(),encoding="utf8")
        shot(name)
    p.unroute(url)
    p.goto(base+"/docs")
    expect(L(".info .title")).to_be_visible()
    shot("backend/swagger")
    click("button.authorize")
    L(".modal-ux input").first.fill(token)
    click(".modal-ux button.authorize")
    expect(L(".modal-ux")).to_contain_text("Authorized")
    L(".modal-ux").screenshot(path=root/"backend/autorizacao.png",mask=[L(".modal-ux input"),L(".modal-ux code")])
    p.goto(base)
    fill("auth-email","inexistente@example.com")
    fill("auth-password",secrets.token_urlsafe(20))
    click("#auth-submit")
    expect(L("#auth-error")).not_to_be_empty()
    fill("auth-password","")
    front("13-erro")
    browser.close()

