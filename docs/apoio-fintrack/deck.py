from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR,MSO_AUTO_SIZE
from pptx.dml.color import RGBColor
import pymupdf as fitz
from pathlib import Path
from PIL import Image
import re,json
from playwright.sync_api import sync_playwright
d=Path("docs/projeto-final")
ev=d/'evidencias'
out=d/'06_Apresentacao_FinTrack'
assets={int(n):ev/f for n,f in re.findall(r'^E(\d+) \| \[([^\]]+)\]',(ev/'INDICE_EVIDENCIAS.md').read_text(encoding='utf8'),re.M)}
shield=re.search(r'<div class="logo-mark">\s*(<svg.*?</svg>)',Path('src/index.html').read_text(encoding='utf8'),re.S)[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome');p=b.new_page()
 p.set_content('<style>body{margin:0}svg{width:168px;height:168px}div{display:flex;align-items:center;justify-content:center;background:#12733e;border-radius:60px;width:240px;height:240px}</style><div>'+shield+'</div>')
 p.locator("div").screenshot(path=".venv/mark.png",omit_background=True)
 b.close()
ppt=Presentation();ppt.slide_width=Pt(960);ppt.slide_height=Pt(540)
ppt.core_properties.title="FinTrack | Backend";ppt.core_properties.author="Wendel, Arthur e Wadson"
doc=fitz.open()
ink='1A1917';paper='FAF9F6';green='12673B';gray='585C56';mint='A5E7B7';white='FFFFFF';light='E3EFE6';line='D6DAD4';red='AE3A33'
def rgb(s):return tuple(v/255 for v in bytes.fromhex(s))
def color(s):return RGBColor.from_string(s)
fonts=[fitz.Font(fontfile='C:/Windows/Fonts/'+a+'.ttf') for a in ['calibri','calibrib','consola']]
titles=[]
def rect(x,y,w,h,c):
 sh=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,*map(Pt,[x,y,w,h]))
 sh.line.fill.background();sh.fill.solid();sh.fill.fore_color.rgb=color(c);sh.shadow.inherit=False
 pg.draw_rect((x,y,x+w,y+h),color=None,fill=rgb(c))
def txt(x,y,s,z=20,c=None,b=0,w=None):
 c=c or fg
 ft=fonts[b];width=w or 914-x
 if ft.text_length(s,fontsize=z)>width:
  zz=width/ft.text_length(s,fontsize=1)
  if zz<z*.87:print(len(titles),s,zz)
  z=zz
 sh=slide.shapes.add_textbox(Pt(x),Pt(y),Pt(width+4),Pt(z*1.3))
 tf=sh.text_frame;tf.word_wrap=False;tf.auto_size=MSO_AUTO_SIZE.NONE;tf.vertical_anchor=MSO_ANCHOR.TOP
 tf.margin_top=tf.margin_bottom=tf.margin_left=tf.margin_right=0
 a=tf.paragraphs[0];a.space_before=a.space_after=Pt(0)
 r=a.add_run();r.text=s;r.font.name='Consolas' if b==2 else 'Calibri';r.font.size=Pt(z);r.font.bold=b==1;r.font.color.rgb=color(c)
 pg.insert_text((x,y+z*.94),s,fontname='ft'+str(b),fontfile='C:/Windows/Fonts/'+['calibri','calibrib','consola'][b]+'.ttf',fontsize=z,color=rgb(c))
def img(n,x,y,w,box=None):
 f=assets[n] if isinstance(n,int) else Path('.venv/'+n+'.png')
 W,H=Image.open(f).size
 l,t,r,bt=box or (0,0,W,H)
 h=w*(bt-t)/(r-l)
 assert y+h<540,(n,y+h)
 pic=slide.shapes.add_picture(str(f),Pt(x),Pt(y),Pt(w),Pt(h))
 pic.crop_left=l/W;pic.crop_right=1-r/W;pic.crop_top=t/H;pic.crop_bottom=1-bt/H
 if box:
  with fitz.open(f) as src:
   with fitz.open('pdf',src.convert_to_pdf()) as tmp:
    sc=tmp[0].rect.width/W
    pg.show_pdf_page(fitz.Rect(x,y,x+w,y+h),tmp,0,clip=fitz.Rect(l*sc,t*sc,r*sc,bt*sc))
 else:pg.insert_image((x,y,x+w,y+h),filename=str(f))
