filename="02_ERS_SRS_FinTrack"
subject="Especificação de Requisitos de Software"
subtitle="ERS / SRS   •   Software Requirements Specification"
banner="ESPECIFICAÇÃO    /    ERS"
sections=["Introdução e propósito","Escopo, visão geral e atores","Requisitos funcionais","Requisitos não funcionais","Regras de negócio","Restrições e interfaces","Critérios de aceitação","Matriz de rastreabilidade"]
numbers=[3,4,5,7,9,11,12,16]
intro="Esta especificação consolida ERS_SRS.md, o BRD, REGRAS_NEGOCIO.md e RASTREABILIDADE.md. A auditoria final atualiza os resultados da validação. Os critérios expressam o que deve ser verificado. A matriz indica o alcance das provas existentes."
pics=0
codes=[("RF",18),("RNF",12),("RB",10),("RN",20),("TA",24)]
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

rules=[
("Cadastro","Cada conta exige nome e e-mail válido e único. A comparação ignora espaços nas extremidades e diferenças de maiúsculas. A conta começa sem registros financeiros."),
("Senha","A senha deve conservar os caracteres informados. O sistema guarda apenas uma representação irreversível com proteção individual e nunca exibe a senha em consultas ou registros de operação."),
("Sessão","Apenas titulares ativos com sessão válida podem operar. A expiração bloqueia novas operações. Sair encerra as sessões anteriores da conta. Recarregar a página exige novo login."),
("Titularidade","A identidade confirmada determina o titular. Conhecer o identificador de um registro alheio não permite consultá-lo ou alterá-lo. A mesma restrição vale para totais e importações."),
("Valores","Os valores são em reais, de zero a R$ 999.999.999.999,99, respeitando os mínimos de cada campo. Valores negativos, inválidos ou com fração de centavo devem ser recusados sem arredondamento silencioso."),
("Receita e despesa","Todo lançamento tem valor positivo. O tipo receita aumenta o saldo e o tipo despesa o reduz."),
("Saldo","O saldo do período é a soma das receitas menos a soma das despesas do titular, independentemente da página exibida. Preservar o sinal negativo. Sem lançamentos, os totais são zero."),
("Data","A data civil é obrigatória e pode ser futura. O lançamento integra o período dessa data, sem depender de confirmação de pagamento. A mudança de fuso não deve alterar o dia registrado."),
("Indicadores","O período inicial é o mês corrente em São Paulo. O histórico inclui o mês selecionado e os cinco anteriores, com zero nos meses vazios. A taxa de poupança é 100 × saldo ÷ receitas. Sem receita, indicar “não aplicável”. Categorias somam despesas. Métodos somam receitas e despesas."),
("Metas","Exigir nome, alvo positivo e valor atual não negativo. Exibir 100 × atual ÷ alvo com uma casa decimal. A barra termina em 100%, mesmo se o valor superar o alvo. Ao atingir o alvo, a meta está concluída e o restante é zero."),
("Eventos","Exigir título, data e tipo. Contar eventos mesmo sem valor. Valores informados devem ser não negativos. Salário e extra são entradas previstas. Fixo, recorrente, vencimento e outro são saídas previstas."),
("Independência","Atualizar uma meta ou agendar um evento não cria movimentação. O titular registra a transação à parte. A classificação “recorrente” não cria novas ocorrências."),
("Classificação","Usar o catálogo fixo de categorias e métodos. Qualquer categoria pode classificar receita ou despesa. O titular pode reclassificar um lançamento, mas não editar o catálogo. Recalcular a distribuição após a troca."),
("Conteúdo","Recusar campos obrigatórios vazios ou compostos só por espaços. Respeitar os limites de tamanho definidos na ERS e tratar o conteúdo informado como texto."),
("Confirmação","Confirmar a operação somente após gravá-la por inteiro. Se falhar, manter o estado anterior. Após o sucesso, atualizar listas e indicadores. Impedir envios duplicados e não repetir automaticamente uma gravação sem resposta."),
("Exclusão","Pedir confirmação antes de excluir. Cancelar mantém o registro. Confirmar retira o item das consultas e dos cálculos, sem lixeira ou efeito sobre outras entidades. Informar quando o item já não existir."),
("Identificação","Cada registro recebe um identificador único e permanente. Uma edição não pode substituir esse identificador nem transferir a titularidade."),
("Importação","Conferir origem, titular e prévia antes da carga. Rejeitar lotes inválidos por inteiro e impedir reaplicação. Preservar a origem e os registros com identificadores antigos repetidos. Não divulgar dados importados."),
("Câmbio","Usar o real como referência e somente cotações positivas. Informar indisponibilidade quando a consulta falhar. A conversão não modifica movimentações, metas ou eventos."),
("Fidelidade","Perfil e indicadores devem refletir os dados do titular. Identificar exemplos fictícios e limitar seu uso a demonstrações e testes. Controles demonstrativos não podem confirmar ações inexistentes.")]
assert [x[0] for x in rows("REGRAS_NEGOCIO","RN")]==[f"RN{i:02}" for i in range(1,21)]

