from pathlib import Path
from playwright.sync_api import sync_playwright,expect
import secrets,datetime
out=Path("docs/projeto-final/evidencias/complemento")
out.mkdir(exist_ok=True)
base="http://127.0.0.1:18080"
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page(viewport=dict(width=1440,height=1000),locale="pt-BR")
 p.set_default_timeout(6000)
 L=p.locator
 def click(q):L(q).first.click()
 def fill(q,v):L("#"+q).fill(v)
 log=[datetime.datetime.now().astimezone().isoformat(),base]
 def record(r):
  if '/api/v1/' in r.url:log.append(f"{r.request.method} {r.url.split('?')[0].replace(base,'')} {r.status}")
 p.on("response",record)
 p.goto(base)
 click('#auth-switch')
 fill('auth-name','Conta Demo')
 fill('auth-email',secrets.token_hex(6)+'@example.com')
 fill('auth-password',secrets.token_urlsafe(20))
 click('#auth-submit')
 expect(L('#shell')).to_be_visible()
 def shot(n):
  p.wait_for_timeout(650)
  p.screenshot(path=out/(n+'.png'),animations='disabled')
  print(n)
 for goal in [True,False]:
  prefix='meta' if goal else 'evento'
  tab='projetos' if goal else 'calendario'
  grid='#goals-grid' if goal else '#cal-up-list'
  click(f"""a[onclick="goto('{tab}',this)"]""")
  if goal:
   click('button[onclick="openGoalModal()"]')
   fill("g-nome","Reserva didática")
   fill("g-alvo","1000")
   fill("g-atual","250")
   btn="#goal-submit"
  else:
   click('button[onclick="openCalModal()"]')
   click('[data-ev="vencimento"]')
   fill("ev-tit","Internet didática")
   fill("ev-dat",p.evaluate('localDate()'))
   fill("ev-val","99")
   btn="#cal-submit"
  click(btn)
  expect(L(grid)).to_contain_text('didática')
  click(grid+" .act-btn.edit")
  fill("g-atual" if goal else 'ev-val',"350" if goal else "109")
  shot(prefix+'-editar')
  click(btn)
  expect(L(grid)).to_contain_text("350" if goal else "109")
  shot(prefix+'-salvo')
  click(grid+" .act-btn.del")
  shot(prefix+'-confirmar')
  click("#conf-ok")
  expect(L(grid)).not_to_contain_text('didática')
  shot(prefix+'-excluido')
  assert p.evaluate('GOALS.length===0 && CEVS.length===0')
 (out/'http.txt').write_text('\n'.join(log),encoding='utf8')
 b.close()
