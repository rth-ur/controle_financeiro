filename="03_Documentacao_Tecnica"
subject="Documentação técnica"
subtitle="Arquitetura, contratos e operação da aplicação"
banner="DOCUMENTAÇÃO TÉCNICA"
sections=["Contexto e tecnologias","Arquitetura da aplicação","Casos de uso","Classes e estrutura do projeto","Banco de dados e ORM","API REST","Sequência de uma gravação","Autenticação, autorização e segurança","Erros e qualidade do código","Docker e instruções de execução","Testes e integração contínua","Limitações e conclusão"]
numbers=list(range(3,15))
intro="A descrição considera a implementação inspecionada em src/, backend/ e deploy/. Os diagramas da auditoria final e o modelo de dados prevalecem sobre os esboços de ARQUITETURA_PROPOSTA.md. As evidências de execução estão identificadas no texto."
pics=5
codes=[]
from pathlib import Path
from docx import Document
from docx.shared import Mm,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
from html import escape
import pymupdf as pdf,re,sys
base=Path("docs/projeto-final")
out=base/filename
tmp=Path(".venv")
instit="CEUB"
grupo="Wendel, Arthur e Wadson"
ink="1A1714"; green="166534"; muted="514F49"; pale="EAF5EC"
doc=Document()
sec=doc.sections[0]
sec.page_height=Mm(297);sec.page_width=Mm(210)
sec.left_margin=sec.right_margin=Mm(21)
sec.top_margin=Mm(25);sec.bottom_margin=Mm(23)
sec.header_distance=sec.footer_distance=Mm(12)
doc.core_properties.title="FinTrack | "+subject
doc.core_properties.author=grupo
def run(p,txt,size=11,b=False,c=ink):
 r=p.add_run(txt);r.font.name="Calibri";r.font.size=Pt(size);r.bold=b;r.font.color.rgb=RGBColor.from_string(c)
 return r
def elem(tag,**kw):
 e=OxmlElement('w:'+tag)
 for k,v in kw.items(): e.set(qn("w:"+k),str(v))
 return e
def fmt(p,top=0,bot=0,line=14):
 f=p.paragraph_format;f.space_before=Pt(top);f.space_after=Pt(bot);f.line_spacing=Pt(line)
def stripe(p,a,b):
 fmt(p,0,0,14)
 p.paragraph_format.tab_stops.add_tab_stop(Mm(167),2)
 run(p,a,9,True,green);run(p,'\t'+b,9,False,muted)
stripe(sec.header.paragraphs[0],"FinTrack    /    BACKEND",banner)
foot=sec.footer.paragraphs[0]
stripe(foot,"ENGENHARIA DE SOFTWARE","VERSÃO 1.0      /      ")
foot._p.append(elem('fldSimple',instr='PAGE'))
pages=[];first=True
def page():
 global first
 pages.append([]);first=True
def add(s):pages[-1].append(s)
def text(t,z=11.5,b=False,c=ink,top=0,bot=9,style=None):
 global first
 p=doc.add_paragraph(style=style);line=round(z*1.31,1);fmt(p,top,bot,line)
 if first and len(pages)>1:p.paragraph_format.page_break_before=True
 first=False
 run(p,t,z,b,c)
 add(f'<div style="padding:{top}pt 0 {bot}pt;font-size:{z}pt;line-height:{line}pt;color:#{c};font-weight:{700 if b else 400}">{escape(t)}</div>')
def title(t):text(t,23,True,ink,0,13,'Heading 1')
def sub(t):text(t,14,True,green,10,5,'Heading 2')
def note(t):text(t,10,False,muted,7,5)
def label(t):text(t,10,True,green,0,6)
def table(head,rows,widths,size=10.5,pad=6):
 a=doc.add_table(rows=0,cols=len(widths));a.autofit=False
 for col,w in zip(a.columns,widths):col.width=Mm(w)
 mar=elem('tblCellMar')
 for k in ('top','bottom','left','right'):mar.append(elem(k,w=20*pad,type='dxa'))
 a._tbl.tblPr.append(mar)
 h='<table style="width:100%;border-collapse:collapse;table-layout:fixed"><colgroup>'+''.join(f'<col style="width:{w/168*100}%">' for w in widths)+'</colgroup>'
 for i,vals in enumerate([head]+rows):
  row=a.add_row();pr=row._tr.get_or_add_trPr();pr.append(elem('cantSplit'))
  if i==0:pr.append(elem('tblHeader'))
  h+='<tr>'
  for j,(cell,v,w) in enumerate(zip(row.cells,vals,widths)):
   cell.width=Mm(w);p=cell.paragraphs[0];z=size if i else 9.5
   bg=(ink if not i else ("EFF5F0" if i%2 else "F8F8F5"))
   col="FFFFFF" if not i else green if not j else ink
   cell._tc.get_or_add_tcPr().append(elem("shd",fill=bg))
   fmt(p,0,0,z*1.22);run(p,v,z,not i or not j,col)
   h+=f'<td style="vertical-align:top;padding:{pad}pt;background:#{bg};color:#{col};font-size:{z}pt;line-height:1.22;font-weight:{700 if not i or not j else 400}">{escape(v)}</td>'
  h+='</tr>'
 add(h+'</table>')