new(1)
para("O FinTrack organiza receitas, despesas, metas e eventos financeiros em contas individuais. O titular deve conseguir reconstruir o saldo de um mês a partir dos lançamentos e conferir separadamente os valores que planeja receber ou gastar.")
sub("Propósito")
para("Definir o comportamento observável da aplicação e os critérios que permitem ao grupo e ao professor avaliar cada entrega. A especificação preserva os identificadores do BRD e liga cada requisito às regras que limitam seu uso.")
sub("Como ler os identificadores")
tab("Sigla|Significado|Aplicação","""RB|Requisito de negócio|Necessidade do titular ou da entrega acadêmica.
RN|Regra de negócio|Cálculos, permissões e condições de integridade.
RF|Requisito funcional|Ação ou resposta esperada do sistema.
RNF|Requisito não funcional|Condição de qualidade, operação ou entrega.
TA|Teste de aceitação|Cenário e resultado que devem ser comparados.""",[20,51,97])
sub("Prioridades e evidências")
para("P0 identifica o núcleo da solução ou da entrega. P1 reúne requisitos complementares da especificação local. A prioridade do projeto não altera as obrigações dos enunciados do professor.")
para("Por exemplo, RB05 exige acompanhar metas. RF07 permite atualizar o valor acumulado. RN10 define o progresso e TA06 exige verificar o comportamento acima do alvo. Uma prova do cálculo isolado não comprova toda a experiência no navegador.")
new(2)
para("O usuário entra em sua conta, consulta o período e registra ou corrige informações. A aplicação grava cada operação confirmada e apresenta os indicadores do titular. Uma alteração de meta ou evento não altera o saldo de transações.")
sub("Atores e limites")
tab("Ator|Interação prevista","""Visitante|Cadastrar uma conta ou entrar. Não recebe registros financeiros antes de se identificar.
Titular|Consultar e manter suas transações, metas e eventos. Conferir relatórios e encerrar a sessão.
Operador autorizado|Conferir a origem e o titular de um lote antigo antes da importação local. Esse papel não concede consulta geral às contas.
Serviço de câmbio|Fornecer cotações para a conversão informativa. A indisponibilidade externa deve ficar restrita a essa consulta.
Equipe e professor|Preparar e avaliar evidências reproduzíveis com dados fictícios.""",[49,119])
sub("Necessidades de negócio")
table(["ID","Necessidade","ID","Necessidade"],[[f"RB{i:02}",a,f"RB{i+5:02}",b] for i,(a,b) in enumerate(zip(["Identificação e sessão","Privacidade individual","Movimentações","Classificação","Metas financeiras"],["Calendário","Indicadores mensais","Conservação dos dados","Navegação e câmbio","Validação acadêmica"]),1)],[19,65,19,65],10,5)
sub("Fora do escopo")
para("Não há integração bancária, pagamentos, contas compartilhadas, lançamentos recorrentes automáticos ou edição do catálogo. Segundo fator, recuperação de senha e alertas automáticos não integram a entrega. O livro de movimentações usa reais.")
rf=rows("ERS_SRS","RF")
nf=rows("ERS_SRS","RNF")
ta=rows("ERS_SRS","TA")
def clean(x):
 for a,b in [('email','e-mail'),('suites','suítes'),('reload','recarga'),('owner','titular'),('restart','reinício'),('labels','rótulos'),(chr(96),''),('<=','≤'),('>=','≥'),('UI','interface'),('swap','inversão'),('mutação','alteração'),('mutações','alterações') ,('cadastro/login','cadastro e login'),('sem fallback financeiro silencioso em storage','sem usar o armazenamento do navegador como fonte financeira alternativa'),('sidebar','barra lateral'),('inclusão de','inclusão de'),('após recarga/reinício','após recarga ou reinício'),('campos inválidos','campos inválidos'),('dry-run','prévia'),('Dry-run','Prévia'),('backup/restauração','backup e restauração'),('assets','recursos locais'),('healthchecks','verificações de saúde'),('labels','rótulos'),('payload de script','trecho de script'),('retry automático','reenvio automático'),('salario 100','do tipo salário com valor 100'),('limite IP','limite por IP'),('na interface','na interface')]:x=x.replace(a,b)
 return x
