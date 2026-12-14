filename="07_Roteiro_Apresentacao"
subject="Roteiro de apresentação"
subtitle="15 slides   /   12 min 40 s   /   Demonstração de 5 minutos"
banner="ROTEIRO ORAL    /    BACKEND"
sections=["Tempo e organização dos blocos","Problema e requisitos","Arquitetura e modelo de dados","API, acesso e respostas","Infraestrutura, testes e abertura da demonstração","Conferência e conclusão","Preparação do ambiente","Demonstração ao vivo","Swagger, erro e execução dos testes","Plano de contingência","Perguntas sobre contratos e segurança","Perguntas sobre arquitetura e qualidade"]
numbers=list(range(3,15))
intro="Guia de ensaio para a apresentação 06_Apresentacao_FinTrack. A duração é uma proposta ajustável. Os blocos podem ser distribuídos entre os integrantes após o ensaio. As falas são sugestões e os tempos incluem a leitura dos diagramas."
pics=0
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
stripe(foot,"FINTRACK    /    ENGENHARIA DE SOFTWARE","VERSÃO 1.0      /      ")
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
table(["Seção","Conteúdo","Página"],[[f"{i:02}",t,str(p)] for i,(t,p) in enumerate(zip(sections,numbers),1)],[22,122,24],10.5,4)
sub("Escopo da edição")
para(intro)
note("Fontes primárias   •   Requisito1.txt e Requisito2.txt em docs/requisitos_professor/. Documentação, auditoria e evidências em docs/projeto-final/. Os códigos E01 a E53 remetem a evidencias/INDICE_EVIDENCIAS.md.")
note("Base de código   •   https://github.com/rth-ur/controle_financeiro   |   00dab67 e revisões locais de 13/12/2026. As alterações locais não estão necessariamente disponíveis nesse commit.")

import json
names=json.loads((tmp/"titles.json").read_text())
times=[20,30,30,40,35,40,40,45,35,30,35,300,25,35,20]
def clock(t):return f"{t//60:02}:{t%60:02}"
notes=[]
def cue(n,why,words,transition):
 start=sum(times[:n-1]);end=start+times[n-1]
 t=f"{clock(start)}–{clock(end)}   /   {clock(times[n-1])}"
 sub(f"{n:02}   {names[n-1]}")
 text(t+'   •   '+why,10,True,muted,0,6)
 para('“'+words+'”')
 text("Transição   •   "+transition,10.5,False,green,0,6)
 notes.append(t+'  '+why+'\n\n'+words+'\n\nTransição: '+transition)
def code(s):
 for t in s.splitlines():
  p=doc.add_paragraph();fmt(p,1,2,14)
  p._p.get_or_add_pPr().append(elem("shd",fill=pale))
  r=run(p,t,9.5,False,green);r.font.name="Consolas"
  add('<div style="padding:3pt 5pt;background:#eaf5ec;font:9.5pt Consolas;color:#145732">'+escape(t)+'</div>')