def start(topic,title,src,dark=False,show=True):
 global slide,pg,fg,ac,mut
 fg,ac,mut=(white,mint,'D0D5CE') if dark else (ink,green,gray)
 titles.append(title)
 slide=ppt.slides.add_slide(ppt.slide_layouts[6]);pg=doc.new_page(width=960,height=540)
 bg=ink if dark else paper
 slide.background.fill.solid();slide.background.fill.fore_color.rgb=color(bg)
 pg.draw_rect(pg.rect,fill=rgb(bg),color=None)
 img("mark",44,27,28);txt(81,28,"FinTrack",19,fg,1)
 txt(178,32,"/    "+topic.upper(),13,ac,1)
 if show:txt(44,73,title,36,fg,1)
 rect(44,488,870,1,'454841' if dark else line)
 txt(44,499,src,13,mut,0,812)
 txt(864,498,f"{len(titles):02} / 15",13,ac,1,53)
def item(y,k,a,b,x=44,w=400):
 txt(x,y,k,15,ac,1);txt(x,y+23,a,22,fg,1,w);txt(x,y+53,b,17,mut,0,w)
def row(y,k,a,b):
 rect(44,y,869,1,line);txt(46,y+14,k,18,green,1,180);txt(236,y+14,a,18,ink,1,272);txt(526,y+14,b,17,gray,0,382)
start('CEUB    /    Engenharia de Software','FinTrack','CEUB     /     Engenharia de Software     /     Disciplina de Backend',True,False)
txt(44,115,"FinTrack",72,white,1)
txt(46,211,"Controle financeiro pessoal",27,mint,1,388)
txt(46,269,"Da criação do lançamento",24)
txt(46,300,"à conferência do saldo mensal",24)
txt(46,399,"Wendel, Arthur e Wadson",19,white,1)
txt(46,430,"Professor Daniel Lim-Apo",17,mut)
img(27,443,149,472,(250,81,1440,554))
txt(443,362,"E27   /   Painel da conta de demonstração",13,mut)
start('Problema','Como conferir o saldo do mês?','Histórico Git E30–31   /   BRD §§ 3–4   /   E24 • transações da conta fictícia')
img(24,44,143,535,(250,0,1440,530))
txt(44,407,"R$ 4.200,00  −  R$ 530,00  =  R$ 3.670,00",25,green,1,537)
item(139,'01   /   ORIGEM','Registros dispersos','Navegador e serviço remoto.',609,305)
item(248,'02   /   RISCO','Totais difíceis de explicar','O que foi gasto ou só agendado?',609,305)
item(357,'03   /   PROPOSTA','Uma API por trás do painel','Cada titular vê seus registros.',609,305)
start('Requisitos','O que o backend precisa garantir','BRD • RB01–RB08   /   ERS • RF01–RF14   /   Critérios de sucesso CS01–CS05')
txt(44,135,'NECESSIDADE',14,gray,1);txt(236,135,'FUNÇÃO',14,gray,1);txt(526,135,'COMO VERIFICAR',14,gray,1)
row(165,"Privacidade","Entrar e identificar o titular","A segunda conta não vê a primeira.")
row(225,"Movimentações","Criar, consultar, editar e excluir","Uma nova leitura confirma a edição.")
row(285,"Planejamento","Manter metas e calendário","Um evento não altera o saldo.")
row(345,"Indicadores","Somar o mês selecionado","O total independe da paginação.")
row(405,"Persistência","Recuperar registros","A meta sobrevive à recriação dos serviços.")
start('Arquitetura','O caminho de uma requisição','Diagrama adaptado de compose.yaml, deploy/nginx.conf e backend/app/   /   Documento 03, § 2',True)
txt(44,139,'Navegador',21,mint,1);txt(645,139,'Câmbio opcional via AwesomeAPI',17,mut,0,265)
rect(44,181,869,1,'525850')
for j,(a,b,c) in enumerate([('Nginx','Entrada local','127.0.0.1:8080'),('FastAPI','Contrato HTTP','/api/v1'),('Serviços','Regras e gravação','SQLAlchemy'),('PostgreSQL','Dados do titular','Volume local')]):
 x=44+j*225
 rect(x,225,191,121,'273D30' if j%2==0 else '31332F')
 txt(x+13,238,a,23,white,1,165);txt(x+13,274,b,17,mint,0,167);txt(x+13,304,c,15,mut,0,167)
 if j<3:txt(x+193,264,'→',26,mint,1,31)