for st in (0,9):
 if st==0:new(3)
 else:more("3. Requisitos funcionais  ·  continuação")
 label("IDENTIDADE, MOVIMENTAÇÕES E PLANEJAMENTO" if not st else "CONSULTAS, INTEGRIDADE E OPERAÇÃO")
 table(["ID","Comportamento esperado","Aceitação","Nível"],[[i,clean(t),a,p] for i,t,r,a,p in rf[st:st+9]],[19,103,30,16],10,5)
 note("A seção 8 relaciona cada requisito às regras e aos módulos do projeto. A presença de um teste relacionado indica cobertura do cenário descrito, que pode ser parcial.")
for st in (0,6):
 if not st:new(4)
 else:more("4. Requisitos não funcionais  ·  continuação")
 label("PROTEÇÃO, INTEGRIDADE E QUALIDADE" if not st else "OPERAÇÃO, USABILIDADE E ENTREGA")
 table(["ID","Condição exigida","Aceitação","Nível"],[[i,clean(t),a.split(';')[0],p] for i,t,r,a,p in nf[st:st+6]],[22,100,30,16],10.5,6)
 sub("Interpretação dos resultados")
 para("A suíte local cobre a separação de contas, a persistência e a rejeição de entradas inválidas. A auditoria aponta dependências diretas entre a aplicação e a infraestrutura. A avaliação de segurança se limita aos casos observados no ambiente local." if not st else "Em RNF09, o percentil 95 representa o tempo em que 95% das requisições terminam. Registrar hardware, versões e limites do Docker antes da medição. Não há medição de carga documentada. A restauração de backup e a matriz completa de acessibilidade aguardam verificação.")
for st in [0,10]:
 if not st:new(5)
 else:more("5. Regras de negócio  ·  continuação")
 label("IDENTIDADE, VALORES E PERÍODOS" if not st else "PLANEJAMENTO, CONSISTÊNCIA E RECUPERAÇÃO")
 table(["ID","Assunto","Regra"],[[f"RN{i+1:02}",rules[i][0],rules[i][1]] for i in range(st,st+10)],[18,33,117],10,5)