new(1)
para("Conduzam a apresentação por uma única pergunta. Como demonstrar que o saldo do mês pertence à pessoa certa e corresponde ao que foi salvo? O exemplo de R$ 3.670,00 liga a interface às decisões de implementação.")
table(["Bloco","Slides","Janela","Tempo"],[[t,f"{a:02}–{b:02}" if a!=b else str(a),clock(sum(times[:a-1]))+"–"+clock(sum(times[:b])),clock(sum(times[a-1:b]))] for a,b,t in [(1,3,"Problema e requisitos"),(4,6,"Arquitetura e dados"),(7,9,"API e identidade"),(10,11,"Docker e qualidade"),(12,12,"Demonstração"),(13,15,"Resultados e conclusão")]],[66,26,45,31],11,7)
sub("Como adaptar a duração")
tab("Limite|Ajuste proposto","""12 minutos|Economizem 10 segundos em cada um dos slides 3, 5, 6 e 9. Preservem o tempo da demonstração.
12 min 40 s|Sigam as janelas da tabela. Façam a troca de janela durante a transição para o slide 12.
15 minutos|Reservem os 2 min 20 s adicionais para detalhar os testes com dois titulares e responder às perguntas.
Tempo reduzido|Mostrem uma só edição ao vivo e usem as capturas para o restante. Identifiquem o que veio do ensaio.""",[44,124],10.5,6)
sub("Preparação de quem apresenta")
para("Escolham os responsáveis pelos blocos sem atribuir contribuições históricas. Mantenham o terminal, a aplicação e o Swagger abertos. Deixem os documentos 05 e 06 em PDF disponíveis localmente para contingência.")
new(2)
cue(1,"Apresentar a equipe e a questão central.","Somos Wendel, Arthur e Wadson, do curso de Engenharia de Software do CEUB. O FinTrack organiza as finanças pessoais. Vamos mostrar de onde vêm os números deste painel e como o backend garante que cada consulta use a conta correta.","Comecemos pelos lançamentos que explicam esse saldo.")
cue(2,"Apontar a lista e a soma na imagem.","Na primeira versão, os registros dependiam do navegador. Depois, as transações passaram por um serviço remoto. A evolução do backend reuniu os dados sob uma identidade. Nesta conta de exemplo, recebemos 4.200 reais e registramos 530 reais em despesas. A diferença é 3.670. Precisamos conseguir repetir essa conta depois de alterar ou excluir um item.","Que comportamento precisamos exigir do sistema para confiar nessa diferença?")
cue(3,"Relacionar requisitos a provas observáveis.","Cada linha une uma necessidade a uma verificação. Por exemplo, o titular pode consultar o próprio lançamento, mas outra conta não pode acessar o mesmo registro. Um vencimento aparece no calendário sem entrar no saldo. E uma alteração deve continuar visível quando fizermos uma nova consulta. Esses critérios vieram do BRD e da especificação de requisitos.","Vamos seguir o pedido do navegador até o banco.")
note("Apoio   •   Documentos 01 e 02. A privacidade corresponde a RB02 e RF04. A separação entre eventos e transações está em RN12.")
new(3)
cue(4,"Percorrer o diagrama da esquerda para a direita.","O Nginx entrega a interface e encaminha os pedidos para a API FastAPI. O navegador usa a mesma origem para os dois. A API identifica o usuário e valida a entrada. Os serviços coordenam a gravação pelo SQLAlchemy no PostgreSQL. A única porta publicada para o uso normal é a da web. A consulta de câmbio sai do navegador para um serviço externo e não participa da gravação de uma despesa.","Dentro da API, o que acontece antes de devolver uma confirmação?")
cue(5,"Explicar o trecho de FinanceService.create.","O repositório associa o novo objeto ao titular e à sessão. O commit confirma a transação. O refresh relê o objeto persistido antes da resposta. Se uma exceção atravessa a dependência de sessão, ela executa rollback. Isso vale para a transação ainda aberta. O desenho separa responsabilidades, embora o serviço ainda instancie diretamente o repositório concreto.","Agora podemos distinguir o vínculo no banco da autorização na aplicação.")
cue(6,"Apontar a chave comum às quatro tabelas.","Cada transação, meta, evento ou lote de importação referencia um usuário por user_id. A chave estrangeira exige que o titular exista. A consulta filtrada pelo titular é que impede acesso aos dados de outra pessoa. Os valores usam casas decimais fixas e as datas financeiras representam dias civis. O Alembic registra a revisão do esquema. A tabela de limitação de login é independente dessas quatro relações.","Como oferecer o mesmo conjunto de operações para recursos diferentes?")
note("Apoio   •   backend/app/application/finance.py, infrastructure/models.py, api/dependencies.py e E08–10. A revisão aplicada foi 0001.")
new(4)
cue(7,"Distinguir coleção e registro individual.","Na coleção, POST cria e GET lista. No caminho com identificador, GET detalha, PATCH altera os campos enviados e DELETE exclui. A criação retorna 201 e a exclusão bem-sucedida retorna 204, sem corpo. A fábrica resource_routes monta essas operações para transações, metas e eventos. Cada recurso preserva suas próprias validações. Na listagem de transações, o resumo mensal considera o período inteiro, mesmo quando consultamos só uma página.","Antes de acessar um desses caminhos, precisamos identificar o titular.")
cue(8,"Separar senha, sessão e autorização.","No cadastro, o servidor armazena um hash Argon2id com salt individual. No login, verifica a senha e emite um JWT assinado. Por padrão, a validade é de quinze minutos. O cliente guarda o token em memória. A API confere assinatura, expiração, emissor e audiência, depois verifica se a conta está ativa e se a versão da sessão continua válida. Ao sair, essa versão muda. Nas consultas privadas, o repositório restringe os registros ao usuário atual.","Vejamos como o contrato comunica recusas e erros de entrada.")
cue(9,"Mostrar os grupos do Swagger e os códigos.","A documentação é gerada a partir das rotas e dos esquemas. Sem sessão válida, o pedido privado recebe 401. Com uma conta válida, um registro alheio aparece como indisponível, com 404. O cadastro duplicado gera 409 e uma entrada inválida pode gerar 422. O identificador da requisição ajuda a localizar uma ocorrência sem expor uma falha interna na resposta.","Essa API depende de um ambiente que precisa iniciar na ordem correta.")
note("Apoio   •   backend/app/api/routes.py, api/errors.py, infrastructure/security.py e infrastructure/repositories.py. A tela E07 mostra apenas uma parte das 23 operações.")
new(5)
cue(10,"Distinguir estado saudável e serviço concluído.","O Compose aguarda o banco ficar disponível, aplica a migração e só então inicia a API e a web. A migração é uma tarefa pontual. A saída com código zero indica conclusão. Esta captura usa a porta alternativa 18080. Em outra execução, a auditoria recriou os serviços preservando o volume e recuperou uma meta com o mesmo identificador e 75 reais.","A inicialização prova disponibilidade. A próxima pergunta é o que foi testado.")
cue(11,"Dar um exemplo de teste e delimitar os números.","Foram 35 execuções de backend, 16 de Python legado e 12 de Node. Um teste de edição compara os campos devolvidos no PATCH com uma nova leitura. Outro cenário confere o isolamento entre dois titulares. Os 97,83% de linhas cobertas pertencem apenas ao arquivo finance.js. Na execução remota registrada, a etapa de navegador falhou. A bateria local passou, mas a integração contínua não ficou verde.","Vamos repetir uma parte dessas verificações com uma conta fictícia.")
cue(12,"Usar as seções 7 a 9 para executar a demonstração.","Vou abrir os serviços, entrar em uma conta vazia e registrar movimentações. Antes de salvar a edição, vamos prever o novo saldo. Depois vamos comparar a leitura autorizada com a resposta sem credenciais e ver o resultado dos testes.","Voltem ao slide 13 quando o terminal mostrar o resultado ou quando o tempo da demonstração acabar.")
note("Os cinco minutos do slide 12 incluem as ações no navegador e no terminal. Se os testes ainda estiverem em execução, informem isso e distingam o resultado anterior do atual.")
new(6)
cue(13,"Confrontar o painel com os três lançamentos.","A receita foi de 4.200 reais. Mercado passou para 410 e Transporte custou 120. A saída temporária já foi excluída. O saldo final é 3.670 reais. Na captura original, o vencimento de Internet de 99 reais ficou no calendário. Isso explica por que não reduzimos o saldo uma segunda vez.","Agora podemos ligar os resultados às exigências do professor.")
cue(14,"Localizar as evidências de conformidade e as pendências.","O documento 05 relaciona cada exigência à implementação e a uma prova. A coleta complementar mostra a edição e a exclusão de metas e eventos. O plano documenta cinco ciclos, mas não dispomos de uma divisão histórica individual confirmada. Também é preciso conferir se o professor tem acesso à revisão final do repositório. Esses limites estão registrados na matriz.","O que conseguimos afirmar com base nas verificações realizadas?")
cue(15,"Responder à questão inicial e abrir perguntas.","Conseguimos reconstruir o saldo a partir de três lançamentos e conferir a gravação em uma nova leitura. O backend combina validação, controle por titular e persistência. Podemos voltar ao contrato, ao modelo de dados ou aos testes para discutir qualquer uma dessas decisões.","Abram para perguntas. As respostas técnicas estão nas seções 11 e 12.")
sub("Se o resultado ao vivo divergir")
para("Mostrem o valor efetivamente obtido. Confiram conta, mês, tipos, valor de Mercado e exclusão do item temporário. Se a causa continuar incerta, usem o slide como registro do ensaio anterior e deixem a divergência explícita.")
new(7)
para("Antes da aula, abram o Docker Desktop e usem dois terminais PowerShell na raiz de uma cópia exclusiva para demonstração. Confirmem que a porta 8080 está livre e que o arquivo .env, se existir, pertence a essa cópia. Não imprimam o conteúdo do arquivo.")
sub("Terminal A   /   aplicação")
code("""$env:COMPOSE_PROJECT_NAME = "fintrackaula"
if (-not (Test-Path .env)) { python scripts/configure_env.py }
docker compose config --quiet
docker compose up -d --build --wait web
docker compose ps -a
$base = "http://127.0.0.1:8080"
Invoke-RestMethod "$base/api/v1/health/ready" """)
sub("Terminal B   /   preparar testes com internet")
code("""$env:COMPOSE_PROJECT_NAME = "fintrackaula"
docker compose --profile tests --profile backend-tests build tests backend-tests
docker compose --profile backend-tests pull db-test
docker compose run --rm backend-tests
docker compose run --rm tests""")
para("O primeiro ensaio confirma que os serviços de teste funcionam e evita downloads na apresentação. Deixem o banco de teste disponível. Os testes usam db-test, separado do banco da demonstração. Não usem o seed de evidências, que grava novas imagens e usa outra porta.")
sub("Abas e conta de demonstração")
para("Separem http://127.0.0.1:8080/ e http://127.0.0.1:8080/docs. Criem uma conta inédita em example.com, com senha fictícia de 15 a 128 caracteres. Saiam sem lançar dados. Usem uma conta nova para cada ensaio do saldo. Mantenham os PDFs 05 e 06 no computador.")
note("A configuração normal usa a porta 8080. As capturas anteriores em 18080 e o teste de persistência em 18139 representam execuções independentes. Não presumam que continuam disponíveis.")
new(8)
para("No slide 12, iniciem o cronômetro. Usem o mesmo mês para todos os lançamentos. Os valores da tabela são inteiros e podem ser digitados sem separador de milhar.")
tab("Tempo|Ação|O que mostrar ou dizer","""0:00–0:20|1. Containers|No terminal A, executar docker compose ps -a. Mostrar db, api e web saudáveis e migrate com saída zero.
0:20–0:40|2. Login|Entrar na conta fictícia preparada. Manter a senha oculta. Não recarregar a aplicação durante a sessão.
0:40–0:55|3. Dashboard|Selecionar o mês atual e confirmar que os totais começam zerados.
0:55–1:20|4. Receita|Criar Serviços de design, 4200, Pix e Freelance. A receita passa a R$ 4.200,00.
1:20–2:10|5. Despesas|Registrar Mercado por 385, Transporte por 120 e Temporário por 35. Usar Pix e as categorias Alimentação, Transporte e Geral. Saldo de R$ 3.660,00.
2:10–2:50|6. Consulta, edição e exclusão|Em Transações, localizar Mercado e editar para 410. Saldo de R$ 3.635,00. Excluir apenas Temporário e confirmar. Devem restar três itens.
2:50–3:10|7. Indicadores|Voltar ao Dashboard. Conferir despesas de R$ 530,00, saldo de R$ 3.670,00 e taxa de poupança de 87,4%.""",[29,42,97],10,5)
sub("O que a edição deve provar")
para("A despesa aumentou R$ 25,00. A exclusão remove R$ 35,00 do total de saídas. A atualização líquida é de R$ 10,00 a favor do saldo em relação aos R$ 3.660,00 anteriores. Antes de repetir um envio lento, consultem a lista para evitar duplicar o lançamento.")
note("Se faltar tempo, omitam a despesa Temporário e usem a imagem E23 para explicar a confirmação da exclusão. Identifiquem a parte que foi exibida por captura.")
new(9)
tab("Tempo|Ação|Procedimento","""3:10–3:30|8. Swagger|Abrir /docs em outra aba. Mostrar GET /api/v1/health/ready, escolher Try it out e Execute. Conferir 200. Mostrar os grupos de transações, metas e eventos.
3:30–3:50|9. Endpoint protegido|Sem autorizar o Swagger, abrir GET /api/v1/transactions e executar. Esperar 401. A aplicação na outra aba obteve a lista porque mantém sua sessão em memória.
3:50–4:10|10. Erro tratado|Mostrar error.code, message e request_id no 401. Para exemplificar validação local, abrir nova transação e tentar adicionar com os campos vazios. Cancelar o formulário.
4:10–5:00|11. Testes|No terminal B, executar a suíte de backend. Mostrar o resumo e explicar um caso de alteração seguida de nova leitura. Se houver tempo, executar também a suíte legada.""",[29,37,102],10,6)
sub("Comandos da demonstração")
code("""docker compose run --rm backend-tests
docker compose run --rm tests""")
para("Os tempos variam conforme a máquina. Para reduzir a espera, iniciem a primeira suíte logo depois de mostrar os containers e voltem ao terminal no último passo. Se o ensaio anterior tiver usado a segunda suíte, exibam o resultado identificado como anterior.")
sub("Alternativa para mostrar a resposta HTTP")
code("""curl.exe -i http://127.0.0.1:8080/api/v1/transactions""")
para("A solicitação sem credenciais deve receber 401. Para mostrar o caso com autorização sem expor credenciais, usem a lista da aplicação e a consulta registrada em E01–02. E03 mostra o estado autorizado com o valor ocultado.")
note("Ao terminar, no mesmo projeto, usem docker compose --profile backend-tests stop para preservar o volume. Não removam volumes de outras instâncias.")
new(10)
para("Combinem um limite de 30 segundos para tentar recuperar a demonstração. Se o problema persistir, informem o que falhou, abram o PDF local e identifiquem a data das evidências apresentadas.")
tab("Ocorrência|Resposta imediata|Alternativa documentada","""Sem internet|Usar imagens já preparadas e evitar o conversor externo. Testar a prontidão local.|Se o ambiente estiver incompleto, usar o PDF 05, páginas 9–18.
Docker indisponível|Conferir o Docker Desktop e executar docker compose ps -a no projeto correto.|Mostrar a página 17 do documento 05 e explicar a ordem dos serviços.
Porta 8080 ocupada|Em cópia de ensaio, trocar exclusivamente a publicação web para 127.0.0.1:18139:8080 se a porta estiver livre. Repetir a inicialização e atualizar todas as URLs.|Manter o serviço alheio intacto. Se a troca não couber no tempo, mostrar E14–16.
Navegador travado|Usar uma janela privada de outro navegador e entrar de novo. Conferir os dados existentes antes de salvar.|Mostrar o GET de prontidão e a consulta sem autorização pelo terminal.
Sessão encerrada|Entrar novamente na mesma conta e conferir a lista antes de continuar.|Slides 8 e 9 ou E17, E29 e E36–37.
Testes demorados ou com falha|Mostrar o estado real e registrar a falha. Não declarar aprovação antecipada.|E38–44 para a execução anterior. E11–13 para a falha na CI.""",[36,76,56],10,5)
sub("Se a apresentação precisar ser totalmente offline")
para("Abram o documento 05 nas páginas 9–14 para mostrar login e operações, 15–16 para Swagger e erros e 17–19 para infraestrutura e testes. As imagens de metas e eventos vêm de uma conta complementar. Avisem que se trata de execução anterior.")
new(11)
def qa(q,a):
 text(q,12,True,green,5,4);text(a,10.8,False,ink,0,7)