txt(44,389,'O navegador envia o pedido à API pelo proxy.',23,white,1)
txt(44,426,'O banco permanece na rede interna do Compose.',19,mut)
start('Código','Onde ficam as regras e os dados?','backend/app/application/finance.py   /   infrastructure/repositories.py   /   Auditoria, critérios 17–19')
for j,(a,b) in enumerate([("api/","Rotas e validação com Pydantic"),("application/","Coordenação das operações"),("domain/","Cálculos e regras de negócio"),("infrastructure/","Modelos, sessões e repositórios")]):
 y=140+83*j;txt(44,y,a,20,green,2);txt(44,y+31,b,19,ink,1)
rect(427,141,486,208,ink)
txt(447,161,"FinanceService.create",17,mint,2)
for j,s in enumerate(["item = self.repository.add(values)","self.session.commit()","self.session.refresh(item)","return item"]):txt(447,202+29*j,s,17,white,2,445)
txt(427,375,"Limite da separação em camadas",20,green,1)
txt(427,407,"FinanceService ainda instancia diretamente",18)
txt(427,433,"o repositório concreto.",18)
start('Banco de dados','Quem é o dono de cada registro?','Modelo simplificado de backend/app/infrastructure/models.py   /   E08–10 • PostgreSQL e Alembic')
rect(44,141,250,92,ink);txt(63,151,'users',24,white,2);txt(63,191,'id  •  UUID',18,mint,2)
rect(165,233,2,39,green);rect(165,270,600,2,green)
for j,t in enumerate(['transactions','goals','events','import_batches']):
 x=44+j*205
 rect(165+200*j,270,2,27,green);rect(x,296,186,76,light)
 txt(x+12,305,t,19,green,2,164);txt(x+12,337,'FK  user_id',16,gray,2)
txt(341,145,"Um titular, zero ou mais registros por tabela.",22,green,1)
txt(341,182,"A chave estrangeira impede registros órfãos.",18)
txt(341,210,"O repositório filtra as consultas por titular.",18)
txt(44,407,"SQLAlchemy 2    /    Alembic 0001    /    NUMERIC(14,2)    /    DATE",21,ink,1)
txt(44,445,"login_buckets controla tentativas de entrada e não possui vínculo direto com users.",16,gray)
start('API REST','Três recursos, o mesmo ciclo de operações','backend/app/api/routes.py • resource_routes   /   E06 e E53 • respostas observadas')
txt(44,136,'/api/v1/transactions        /api/v1/goals        /api/v1/events',21,green,2)
for j,(k,a,b) in enumerate([('POST','Criar','201   Registro criado'),('GET','Listar ou consultar por ID','200   Dados do titular'),('PATCH','Alterar campos enviados','200   Registro atualizado'),('DELETE','Excluir por ID','204   Sem corpo de resposta')]):row(195+55*j,k,a,b)
txt(44,437,'A fábrica de rotas compartilha o fluxo. Cada recurso mantém seu próprio esquema.',19,green,1)
start('Segurança','Entrar é só a primeira verificação','E17 • tela de login   /   infrastructure/security.py, api/dependencies.py e repositories.py')
img(17,44,130,292,(480,230,960,770))
item(138,'01   /   SENHA','Argon2id com salt individual','O servidor compara a senha com o hash.',384,529)
item(240,'02   /   SESSÃO','JWT assinado com HS256','Validade padrão de 15 minutos. Token em memória.',384,529)
item(342,'03   /   AUTORIZAÇÃO','A consulta começa pelo proprietário','Outro titular recebe 404 ao consultar o item.',384,529)
start('Swagger','O contrato inclui os caminhos de erro','E07 • Swagger UI   /   E36–37 • resposta real sem autorização   /   backend/app/api/errors.py')
img(7,44,126,500,(0,0,1440,931))
txt(44,452,'/docs     •     /openapi.json',16,green,2)
for j,(k,s) in enumerate([("401","Sessão ausente ou inválida"),("404","Registro indisponível ao titular"),("409","E-mail já cadastrado"),("422","Dados de entrada inválidos")]):
 y=146+65*j;txt(582,y,k,22,red,1);txt(634,y+3,s,17,ink,1,279)