new(6)
para("A interface web usa a API do próprio projeto. As rotas financeiras exigem sessão válida. A aplicação deve consultar os dados persistidos após o login e guardar no navegador apenas preferências de aparência.")
sub("Dados de entrada")
tab("Objeto|Condições de validade","""Conta|Nome de 1 a 100 caracteres, e-mail válido de até 254 e senha de 15 a 128 no cadastro. Preservar espaços da senha.
Transação|Descrição de 1 a 200 caracteres, valor positivo, tipo, categoria, método e data civil.
Meta|Nome de 1 a 100 caracteres, alvo positivo, valor atual não negativo e emoji opcional de até 32 caracteres. O valor atual omitido começa em zero.
Evento|Título de 1 a 150 caracteres, tipo, data, valor opcional não negativo e observação opcional de até 1.000 caracteres.""",[35,133])
sub("Fronteiras da aplicação")
tab("Contrato|Comportamento esperado","""IF01 • Navegador|Usar /api/v1, dados JSON, datas AAAA-MM-DD e valores monetários como textos decimais. Uma alteração parcial deve omitir os campos preservados.
IF02 • Dados|Persistir no PostgreSQL local com migrações versionadas. Identificador e titular permanecem sob controle do servidor.
IF03 • Câmbio|Consultar a AwesomeAPI para conversão. Diante de falha, mostrar indisponibilidade e conservar o acesso às funções financeiras.
IF04 • Importação|Operação local com prévia, autorização e conferência. Rejeitar o lote inteiro se houver inconsistência.""",[45,123],10,5)
note("Um corpo vazio de alteração ou um campo de controle indevido gera 422. Um identificador válido de recurso inexistente ou alheio gera 404. Valores nulos só são permitidos em campos opcionais.")
for st in range(0,24,6):
 if not st:new(7)
 else:more("7. Critérios de aceitação  ·  continuação")
 label(["CONTA, PRIVACIDADE E OPERAÇÕES","CALENDÁRIO, INDICADORES E ENTRADAS","FALHAS, PERSISTÊNCIA E CONTRATOS","EXPERIÊNCIA, REPRODUÇÃO E ENTREGA"][st//6])
 table(["Caso","Cenário de verificação","Resultado esperado"],[[i,clean(t),clean(a)] for i,t,a in ta[st:st+6]],[20,68,80],10.5,6)
 sub("Alcance da validação existente")
 para(["A API foi exercitada com duas contas. test_owned_crud compara o conteúdo editado a uma nova consulta. A edição e a exclusão de metas pela interface ainda requerem um ciclo completo no navegador.","A paginação foi testada com 105 transações. O teste de precisão inclui saldo negativo. A cobertura de calendário, reclassificação visual e renderização de todos os campos ainda é parcial.","A auditoria comprovou recuperação de uma meta após recriar os serviços. Não demonstrou restauração de backup nem todos os fluxos no Swagger. A importação foi exercitada com dados fictícios.","A execução remota falhou na etapa de navegador. Não há registro de aprovação integral da navegação por teclado, da restauração, do ensaio em sala ou do teste de carga."][st//6])
links="""AuthService.register|test_registration_credentials_and_duplicate
AuthService.login|test_login_messages_and_validation_redaction
src/auth.js e AuthService.logout|test_logout_revokes_all_tokens
OwnedRepository.query|test_owned_crud
Transaction e FinanceService|test_owned_crud
OwnedRepository.page|test_pagination_filters_and_catalog
Goal e FinanceService|test_owned_crud
CalendarEvent e FinanceService|test_owned_crud
src/script.js|smoke_browser.py • criação de evento
domain/rules.py|test_pagination_filters_and_catalog
finance.py • summary|test_summary_precision_periods_and_mutations
finance.py • summary|test_summary_precision_periods_and_mutations
api/schemas.py e errors.py|test_patch_validation_and_boundaries
src/api.js e compose.yaml|Auditoria • leitura após recriação
src/finance.js|tests/test_fintrack.py • test_converter
src/script.js|scripts/smoke_browser.py • largura móvel
application/importing.py|test_import_dry_run_atomic_and_idempotent
main.py e routes.py|test_openapi_and_health
security.py e auth.py|test_invalid_tokens e test_login_rate_limit
repositories.py|test_owned_crud e smoke_browser.py
models.py e Alembic|test_migration_matches_models
api/errors.py|test_unexpected_error_redacted
backend/tests e tests|E38–44 • suítes e verificações
domain e application|E40 • Ruff e auditoria de camadas
compose.yaml|E14–16 e auditoria • reinício
src/index.html|Teclado pendente
finance.py|Sem medição registrada
src/finance.js|test_converter • consulta simulada
ci.yml e README.md|E11–13 • falha remota. Restauração pendente
docs/projeto-final|Entrega e apresentação pendentes""".splitlines()
for st,en in [(0,9),(9,18),(18,30)]:
 if not st:new(8)
 else:more("8. Matriz de rastreabilidade  ·  continuação")
 label(["RF01–RF09   /   ACESSO E REGISTROS","RF10–RF18   /   INFORMAÇÕES E SERVIÇOS","RNF01–RNF12   /   QUALIDADE E ENTREGA"][st//9])
 data=[]
 for k in range(st,en):
  i,t,r,a,p=(rf+nf)[k]
  m,v=links[k].split('|')
  data.append([i,r.replace('; ', ' • '),m,a.split(';')[0]+" · "+v.replace('_','_\u200b')])
 table(["Origem","Negócio e regras","Implementação","Aceite e verificação relacionada"],data,[20,46,42,60],9.5,4.5)
 note("Os caminhos abreviados da API partem de backend/app/. Os testes com prefixo test_ estão em backend/tests/test_api.py, test_integrity.py ou test_import.py, salvo indicação de outra suíte. As referências TA identificam critérios da ERS, sem equivalência automática com aprovação.")
 if st==0:para("Leitura da matriz — RF05 atende RB03. A criação e a edição seguem as regras de valor, tipo e integridade. TA05 avalia a sequência financeira e TA11 examina os limites de entrada. O teste HTTP cobre parte desse conjunto.")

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