qa("O que caracteriza o uso de REST no FinTrack?","A API identifica recursos por URLs e usa métodos HTTP com efeitos definidos. POST cria na coleção, GET consulta, PATCH envia os campos alterados e DELETE remove o item indicado. O projeto publica o contrato em /openapi.json.")
qa("Por que usar PATCH em vez de PUT?","A edição preserva os campos ausentes. Em api/routes.py, model_dump(exclude_unset=True) envia ao serviço somente os campos recebidos. Um corpo vazio é rejeitado. Não há rota PUT para substituição integral.")
qa("Qual é a diferença entre 401, 403 e 404?","401 indica credencial ausente ou inválida. 403 expressa acesso recusado a uma identidade reconhecida. Neste projeto, a busca de outro titular resulta em 404, assim como o registro inexistente. O filtro por usuário já faz parte da consulta.")
qa("O JWT esconde as informações do usuário?","A assinatura HS256 permite verificar integridade e origem. O conteúdo não é cifrado. O token inclui identificador, versão, emissão, validade, emissor e audiência. A senha não está entre essas informações. O transporte público exigiria HTTPS.")
qa("Se o token ainda não expirou, como o logout funciona?","AuthService.logout incrementa token_version. A dependência current_user compara essa versão com o campo ver do token. Todas as sessões anteriores da conta deixam de ser aceitas. Há uma consulta ao banco para validar o estado do usuário.")
qa("Por que usar Argon2id com salt?","O servidor guarda uma representação irreversível e usa o verificador da biblioteca. O salt individual faz a mesma senha gerar hashes distintos. O teste de cadastro verifica essa diferença e valida os dois hashes. O projeto configura custo de tempo 3, memória de 65.536 KiB e paralelismo 1.")
note("Referências   •   backend/app/api/dependencies.py, api/routes.py, infrastructure/security.py, application/auth.py e backend/tests/test_api.py.")
new(12)
qa("O que o ORM resolve? E o Alembic?","O SQLAlchemy mapeia objetos para tabelas e coordena consultas e transações. O Alembic controla a evolução do esquema. A revisão 0001 foi aplicada no PostgreSQL. O teste test_migration_matches_models compara os modelos com a migração.")
qa("O projeto segue arquitetura limpa?","O domínio concentra regras independentes de HTTP e ORM. As rotas e os serviços estão separados. A aplicação ainda instancia OwnedRepository e importa SQLAlchemy no resumo. Uma evolução possível seria introduzir contratos de persistência para inverter essa dependência.")
qa("Por que usar Docker Compose e um banco separado para testes?","O Compose define serviços, rede, volume e ordem de inicialização. O perfil backend-tests usa o banco db-test em armazenamento temporário. A suíte cria um esquema de teste isolado. As operações não precisam atingir o banco da demonstração.")
qa("Como sabemos que a edição realmente foi gravada?","test_owned_crud compara a resposta de edição com uma nova consulta nos três recursos. A auditoria também recuperou uma meta após recriar os containers mantendo o volume. Esse segundo ensaio não equivale a recuperar um backup.")
qa("Como o painel evita perder centavos ou somar apenas uma página?","O backend usa Decimal e o banco usa NUMERIC(14,2) nos valores. O resumo agrega registros do usuário no período sem limitar a soma à página exibida. A suíte testa 0,10 + 0,20 − 0,30 e outro cenário com 105 transações.")
qa("Por que a CI falhou se os testes passaram localmente?","O registro remoto confirma falha na integração de navegador, depois da etapa PostgreSQL. O extrato disponível não traz a causa. Para diagnosticá-la, seria preciso consultar o primeiro erro desse job e reproduzir as condições. Os 63 resultados locais não substituem a execução remota.")
note("Referências   •   backend/tests/conftest.py, test_api.py, backend/app/application/finance.py, compose.yaml, .github/workflows/ci.yml e E11–13.")
assert len(notes)==15 and sum(times)==760
(tmp/"talk.json").write_text(json.dumps(notes),encoding="utf8")

for para in doc.paragraphs:
 if para.style.name=='Heading 1' and 'continuação' in para.text:
  para.style=doc.styles['Normal']
doc.save(out.with_suffix(".docx"))
css="""<meta charset=utf-8><style>@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Calibri;-webkit-print-color-adjust:exact}section{width:210mm;height:297mm;position:relative;padding:25mm 21mm 23mm;break-after:page}header,footer{position:absolute;left:21mm;right:21mm;display:flex;justify-content:space-between;font-size:9pt;color:#514F49}header{top:11mm;padding-bottom:3mm;border-bottom:1px solid #ccd9cb}footer{bottom:11mm;padding-top:3mm;border-top:1px solid #ccd9cb}b{color:#166534}td{overflow-wrap:break-word}</style>"""
html=css+''.join(f'<section><header><b>FinTrack　 /　 BACKEND</b>{banner}</header><main>{"".join(parts)}</main><footer><b>FINTRACK    /    ENGENHARIA DE SOFTWARE</b>VERSÃO 1.0　 /　 {i:02}</footer></section>' for i,parts in enumerate(pages,1))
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
for j in range(0,len(f),8):sheet.crop((0,345*(j//4),972,345*(j//4+2))).save(tmp/("rev"+str(j)+".png"))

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