def flow(n,steps):
 im=Image.new("RGB",(1680,435),"#F8F8F5");d=ImageDraw.Draw(im)
 for j,(act,detail) in enumerate(steps):
  x=30+j*412
  d.rounded_rectangle([x,30,x+378,402],20,fill="#E3F0E6" if j==3 else "white",outline="#CFDCD1",width=3)
  for t,y,s,b,c in [(f"0{j+1}",52,34,True,green),(act,120,40,True,ink),(detail,202,35,False,muted)]:
   f=ImageFont.truetype("C:/Windows/Fonts/calibri"+("b" if b else "")+".ttf",s)
   assert all(d.textlength(v,font=f)<368 for v in t.split('|')),t
   d.multiline_text((x+189,y),t.replace('|','\n'),font=f,fill='#'+c,anchor='ma',align="center",spacing=9)
  if j<3:d.polygon([(x+382,195),(x+408,215),(x+382,235)],fill='#'+green)
 f=tmp/f"fp{n}.png";im.save(f)
 p=doc.add_paragraph();fmt(p,0,6,130);p.paragraph_format.line_spacing=1.0;p.add_run().add_picture(str(f),width=Mm(167))
 add(f'<img src="{f.resolve().as_uri()}" style="width:100%;display:block;margin-bottom:6pt">')
def source(name):return (base/(name+'.md')).read_text(encoding='utf8')
def rows(name,code):
 return [[v.strip() for v in l.split('|')[1:-1]] for l in source(name).splitlines() if re.match(r'^\| '+code+r'\d\d ',l)]

def new(k):
 page();assert len(pages)==numbers[k-1]
 title(str(k)+". "+sections[k-1])
def more(t):
 page();title(t)
def para(s):text(s,11)
def tab(h,data,w,z=10.5,p=6):table(h.split('|'),[line.split('|') for line in data.splitlines()],w,z,p)
page()
text(instit,19,True,green,28,4)
text("Engenharia de Software   /   Disciplina de Backend",12,False,muted,0,76)
text("FinTrack",52,True,ink,0,0)
text("Controle financeiro pessoal",20,False,green,0,33)
text(subject,21,True,ink,0,2)
text(subtitle,12,False,muted,0,45)
table(["IDENTIFICAÇÃO","PROJETO ACADÊMICO"],[["Professor","Daniel Lim-Apo"],["Integrantes",grupo],["Edição","1.0   •   13 de dezembro de 2026"]],[43,125],11.5,9)
page();title("Sumário")
table(["Seção","Conteúdo","Página"],[[f"{i:02}",t,str(p)] for i,(t,p) in enumerate(zip(sections,numbers),1)],[22,122,24],11,5)
sub("Escopo da edição")
para(intro)
note("Fontes primárias   •   Requisito1.txt e Requisito2.txt em docs/requisitos_professor/. Documentação, auditoria e evidências em docs/projeto-final/. Os códigos E01 a E44 remetem a evidencias/INDICE_EVIDENCIAS.md.")
note("Base de código   •   https://github.com/rth-ur/controle_financeiro   |   00dab67 e revisões locais de 13/12/2026. As alterações locais não estão necessariamente disponíveis nesse commit.")

def canvas(height):
 global im,d
 im=Image.new("RGB",(1680,height),"#F6F7F3");d=ImageDraw.Draw(im)