txt(582,418,"request_id identifica a ocorrência",17,green,1,332);txt(582,444,"sem revelar detalhes internos.",17,gray)
start('Docker Compose','O banco precisa estar pronto antes da API','E14–16 • extrato de docker ps no Chrome   /   AUDITORIA_FINAL.md • recriação com volume preservado')
txt(44,143,"db    →    migrate    →    api    →    web",29,green,1)
img(14,44,212,865,(0,0,755,127))
txt(44,376,"Porta padrão 8080   •   Captura na porta alternativa 18080",18,gray)
txt(44,417,"Na auditoria, a meta de R$ 75,00 manteve o ID após a recriação.",22,green,1)
start('Qualidade','O que as suítes realmente verificam?','E38–44 • execução local   /   E11–13 • GitHub Actions 49029069195',True)
for j,(v,a,b) in enumerate([("35","Backend","PostgreSQL e API"),("16","Python legado","Cálculos e conversão"),("12","Node","Regras financeiras")]):
 x=44+j*294;txt(x,137,v,69,mint,1);txt(x,229,a,23,white,1);txt(x,267,b,18,mut)
rect(44,323,867,1,'555850')
txt(44,344,"63 execuções aprovadas localmente, incluindo parametrizações.",22,white,1)
txt(44,394,"Na CI, a etapa de navegador falhou. Compose e deploy foram pulados.",19,mint)
txt(44,431,"A cobertura de 97,83% das linhas refere-se apenas a finance.js.",17,mut)
start('Demonstração','Do login à conferência do saldo','Roteiro 07 • demonstração local com conta fictícia   /   E20–24 • cenário de referência')
for j,(a,b) in enumerate([("Ambiente","Containers, login e painel vazio"),("Dados","Receita, despesas e nova consulta"),("Correção","Editar, excluir e conferir o saldo"),("Contrato","Swagger, acesso protegido e erro"),("Validação","Resultado dos testes automatizados")]):
 y=142+j*62;txt(44,y,f"0{j+1}",18,green,1);txt(84,y,a,19,ink,1);txt(206,y,b,18,gray,0,309)
img(22,554,137,300,(445,205,995,795))
start('Conferência','O painel confere com a API?','E02 • resposta JSON   /   E24 e E27 • conta fictícia da coleta original')
img(27,44,142,537,(250,80,1440,551))
for j,(a,v) in enumerate([("Serviços","+ 4.200,00"),("Mercado","− 410,00"),("Transporte","− 120,00")]):
 y=145+55*j;txt(613,y,a,19);txt(774,y,v,19,green if not j else red,1)
rect(612,308,299,1,line);txt(613,323,"R$ 3.670,00",38,green,1)
txt(44,410,"O compromisso de R$ 99,00 permanece no calendário.",23,ink,1)
txt(44,446,"Agendar um vencimento não cria uma despesa.",18,gray)
start('Conformidade','O que está comprovado e o que falta?','Documento 05 • matriz de conformidade, §§ 16 e 16.1   /   Auditoria final')
for j,(k,a,b) in enumerate([("Backend","Login, REST e três CRUDs","E06, E17–29 e E45–53"),("Persistência","Docker, ORM e migração","E08–10, E14–16 e auditoria"),("Qualidade","Testes, erros e Swagger","E03, E07, E36–44"),("Documentação","BRD, ERS, diagramas e plano","Documentos 01 a 05")]):row(139+j*55,k,a,b)
rect(44,374,868,89,light)
txt(60,384,"Pendências de entrega",18,green,1)
txt(60,414,"Divisão individual sem registro e acesso à revisão final do GitHub a confirmar.",18,ink)
start('Conclusão','Como demonstrar confiança no saldo?','CEUB    /    Backend    /    Wendel, Arthur e Wadson',True)
txt(44,137,"R$ 3.670,00",71,mint,1)
txt(44,243,"Três lançamentos explicam o resultado.",31,white,1)
txt(44,310,"A API identifica o titular, valida cada mudança e recalcula o período.",21,mut)
txt(44,352,"A nova consulta permite conferir o valor gravado.",21,mut)
txt(44,422,"Perguntas?",25,mint,1)
for j,(s,t) in enumerate(zip(ppt.slides,json.loads(Path('.venv/talk.json').read_text())),1):
 s.notes_slide.notes_text_frame.text=t
ppt.save(out.with_suffix('.pptx'))
doc.set_toc([[1,t,j+1] for j,t in enumerate(titles)])
doc.set_metadata({'title':'FinTrack | Backend','author':ppt.core_properties.author})
doc.subset_fonts()
doc.save(out.with_suffix('.pdf'),garbage=4,deflate=True)
Path('.venv/titles.json').write_text(json.dumps(titles),encoding='utf8')
print(len(titles))