def tx(x,y,s,z=34,b=False,c=ink):
 f=ImageFont.truetype("C:/Windows/Fonts/calibri"+("b" if b else "")+".ttf",z)
 bb=d.textbbox((0,0),s,font=f)
 assert x-(bb[2]-bb[0])/2>=0 and x+(bb[2]-bb[0])/2<1680,s
 d.text((x,y),s,font=f,fill="#"+c,anchor="mm")
def box(x,y,w,h,a,s="",t=False):
 d.rounded_rectangle((x,y,x+w,y+h),18,fill="#"+(pale if t else 'FFFFFF'),outline="#B0C8B5",width=3)
 tx(x+w//2,y+(40 if s else h//2),a,35,True,green)
 if s:
  d.line((x+18,y+74,x+w-18,y+74),fill="#C5D3C6",width=2)
  for j,u in enumerate(s.split('|')):tx(x+w//2,y+107+j*43,u,31)
def arrow(x,y,X,Y,hollow=False):
 from math import atan2,cos,sin
 a=atan2(Y-y,X-x)
 d.line((x,y,X,Y),fill="#41684C",width=4)
 d.polygon([(X,Y)]+[(X-22*cos(a+j),Y-22*sin(a+j)) for j in [.47,-.47]],fill="white" if hollow else "#41684C",outline="#41684C",width=3)
def draw(key,desc):
 f=tmp/(key+".png");im.save(f)
 p=doc.add_paragraph();fmt(p,0,4,12);p.paragraph_format.line_spacing=1.0
 shape=p.add_run().add_picture(str(f),width=Mm(166));shape._inline.docPr.set("descr",desc)
 add(f'<img src="{f.resolve().as_uri()}" style="width:100%;display:block">')
 note(desc)

new(1)
para("A primeira versão do FinTrack usava armazenamento local. O histórico registra a adoção do Supabase para transações em 2397918. Na revisão examinada, o navegador usa uma API própria para reunir transações, metas e eventos sob uma identidade verificada. O banco local conserva os dados entre reinícios com o mesmo volume.")
sub("Escolhas técnicas e finalidade")
tab("Tecnologia|Papel na solução e justificativa","""HTML, CSS e JavaScript|Mantêm a navegação existente. O cliente HTTP concentra a comunicação com o servidor. Chart.js apresenta os indicadores.
Python 3.13 e FastAPI|Organizam os contratos de entrada e saída e permitem gerar OpenAPI a partir das rotas. O professor permite a escolha da linguagem.
Pydantic|Valida tamanhos, tipos e campos permitidos antes das operações de negócio.
SQLAlchemy 2 e Alembic|Mapeiam objetos para tabelas e mantêm uma revisão identificável do esquema.
PostgreSQL 17|Representa valores decimais e datas civis. Restrições de integridade complementam a validação da aplicação.
Argon2id e PyJWT|Protegem as senhas armazenadas e permitem identificar o usuário em operações privadas.
Nginx e Compose|Servem a aplicação na mesma origem e coordenam a inicialização do banco, da migração e da API.
pytest, Node e Playwright|Exercitam contratos HTTP, cálculos e interação real no navegador.""",[49,119],10.5,6)
note("Fontes   •   README.md, Dockerfile, backend/Dockerfile, backend/requirements.txt, compose.yaml e package.json. As justificativas descrevem a finalidade técnica observada.")
new(2)
para("O navegador acessa o Nginx por uma única porta local. O proxy entrega os arquivos estáticos e encaminha a API e sua documentação. O único serviço financeiro externo mostrado é a consulta opcional de câmbio.")
canvas(945)
box(65,50,820,150,"Navegador","src/index.html  •  api.js  •  auth.js  •  script.js",True)
box(1115,50,490,150,"AwesomeAPI","Cotações de referência")
arrow(885,125,1115,125)
box(65,280,820,150,"Nginx   /   web","Arquivos locais e proxy reverso")
arrow(475,200,475,280)
box(65,505,820,150,"FastAPI   /   api","Rotas, serviços e repositórios")
arrow(475,430,475,505)
box(65,740,820,150,"PostgreSQL   /   db","Volume postgres_data",True)
arrow(475,655,475,740)
box(1115,740,490,150,"Alembic   /   migrate","Revisão 0001")
arrow(1115,813,885,813)
tx(1350,350,"Ordem de inicialização",34,True,green)
for j,t in enumerate(["1   Banco disponível","2   Migração concluída","3   API pronta","4   Web disponível"]):tx(1350,420+j*55,t,33)
draw("arch","Figura 1   •   Arquitetura local. As setas representam chamadas ou acesso ao banco. A ordem de inicialização aparece à direita. Fontes: compose.yaml e deploy/nginx.conf.")
sub("Fronteiras e dependências")
para("O domínio mantém regras e erros sem importar o framework HTTP. As rotas obtêm sessão e usuário, validam entradas e chamam os serviços. FinanceService instancia diretamente OwnedRepository. O resumo consulta SQLAlchemy. O projeto separa responsabilidades em módulos, mas mantém dependências concretas da infraestrutura.")
para("O navegador não recebe credenciais do PostgreSQL. A migração usa o papel administrativo, enquanto a API utiliza o papel de aplicação. A criação inicial desses papéis depende de um volume vazio.")
new(3)
para("O visitante cria a conta ou entra. O usuário autenticado administra apenas os próprios dados. As três operações de gestão abrangem criação, listagem, consulta individual, edição e exclusão.")
canvas(1030)
d.rounded_rectangle((440,35,1240,995),18,outline="#94AA99",width=4)
tx(840,82,"FinTrack",40,True,green)
def actor(x,y,s):
 d.ellipse((x-31,y-100,x+31,y-38),outline="#166534",width=5)
 for line in [(x,y-38,x,y+44),(x-54,y,x+54,y),(x,y+44,x-50,y+104),(x,y+44,x+50,y+104)]:d.line(line,fill="#166534",width=5)
 tx(x,y+150,s,32,True)
actor(176,170,"Visitante");actor(176,575,"Titular");actor(1460,761,"AwesomeAPI")
for j,a in enumerate(["Cadastrar e entrar","Gerenciar transações","Gerenciar metas","Gerenciar eventos","Consultar painel e distribuição","Converter moedas","Encerrar sessão"]):
 y=175+j*121
 d.ellipse((510,y-48,1170,y+48),fill="white",outline="#81AA8A",width=3)
 tx(840,y,a,34)
 d.line((230,170 if j==0 else 575,510,y),fill="#41684C",width=4)
d.line((1170,780,1406,761),fill="#41684C",width=4)
draw("cases","Figura 2   •   Casos de uso da interface. Associações mostram a participação dos atores. Fonte: AUDITORIA_FINAL.md e src/index.html.")
sub("Correspondência com a implementação")
para("src/auth.js controla cadastro e entrada. src/script.js associa formulários aos registros financeiros e atualiza o painel. src/finance.js consulta cotações. A importação controlada ocorre fora da interface principal, por meio de backend/import_data.py. Não existe uma tela administrativa para consultar contas alheias.")
new(4)
canvas(1040)
box(600,28,480,155,"Identity","id e datas de controle",True)
for x,a,s in [(30,"User","email • token_version"),(600,"Owned","user_id"),(1170,"ImportBatch","user_id • digest")]:
 box(x,267,480,152,a,s);arrow(x+240,267,840,183,True)
for x,a,s in [(30,"Transaction","value • category"),(600,"Goal","target • current"),(1170,"CalendarEvent","title • date")]:
 box(x,516,480,152,a,s);arrow(x+240,516,840,419,True)
box(35,769,450,210,"FinanceService","create • update|delete",True)
box(602,769,478,210,"OwnedRepository","get • page|query • add")
arrow(485,874,602,874)
box(1180,769,460,76,"AuthService",t=True);box(1180,928,460,76,"LoginBucket");arrow(1410,845,1410,928)
draw("classes","Figura 3   •   Classes principais. Triângulos vazados apontam para a classe de origem. Setas cheias indicam uso. O desenho omite Base e atributos secundários. Fonte: backend/app/.")
tab("Caminho|Responsabilidade","""backend/app/api/|Rotas, contratos, dependências e respostas de erro.
backend/app/application/|Autenticação, operações financeiras e importação.
backend/app/domain/|Regras de valores, períodos, catálogos e erros.
backend/app/infrastructure/|Modelos, sessões, repositórios e segurança.
backend/migrations/|Histórico de alterações do esquema.
src/ e deploy/|Interface, proxy e inicialização dos papéis do banco.""",[60,108],10,5)
note("O desenho usa as classes efetivas. CreateTransaction e UnitOfWork pertenciam ao esboço inicial. A sessão do SQLAlchemy controla a unidade de trabalho na implementação.")
new(5)
para("Os modelos declarativos de backend/app/infrastructure/models.py representam seis tabelas de aplicação. A revisão Alembic 0001 cria o esquema. A tabela técnica alembic_version registra a revisão instalada.")
canvas(935)
box(540,32,600,240,"users","PK id   •   email único|password_hash   •   active|token_version",True)
for j,(a,s) in enumerate([("transactions","value • type|method • category|date"),("goals","target • current|name • emoji"),("events","title • type|date • value|notes"),("import_batches","source • digest")]):
 x=20+415*j
 box(x,464,395,327,a,"PK id|FK user_id|"+s)
 d.line((840,272,840,350,x+198,350,x+198,464),fill="#41684C",width=4)
 tx(x+260,415,"0..N",32,True,green)
tx(900,305,"1",32,True,green)
box(160,819,1360,85,"login_buckets    /    PK key     •     window_start     •     count",t=True)
draw("der","Figura 4   •   Entidades e relacionamentos. PK indica chave primária e FK, chave estrangeira. A tabela de limitação de login não tem relação direta com users. Fontes: E08–10.")
sub("Integridade e consultas")
para("Cada transação, meta, evento ou lote pertence a um único usuário. Um usuário pode ter zero ou vários registros de cada tipo. As quatro referências usam ON DELETE RESTRICT, que impede remover o titular enquanto houver registros dependentes.")
para("Valores usam NUMERIC(14,2) e as datas financeiras usam DATE. O catálogo fixo não forma uma tabela de categorias editáveis. As metas e os eventos não têm vínculo que gere lançamentos automáticos.")
note("A suíte compara o modelo com a migração e verifica rejeição de registros órfãos em test_integrity.py. A persistência após recriação foi verificada separadamente com uma meta.")

new(6)
para("A API publica 23 operações em 14 caminhos. O prefixo abaixo é /api/v1. O Nginx encaminha /docs, /docs-assets/ e /openapi.json para a API. Os três recursos financeiros compartilham a fábrica resource_routes de backend/app/api/routes.py.")
tab("Método e caminho|Operação e resposta esperada","""POST /auth/register|Cadastrar uma conta. Retorna 201 sem o hash da senha.
POST /auth/login|Validar credenciais e entregar token e perfil com 200.
GET /auth/me|Consultar a identidade autenticada com 200.
POST /auth/logout|Invalidar sessões anteriores do titular com 204.
GET /catalogs|Listar categorias e métodos disponíveis.
GET /dashboard/summary|Calcular o resumo mensal privado. O parâmetro month usa AAAA-MM.
GET /health/live e /health/ready|Verificar processo e prontidão do banco e do esquema, respectivamente.""",[69,99],10,5)
sub("Contrato comum de cada recurso")
para("Substitua {recurso} por transactions, goals ou events e {id} pelo UUID gerado na criação.")
tab("Operação|Efeito","""POST /{recurso}|Cria o registro vinculado à sessão. Retorna 201.
GET /{recurso}|Lista paginada com items, total, limit e offset. Retorna 200.
GET /{recurso}/{id}|Consulta um registro do titular. Retorna 200.
PATCH /{recurso}/{id}|Altera os campos enviados e devolve o registro com 200.
DELETE /{recurso}/{id}|Exclui o registro. Retorna 204 sem conteúdo.""",[65,103],10,5)
note("O limite padrão é 20, com máximo de 100. Transações aceitam data, tipo e método. Eventos não aceitam método e metas usam somente paginação. Em datas iguais, o identificador define a ordem. E01–03, E06 e E07 documentam as consultas e a autorização.")
new(7)
para("A sequência representa o envio de uma transação válida por um titular já identificado. O diagrama destaca a fronteira entre a validação HTTP e a confirmação da gravação.")
canvas(1120)
xs=[143,455,795,1140,1505]
for x,a in zip(xs,["Navegador","Nginx","FastAPI","FinanceService","PostgreSQL"]):
 box(x-135,25,270,81,a,t=True)
 for y in range(112,1080,26):d.line((x,y,x,y+13),fill="#95A79B",width=3)
for i,(a,b,t) in enumerate([(0,1,"POST /transactions"),(1,2,"Proxy da API"),(2,3,"create(values)"),(3,4,"Gravar via ORM"),(4,3,"Confirmar"),(3,4,"Reler registro"),(4,3,"Dados salvos"),(3,2,"Entidade"),(2,1,"201 • JSON"),(1,0,"201 • JSON")]):
 y=188+i*94;arrow(xs[a],y,xs[b],y);tx((xs[a]+xs[b])//2,y-34,t,30,True,green)
draw("sequence","Figura 5   •   Criação de uma transação. O primeiro pedido omite o prefixo /api/v1 no desenho. Fontes: api/routes.py, application/finance.py e infrastructure/repositories.py.")
sub("Ponto de confirmação")
para("FastAPI resolve o usuário atual e valida o corpo. FinanceService.create chama o repositório, confirma a sessão e atualiza o objeto a partir do banco. Só então a rota devolve 201. Uma entrada inválida retorna 422 antes da gravação.")
para("A interface atualiza as listas e o resumo após o salvamento. A resposta 201 confirma a criação. Uma falha na atualização posterior da tela exige conferir o registro antes de reenviar a operação.")
def snippet(path,start,count):
 lines=Path(path).read_text(encoding='utf8').splitlines()
 j=next(i for i,s in enumerate(lines) if s.strip().startswith(start))
 import textwrap
 code=textwrap.dedent(chr(10).join(lines[j:j+count]))
 note(path)
 p=doc.add_paragraph();fmt(p,2,6,13)
 p._p.get_or_add_pPr().append(elem('shd',fill=pale))
 r=run(p,code,9.2,False,green);r.font.name='Consolas'
 add('<pre style="background:#eaf5ec;color:#104d2a;padding:9pt;font:9.2pt Consolas">'+escape(code)+'</pre>')
new(8)
sub("Identidade e sessão")
para("O cadastro exige nome e e-mail válido, além de senha com 15 a 128 caracteres. O serviço armazena uma representação Argon2id com salt individual. No login, a aplicação devolve um JWT com duração padrão de 15 minutos. O cliente mantém o token em memória. Recarregar exige nova entrada.")
para("A dependência current_user verifica a identidade antes das operações privadas. O serviço considera assinatura, validade, emissor, audiência, versão e estado da conta. O logout incrementa token_version e invalida as sessões anteriores do titular.")
sub("Autorização por proprietário")
snippet("backend/app/infrastructure/repositories.py","def query(",2)
para("O repositório começa pelo conjunto de registros do usuário atual. A consulta individual acrescenta o identificador a esse conjunto. Os testes com duas contas verificam ausência de dados na lista da segunda conta e resposta 404 ao consultar, editar ou excluir um registro da primeira.")
sub("Controles e limites")
tab("Controle|Evidência e escopo","""Tentativas de login|LoginBucket registra contadores. test_login_rate_limit verifica o bloqueio após cinco falhas no cenário testado.
Credenciais|test_registration_credentials_and_duplicate compara hashes de duas contas com a mesma senha fictícia.
Exposição local|Compose publica web em loopback. A validação de transporte em publicação externa permanece fora da prova local.
Sessão|test_logout_revokes_all_tokens verifica que as sessões anteriores deixam de ser aceitas.""",[45,123],10,5)
new(9)
para("Os tratadores em backend/app/api/errors.py padronizam a resposta em um objeto error com code, message, details e request_id. O identificador permite localizar a ocorrência sem expor a consulta SQL ou o conteúdo das credenciais.")
tab("HTTP|Condição|Interpretação para o cliente","""401|Identificação inválida|Solicitar nova entrada quando a sessão não for válida.
404|Registro indisponível|O objeto não existe ou pertence a outro titular.
409|Conflito|Conferir duplicidade de cadastro ou integridade.
422|Entrada inválida|Corrigir campos ou filtros antes de reenviar.
429|Limite de tentativas|Observar o intervalo indicado por Retry-After.
500|Falha inesperada|Usar o identificador para correlacionar o erro.
503|Persistência indisponível|Informar indisponibilidade e conferir a situação antes de repetir uma gravação.""",[19,53,96],10,5)
sub("Clean Code e manutenção")
snippet("backend/app/application/finance.py","def create(",5)
para("O método concentra a sequência de gravação. Os esquemas validam entradas e o repositório vincula o proprietário. A fábrica de rotas reaproveita o ciclo de vida dos três recursos. A separação reduz repetição, mas a camada de aplicação ainda depende de classes concretas.")
para("Ruff aprovou backend e scripts. A auditoria identificou estado global, acesso ao DOM e funções assíncronas em src/script.js, além de eventos embutidos no HTML. A revisão dessas responsabilidades permanece uma melhoria de manutenção.")
new(10)
para("Na raiz do repositório, use Docker Desktop ou Engine com Compose e Python 3. Prepare as imagens com acesso à internet. O exemplo em PowerShell pressupõe uma cópia de demonstração sem dados pessoais.")
sub("Inicialização local")
tab("Etapa|Comando ou ação","""Configuração|python scripts/configure_env.py
Validação|docker compose config --quiet
Inicialização|docker compose up -d --build --wait web
Inspeção|docker compose ps -a
Prontidão|Invoke-RestMethod http://127.0.0.1:8080/api/v1/health/ready""",[41,127],10,5)
para("Execute o gerador apenas se o arquivo .env ainda não existir. Ele preserva arquivos anteriores. Alterar a senha na configuração não atualiza os papéis de um volume já inicializado. Não publique esse arquivo.")
sub("O que deve aparecer")
para("O banco deve ficar saudável, o serviço migrate deve terminar com código zero e os serviços api e web devem ficar saudáveis. Abra http://127.0.0.1:8080/ para criar uma conta fictícia. A documentação fica em /docs e a especificação em /openapi.json.")
para("Se a porta 8080 estiver ocupada, altere o mapeamento do serviço web somente na cópia de ensaio para 127.0.0.1:18139:8080 e adapte as URLs. A coleta de imagens usou 18080. A auditoria de persistência usou 18139.")
sub("Interrupção e retomada")
para("Use docker compose stop para interromper os serviços e docker compose up -d --wait web para retomá-los. Mantenha o mesmo projeto e volume. A auditoria recuperou uma meta com o mesmo identificador e R$ 75,00 após recriar os containers. Uma restauração de backup exige verificação separada.")
new(11)
para("A auditoria de 13/12 registrou 63 execuções aprovadas, incluindo casos parametrizados. A quantidade não mede cobertura de todas as funcionalidades. O banco PostgreSQL de teste é separado da aplicação e usa armazenamento temporário.")
tab("Suíte|Resultado local|Verificação","""Backend|35 aprovados|Autenticação, autorização, CRUD, agregados, importação e integridade. Um aviso de depreciação do TestClient.
Python legado|16 aprovados|Cálculos, preferências e conversor com respostas simuladas.
Node|12 aprovados|Regras financeiras em JavaScript. E41–42 registram 97,83% de cobertura de linhas de finance.js.""",[37,39,92],10,6)
sub("Comandos de verificação")
tab("Escopo|Comando na raiz","""API e PostgreSQL|docker compose run --build --rm backend-tests
Suítes legadas|docker compose run --build --rm tests
Análise estática|python -m ruff check backend scripts
Sintaxe JavaScript|npm.cmd run check""",[47,121],10,5)
note("Os dois últimos comandos exigem Ruff e Node instalados localmente. E38–44 e AUDITORIA_FINAL.md registram os resultados e os limites de cada execução.")
sub("CI/CD no GitHub Actions")
para("O workflow .github/workflows/ci.yml separa as suítes legadas do backend. Na execução 49029069195, a etapa PostgreSQL passou e a integração no navegador falhou. Compose e publicação foram pulados. O extrato E12 não identifica a causa. A aprovação local não altera o resultado remoto.")
note("E11–13   •   github.com/rth-ur/controle_financeiro/actions/runs/49029069195")
new(12)
sub("O que foi demonstrado")
para("A API foi executada com PostgreSQL em Docker, autenticação real e três recursos privados. A evidência HTTP inclui uma consulta autorizada com três operações financeiras e uma consulta anônima recusada. Os testes verificam alteração persistida em nova leitura e isolamento entre dois titulares.")
tab("Evidência|Interpretação e limites","""E01–07|Respostas, tráfego e Swagger. O estado de autorização não comprova todos os fluxos pela interface do Swagger.
E08–10|Esquema, versão e chaves. A inspeção de esquema não substitui a prova de recuperação dos dados.
E14–16|Estado inicial e execução em porta alternativa. A ocupação de 8080 explica a diferença em relação ao README.
E17–29|Telas de conta, transações, metas e calendário. Falta a demonstração visual completa de edição e exclusão de metas e eventos.
E35|Seed de demonstração. Usa a porta 18080 e grava novas imagens. Executar em cópia separada para preservar o pacote original.""",[37,131],10,6)
sub("Limitações e conclusão")
para("O conversor depende de serviço externo. Configurações ampliadas, alertas e segundo fator não estão disponíveis. A entrega local não comprova hospedagem pública, acessibilidade integral, recuperação de backup ou os tempos de resposta de RNF09. O GitHub Pages, isoladamente, não executa a API.")
para("O conjunto de provas sustenta a demonstração local dos fluxos centrais. Para o aceite acadêmico, ainda é preciso concluir os entregáveis indicados no checklist. Investigar a falha remota e registrar os cenários pendentes ajuda a reduzir o risco da demonstração.")
note("Referências   •   AUDITORIA_FINAL.md, CHECKLIST_ENTREGA.md, PENDENCIAS_FINAIS.md e evidencias/MATERIAL_DOCUMENTO_EVIDENCIAS.md.")

for para in doc.paragraphs:
 if para.style.name=='Heading 1' and 'continuação' in para.text:
  para.style=doc.styles['Normal']
doc.save(out.with_suffix(".docx"))
css="""<meta charset=utf-8><style>@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Calibri;-webkit-print-color-adjust:exact}section{width:210mm;height:297mm;position:relative;padding:25mm 21mm 23mm;break-after:page}header,footer{position:absolute;left:21mm;right:21mm;display:flex;justify-content:space-between;font-size:9pt;color:#514F49}header{top:11mm;padding-bottom:3mm;border-bottom:1px solid #ccd9cb}footer{bottom:11mm;padding-top:3mm;border-top:1px solid #ccd9cb}b{color:#166534}td{overflow-wrap:break-word}</style>"""
html=css+''.join(f'<section><header><b>FinTrack　 /　 BACKEND</b>{banner}</header><main>{"".join(parts)}</main><footer><b>ENGENHARIA DE SOFTWARE</b>VERSÃO 1.0　 /　 {i:02}</footer></section>' for i,parts in enumerate(pages,1))
h=tmp/"brd.html";h.write_text(html,encoding="utf8")
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="chrome")
 p=b.new_page();p.goto(h.resolve().as_uri());p.emulate_media(media="print")
 print("content mm",p.evaluate("Array.from(document.querySelectorAll('main'),x=>Math.round(x.offsetHeight*25.4/96))"))
 print("bad cells",p.evaluate("Array.from(document.querySelectorAll('td')).filter(x=>x.scrollWidth>x.offsetWidth+1).map(x=>x.innerText)"))
 p.pdf(path=str(out.with_suffix('.pdf')),prefer_css_page_size=True,print_background=True)
f=pdf.open(out.with_suffix(".pdf"));print(len(f))
f.set_toc([[1,str(i)+". "+t,n] for i,(t,n) in enumerate(zip(sections,numbers),1)])
f.set_metadata(dict(f.metadata,title="FinTrack | "+subject,author=grupo,subject="CEUB • Engenharia de Software • Backend"))
f.saveIncr()
sheet=Image.new('RGB',(4*243,((len(f)+3)//4)*345),'#bbbbbb')
for i,pg in enumerate(f):
 px=pg.get_pixmap(matrix=pdf.Matrix(.4,.4));sheet.paste(Image.frombytes("RGB",(px.width,px.height),px.samples),(i%4*243,i//4*345))
sheet.save(tmp/(filename+".png"))

from zipfile import ZipFile
from lxml import etree as et
with ZipFile(out.with_suffix('.docx')) as zipf:
 assert zipf.testzip() is None
 root=et.fromstring(zipf.read('word/document.xml'))
 txt=' '.join(root.itertext())
 print('tables',len(doc.tables),'pictures',len(doc.inline_shapes))
 assert len(doc.inline_shapes)==pics
assert len(f)==len(pages)
for _,head,num in f.get_toc():
 assert head in ' '.join(f[num-1].get_text().split()),head
for content in (txt,' '.join(p.get_text() for p in f)):
 for code,n in codes:
  assert all(f"{code}{k:02}" in content for k in range(1,n+1)),code
 for name in ['CEUB',grupo,'Daniel Lim-Apo']:assert name in content,name
print('OK')

