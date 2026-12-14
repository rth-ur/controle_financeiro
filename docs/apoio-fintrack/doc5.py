filename="05_Documento_Evidencias_FinTrack"
subject="Documento de evidências"
subtitle="Planejamento, execução e validação da solução"
banner="EVIDÊNCIAS DO PROJETO"
sections=["Introdução e requisitos","Planejamento e atividades","Evolução do projeto","Arquitetura e tecnologias","Modelagem do banco de dados","Implementação da API REST","Identidade e segurança","Demonstração dos fluxos CRUD","Painel e distribuição","Documentação Swagger","Validação e tratamento de erros","Docker e persistência","Testes automatizados","Qualidade do código e integração contínua","Problemas e soluções","Matriz de conformidade","Resultados, limitações e conclusão","Referências e guia de verificação"]
numbers=[3,4,5,6,7,8,9,10,14,15,16,17,18,19,20,21,23,24]
intro="Este relatório reúne a coleta de 13/12/2026, a auditoria do projeto e a verificação complementar de metas e eventos. As figuras do navegador usam contas fictícias. Os desenhos técnicos e as capturas de saídas textuais estão identificados nas legendas."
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

import hashlib,json
from decimal import Decimal
ev=base/'evidencias'
idx=(ev/'INDICE_EVIDENCIAS.md').read_text(encoding='utf8')
assets={}
for code,file,h in re.findall(r'^E(\d+) \| \[([^\]]+)\].*?([a-f0-9]{64})',idx,re.M):
 f=ev/file;assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 assets[int(code)]=f
assert len(assets)==53
for f in sorted(base.glob('0[1-4]*.pdf')):
 with pdf.open(f) as prev:
  assert len(prev)>8
  for pg in prev:pg.get_text()
for f in list((base.parent/'requisitos_professor').glob('*.txt'))+list(base.glob('*.md'))+list(ev.glob('*.md')):
 assert f.read_text(encoding='utf-8-sig').strip()
items=json.loads(assets[2].read_text(encoding='utf8').splitlines()[-1])['items']
assert sum(Decimal(t['value'])*(1 if t['type']=='receita' else -1) for t in items)==3670
pics=0
count=0
def fig(name,caption,req,*images):
 global pics,count
 count+=1
 text(f"Figura {count:02}   ·   "+name,11.5,True,green,5,4)
 p=doc.add_paragraph();fmt(p,0,0,12);p.paragraph_format.line_spacing=1;p.alignment=1
 html='<div style="display:flex;align-items:flex-end;justify-content:center;gap:3mm">'
 ids=[]
 for j,(n,w,*area) in enumerate(images):
  pics+=1
  if isinstance(n,int):
   f=assets[n];ids.append(f'E{n:02}')
  else:f=tmp/(n+'.png')
  W,H=Image.open(f).size
  l,t,r,b=area[0] if area else (0,0,W,H)
  assert 0<=l<r<=W and 0<=t<b<=H,n
  h=w*(b-t)/(r-l)
  if j:run(p,'  ',10)
  sh=p.add_run().add_picture(str(f),width=Mm(w),height=Mm(h))
  sh._inline.docPr.set("descr",name+' • '+caption)
  if area:
   fill=sh._inline.xpath('.//pic:blipFill')[0]
   rect=OxmlElement("a:srcRect")
   for a,v in zip("ltrb",[l/W,t/H,1-r/W,1-b/H]):rect.set(a,str(round(v*100000)))
   fill.insert(1,rect)
  html+=f'<div style="width:{w}mm;height:{h}mm;overflow:hidden;position:relative;outline:0.4pt solid #e3e5de"><img src="{f.resolve().as_uri()}" style="position:absolute;left:{-l*w/(r-l)}mm;top:{-t*w/(r-l)}mm;width:{W*w/(r-l)}mm;height:{H*w/(r-l)}mm"></div>'
 add(html+'</div>')
 text((' e '.join(ids)+'   •   ' if ids else '')+req+'   |   '+caption,9.5,False,muted,5,7)
def matrix(txt):
 tab("Critério|Implementação ou entrega|Prova e seção|Situação",txt,[39,66,34,29],9.5,5)
new(1)
para("O FinTrack é uma aplicação de controle financeiro pessoal desenvolvida para a disciplina de Backend do curso de Engenharia de Software do CEUB. Este relatório acompanha o caminho de uma movimentação desde o formulário até a nova consulta ao banco e compara os resultados com as exigências do professor Daniel Lim-Apo.")
sub("Problema e objetivo da validação")
para("Na versão inicial, o usuário dependia de registros distribuídos entre o navegador e um serviço remoto. A equipe precisava demonstrar que um titular consegue recuperar seus próprios dados e explicar o saldo sem confundir despesas realizadas com compromissos futuros.")
para("A verificação usa três perguntas. O saldo corresponde aos lançamentos? Outro usuário consegue consultar esses registros? As informações confirmadas sobrevivem à recriação dos serviços com o mesmo volume?")
sub("Do enunciado à prova")
tab("Origem|Decisão do projeto|Onde conferir","""Requisito 1|Documentar necessidades, regras, interessados e critérios mensuráveis do negócio.|BRD em PDF e seção 16.
Requisito 2|Implementar login, API REST, CRUD, tratamento de falhas, banco em Docker, ORM e testes.|Seções 4 a 14.
ERS e BRD|Manter proprietário, valores e datas consistentes. Separar planejamento e movimentações.|RF04–RF14 e RN04–RN16.
Planejamento|Relacionar entregas, dependências e atividades comprovadas.|Seções 2, 3 e 15.""",[37,86,45],10,6)
sub("Critério de leitura")
para("As imagens de formulários registram a intenção do usuário. O histórico HTTP mostra a resposta do servidor. Uma consulta posterior confirma o estado observado. A matriz indica os limites de cada prova e preserva as pendências do trabalho.")
new(2)
para("A proposta de 12/12 organiza o trabalho de backend em cinco ciclos. A auditoria inicial A00 antecede o plano. As estimativas não foram convertidas em datas ou horas trabalhadas.")
fig("Cronograma relativo das entregas","Desenho do documento 04, com base em PLANEJAMENTO.md. As colunas indicam sequência e não equivalem a semanas.","PLN-01",("plan",157))
tab("Atividades|Papel previsto|Produto ou condição de término","""A01–A02|Análise e arquitetura|Confirmar regras, contratos e diagramas.
A03–A05|Backend, dados e infraestrutura|Iniciar banco, verificar identidade e isolamento.
A06–A07|Backend e frontend|Integrar os três recursos à interface.
A08–A10|Dados e qualidade|Conferir importação, regressão e ambiente.
A11–A12|Documentação e equipe|Revisar evidências, ensaiar e apresentar.""",[33,53,82],10,5)
sub("Responsabilidades e esforço")
para("Wendel, Arthur e Wadson são os integrantes confirmados. Não há registros de atribuições individuais ou datas de trabalho por integrante. A tabela descreve os papéis previstos e não comprova a divisão exigida pelo professor.")
note("A soma das estimativas de A01 a A12 é de 94 a 154 horas-pessoa. O plano original informa 104 a 174. A diferença está registrada no documento 04, seção 3. Não existe medição de esforço realizado.")
new(3)
para("O histórico situa as mudanças no repositório. Os primeiros registros antecedem a proposta formal de dezembro e não foram tratados como execução dos ciclos planejados.")
fig("Revisões que antecederam a entrega","Recorte do histórico Git exibido no navegador. Os hashes identificam os registros de implementação, ajustes de apresentação e configuração do Docker.","REP-01",(30,150,(0,0,630,176)))
fig("Revisão do planejamento após a especificação","Recorte do arquivo de diferenças aberto no Chrome. A01 avançou para minuta. A revisão ainda registrava diagramas pendentes. E32 identifica os documentos alterados.","PLN-01",(33,163,(0,0,1380,191)))
tab("Registro|Mudança documentada","""12/04 • b42cfe5|Primeira versão funcional com persistência local.
17/05 • bf8392e|Integração da consulta de câmbio.
14/06 • 2397918|Persistência de transações com Supabase na versão anterior.
28–29/11 • 4f27df9 e 52bf5d6|Correção do carregamento do módulo financeiro no pytest e configuração Docker.
12/12 • cc71641 e eaba0af|Backend, contratos, importação, Swagger local e revisão documental.
13/12 • coleta local|Provas de execução e auditoria. A conta complementar permitiu completar o registro visual dos CRUDs.""",[54,114],10,5)
note("Fontes   •   E30–34, git log e REGISTRO_EXECUCAO.md. Todas as datas desta tabela são de 2026. A data de uma revisão não determina a duração da atividade.")
new(4)
fig("Arquitetura da execução local","Diagrama do documento 03. As setas indicam chamadas e acesso ao banco. O navegador usa o Nginx como ponto de entrada. A consulta à AwesomeAPI serve apenas ao câmbio.","ARC-01",("arch",161))
tab("Componente|Responsabilidade observada","""HTML, CSS e JavaScript|Os formulários enviam dados pelo cliente HTTP. O painel e os gráficos mostram o resumo do titular.
FastAPI e Pydantic|A API em Python valida a entrada, resolve a identidade e publica os contratos OpenAPI.
SQLAlchemy e Alembic|O ORM mapeia objetos e executa consultas. A migração versionada prepara o esquema.
PostgreSQL e Compose|O banco conserva os registros em volume. O serviço de migração termina antes da inicialização da API.""",[53,115],10.5,6)
sub("Correspondência com o código")
para("A estrutura E04–05 separa rotas, serviços de aplicação, domínio e infraestrutura. FinanceService instancia OwnedRepository e o cálculo do resumo usa SQLAlchemy diretamente. Essa dependência concreta limita a aderência à arquitetura limpa, apesar da divisão em módulos.")
new(5)
fig("Relações de titularidade","Diagrama do documento 03 confrontado com E08. Cada titular pode ter vários lançamentos, metas, eventos e lotes. A tabela de limitação de login usa chave própria.","DB-02",("der",155))
fig("Revisão aplicada e chaves estrangeiras","Extrato da consulta psql registrado em E10 e exibido no Chrome. A revisão 0001 está presente. As quatro referências a users usam ON DELETE RESTRICT.","DB-01 e DB-02",(9,155,(0,0,754,202)))
para("O PostgreSQL impede a remoção de um titular com registros dependentes. Essa condição evita referências órfãs. A privacidade da leitura depende também da filtragem por usuário na aplicação, verificada separadamente na seção 7.")
note("O esquema E08 registra valores NUMERIC(14,2) e datas civis. A revisão não cria um cadastro editável de categorias. O catálogo fixo corresponde a RF10.")
new(6)
para("As rotas de /api/v1 retornam dados em JSON. O recorte abaixo acompanha a conta da coleta original. O histórico E06 liga as alterações feitas na interface às respostas do servidor.")
tab("Requisição|HTTP|Efeito comprovado","""POST /auth/register|201|Conta fictícia criada.
POST /auth/login|200|Sessão iniciada.
POST /transactions|201|Quatro criações, incluindo um item temporário.
PATCH /transactions/{id}|200|Registro de Mercado atualizado.
DELETE /transactions/{id}|204|Remoção do lançamento temporário.
GET /transactions|200|A leitura autorizada devolveu três itens.""",[63,19,86],10,5)
fig("Consulta autorizada de transações","Trecho da resposta JSON no navegador. O arquivo E02 fornece os campos em formato textual. O total retornado é três. A tabela reproduz os campos principais da resposta.","RF05, RF14",(1,164,(0,0,1440,163)))
table(["Campos de E02","Tipo","Categoria","Valor em reais"],[[a["description"],a["type"],a["category"],a["value"].replace(".",",")] for a in items],[55,33,45,35],10,4)
sub("Conferência por identificador")
para("O identificador que começa por 4818fb3a aparece tanto no PATCH de E06 quanto na despesa Mercado em E02. Seu valor final é R$ 410,00. O identificador iniciado por 7499954b aparece no DELETE e está ausente da lista final.")
para("A consulta retornou total 3, limite 20 e deslocamento zero. Como todos os itens cabiam nessa página, a ausência do lançamento excluído pode ser verificada sem consultar outra página.")
note("Os mesmos métodos de criação, listagem, detalhe, edição e exclusão se aplicam a goals e events. Os testes de detalhe e acesso por outra conta estão em backend/tests/test_api.py.")
new(7)
para("As telas de entrada e cadastro antecedem o acesso aos dados financeiros. O teste usou um perfil fictício, criado pelo roteiro E35, sem conta pessoal ou credenciais impressas no relatório.")
fig("Entrada e cadastro de uma conta","À esquerda, o formulário de login. À direita, o cadastro inclui o nome. E06 registra criação com 201 e entrada com 200. As figuras foram obtidas antes do preenchimento.","RF01 e RF02",(17,70,(480,230,960,770)),(18,70,(480,230,960,770)))
sub("Proteção e isolamento")
tab("Verificação|Prova e resultado","""Armazenamento|test_registration_credentials_and_duplicate verifica dois hashes Argon2id distintos para a mesma senha sintética e valida ambos.
Sessão|test_logout_revokes_all_tokens verifica a invalidação de duas sessões após a saída. Recarregar a página exige nova entrada.
Propriedade|test_owned_crud verifica lista vazia para a outra conta e 404 ao tentar detalhar, alterar ou excluir um registro alheio nos três recursos.""",[39,129],10,5)
note("Fontes   •   backend/tests/test_api.py e E38–39. Os cenários exercitados são locais. Não há comprovação de implantação pública com HTTPS, auditoria completa de segurança ou autenticação em dois fatores.")
new(8)
para("O roteiro financeiro usou uma receita de serviços e despesas de mercado e transporte. Um lançamento temporário de R$ 35,00 serviu para demonstrar a exclusão sem perder um dos registros do exemplo.")
fig("Criação de receita e despesa","Os formulários mostram Serviços de design por R$ 4.200,00 e Mercado por R$ 385,00. A classificação distingue a origem da receita e o destino da despesa.","RF05 e RN06",(20,71,(445,205,995,795)),(21,71,(445,205,995,795)))
fig("Alteração de Mercado e confirmação de exclusão","O formulário à esquerda contém o novo valor de R$ 410,00. O diálogo à direita exige confirmação para excluir o item temporário. E06 confirma PATCH 200 e DELETE 204.","RF05 e RN16",(22,60,(445,205,995,795)),(23,85,(512,394,928,606)))
note("A despesa de transporte foi de R$ 120,00. O cálculo na página seguinte confronta o saldo esperado com a listagem, sem incluir o compromisso do calendário.")
more("8.1  Leitura e conciliação das transações")
fig("Lista após a alteração e a exclusão","Recorte superior da tela de transações. Restaram Transporte, Mercado e Serviços de design. A listagem informa três registros e apresenta os totais do período.","RF05 e RF06",(24,166,(245,0,1440,542)))
sub("Como o saldo chegou a R$ 3.670,00")
tab("Etapa|Variação|Saldo calculado","""Serviços de design|+ R$ 4.200,00|R$ 4.200,00
Mercado, valor inicial|− R$ 385,00|R$ 3.815,00
Transporte|− R$ 120,00|R$ 3.695,00
Inclusão temporária|− R$ 35,00|R$ 3.660,00
Mercado passa de R$ 385 a R$ 410|− R$ 25,00|R$ 3.635,00
Remoção do item temporário|+ R$ 35,00|R$ 3.670,00""",[76,44,48],10,5)
para("A tabela reconstrói os valores intermediários a partir do roteiro E35. A prova direta do resultado final está em E02, E24 e E27. O cálculo considera uma receita e duas despesas, com diferença de zero centavo entre o total reconstruído e o valor exibido.")

more("8.2  Metas financeiras")
para("O primeiro ensaio mostra uma reserva de emergência. A coleta complementar, em outra conta, usou uma meta de R$ 1.000,00. A separação permite conferir a atualização e a exclusão sem modificar o cenário financeiro original.")
fig("Edição da meta e progresso atualizado","Na Reserva didática, o valor atual passou de R$ 250,00 para R$ 350,00. A nova leitura mostra 35% do alvo de R$ 1.000,00. Restam R$ 650,00.","RF07 e RN10",(45,82,(470,300,970,700)),(46,67,(258,140,573,445)))
fig("Confirmação e lista de metas após a exclusão","O diálogo identifica o registro a remover. Depois da confirmação, a lista volta ao estado vazio e oferece a criação de uma meta.","RF07 e RN16",(47,77,(512,394,928,606)),(48,79,(610,170,1080,402)))
sub("Vínculo com as requisições")
para("E53 registra POST 201, PATCH 200 e DELETE 204. O identificador começa por 36d2a676 nas duas últimas operações. A meta original em E25, de R$ 3.500,00 para R$ 10.000,00, também exibe 35%, embora os valores e o titular sejam diferentes.")
more("8.3  Eventos do calendário")
para("Na conta inicial, o compromisso Internet foi registrado para 13 de dezembro por R$ 99,00. A segunda conta criou Internet didática com o mesmo valor e depois alterou a previsão para R$ 109,00.")
fig("Edição e atualização da saída prevista","O formulário mantém o tipo vencimento. O resumo da segunda conta passa a exibir um evento e saídas planejadas de R$ 109,00 após a alteração.","RF08 e RF09",(49,67,(480,206,960,794)),(50,81,(952,118,1435,537)))
fig("Exclusão do evento e consulta do mês","A confirmação nomeia Internet didática. Após excluir, o calendário informa que não há eventos no mês e as entradas e saídas planejadas voltam a zero.","RF08 e RN12",(51,76,(512,394,928,606)),(52,72,(952,118,1435,537)))
para("O identificador iniciado por 8cb5e1ba aparece no PATCH 200 e no DELETE 204 de E53. A nova leitura confirma a ausência do evento. A tela E26 preserva o exemplo da outra conta, sem alteração da previsão original de Internet para o mês.")
new(9)
fig("Indicadores do mês de dezembro","A conta da primeira coleta apresenta receita de R$ 4.200,00, despesas de R$ 530,00 e saldo de R$ 3.670,00. O compromisso de Internet não integra as despesas realizadas.","RF11 e RN07",(27,156,(248,0,1440,563)))
fig("Classificação das movimentações","À esquerda, a distribuição das despesas separa alimentação e transporte. À direita, todas as movimentações usam Pix. A classificação corresponde ao JSON de E02.","RF10, RF12 e RN09",(28,156,(248,0,1440,526)))
para("A taxa de poupança exibida é compatível com 100 × 3.670 ÷ 4.200, arredondada para 87,4%. As categorias somam R$ 530,00. O método de pagamento agrega receitas e despesas e, por isso, soma R$ 4.730,00.")
note("A análise usa o mês e os registros da primeira conta. O catálogo é fixo. Não foi demonstrado cadastro de categorias personalizadas.")
new(10)
fig("Catálogo de operações da API","A documentação local exibe o grupo de autenticação e as operações de transações. A auditoria contou 23 operações em 14 caminhos. O recorte mostra parte do contrato.","RF18",(7,147,(0,0,1440,935)))
fig("Estado de autorização no Swagger","O diálogo indica autorização Bearer. Os campos destacados foram ocultados durante a coleta para impedir a divulgação do token.","API-03",(3,85))
para("O caminho /docs apresenta a interface e /openapi.json fornece o contrato. O teste test_openapi_and_health verifica resumos, a declaração de segurança e a disponibilidade das páginas. As requisições das seções 6 e 11 foram feitas diretamente no navegador.")
note("A confirmação de autorização não demonstra a execução integral dos três CRUDs pelo botão de envio do Swagger. Essa sequência ainda não tem captura própria.")
new(11)
fig("Campos inválidos e recusa de entrada","O formulário de transação destaca descrição e valor inválidos. Na tela de entrada, a tentativa com conta fictícia inexistente produz mensagem de credenciais inválidas. E06 registra o login com 401.","RF02, RF13",(19,78,(445,205,995,795)),(29,72,(480,230,960,770)))
fig("Resposta a uma consulta sem autorização","Trecho real da resposta 401. E37 conserva o corpo completo com código unauthorized, mensagem e identificador da requisição. A mensagem é “Autenticação inválida ou expirada.” Nenhuma transação é exibida.","RF04 e RNF04",(36,164,(0,0,1070,90)))
tab("Cenário|Comportamento e fonte","""Credencial inválida|test_login_messages_and_validation_redaction compara as mensagens de recusa para evitar revelar a existência da conta.
Entrada rejeitada|test_money_rejects_invalid_without_writing confirma 422 e ausência de gravação para valores inválidos.
Exceção inesperada|test_unexpected_error_redacted simula falha interna. A resposta 500 inclui request_id e não expõe a consulta interna.
Persistência indisponível|scripts/smoke_browser.py simula 503 e verifica a conservação do formulário. Não se trata de uma queda real do PostgreSQL.""",[45,123],10,5)
new(12)
para("A tentativa inicial de iniciar o serviço web encontrou a porta 8080 ocupada. E16 mostra a API e o banco saudáveis, a migração encerrada com código zero e a web ainda no estado Created. A coleta prosseguiu com uma instância web na porta 18080.")
fig("Serviços da demonstração em execução","Recorte do resultado de docker ps aberto no Chrome. O banco, a API e a web aparecem saudáveis. A publicação 127.0.0.1:18080 está associada à web. E15 contém a saída textual.","DB-01 e RNF07",(14,165,(0,0,940,151)))
sub("Verificação em outro projeto Compose")
tab("Etapa da auditoria|Resultado registrado","""Inicialização|O projeto temporário ftauditcb1027aa publicou a web na porta 18139. A API e o banco ficaram saudáveis. Alembic indicou 0001.
Gravação|Uma conta sintética criou a meta Reserva com alvo de R$ 900,00 e valor atual de R$ 75,00.
Recriação|A auditoria recriou os serviços com o mesmo volume e efetuou novo login.
Leitura|A consulta pelo identificador original recuperou a mesma meta e o valor atual de R$ 75,00.""",[48,120],10.5,6)
sub("O que a verificação comprova")
para("A leitura posterior comprova a conservação de uma meta quando o volume é mantido. A auditoria registra esse procedimento em texto. E14 mostra o ambiente da coleta, não a recriação posterior. A restauração a partir de um backup ainda precisa ser verificada.")
note("Fontes   •   compose.yaml, E14–16, AUDITORIA_FINAL.md e documento 03, seção 10. O endereço padrão do README continua na porta 8080.")
new(13)
fig("Resultado da suíte do backend","Recorte do relatório local exibido no Chrome. E39 registra 35 casos aprovados em 17,99 segundos e um aviso de depreciação do TestClient. O tempo pertence à coleta original.","TST-01",(38,164,(0,0,1380,157)))
fig("Testes Node e cobertura do módulo financeiro","A saída E42 registra 12 aprovações, nenhuma falha e 97,83% das linhas de finance.js cobertas. A linha 45 aparece fora da cobertura. O percentual não se aplica ao backend.","TST-02",(41,116,(0,145,575,568)))
tab("Conjunto|Aprovações|Abrangência observada","""Backend|35|Autenticação, titularidade, operações, importação e integridade em PostgreSQL.
Python legado|16|Cálculos, preferências e conversão de moedas. Resultado registrado em E43.
Node|12|Cálculo em centavos, validação e respostas simuladas do adaptador.""",[39,30,99],10,5)
para("As três suítes somam 63 execuções aprovadas, incluindo parametrizações. Somente no backend há mais de cinco casos distintos. O total não representa 63 requisitos ou uma taxa de cobertura global.")
new(14)
para("A organização em backend/app separa API, serviços, domínio e persistência. A fábrica resource_routes reduz a repetição dos três CRUDs. No frontend, o arquivo src/script.js ainda concentra estado e manipulação da interface.")
tab("Controle local|O que foi verificado","""Ruff • E40|A análise de backend e scripts retornou All checks passed!
Sintaxe • E44|O comando npm run check invocou a verificação de finance.js, script.js, api.js e auth.js.
Revisão de testes|test_owned_crud passou a comparar a resposta da edição com uma nova leitura dos campos alterados.""",[45,123],10,5)
fig("Resultado da integração contínua","Recorte da listagem de jobs do GitHub Actions exibida no navegador. O passo de integração no navegador falhou após os testes PostgreSQL. Compose e publicação não foram executados.","RNF11",(11,123,(0,292,805,746)))
para("A execução 49029069195 corresponde ao push de 12/12/2026 para o commit 00dab67. A validação geral terminou com sucesso. A falha do job de backend impede classificar o pipeline como aprovado. O extrato não informa a causa da falha no navegador.")
note("Fontes   •   E11–13 e .github/workflows/ci.yml. O GitHub Pages hospeda arquivos estáticos e não substitui a execução da API.")
new(15)
para("As decisões abaixo separam correções do produto, ajustes no roteiro de evidências e limitações de ambiente. Essa distinção permite repetir o ensaio sem atribuir ao código problemas que ocorreram na preparação.")
tab("Problema observado|Resposta adotada|Como conferir","""Porta ocupada|A web da coleta foi publicada em 18080. A auditoria usou 18139 em projeto separado.|E14–16 e seção 12.
Transporte classificado como moradia|O seed passou a selecionar a categoria pelo valor. A coleta final usou outra conta fictícia.|E02 e E35 mostram transporte.
Teste de edição incompleto|O teste passou a verificar o conteúdo do PATCH e consultar o registro novamente nos três recursos.|backend/tests/test_api.py, test_owned_crud.
Controles de segurança sem efeito|A indicação de segundo fator ativo foi retirada e a duração padrão de 15 minutos foi esclarecida.|src/index.html e auditoria local.
Repetição de testes interrompida|A limpeza antecipada atingiu o banco temporário. A repetição foi descartada e uma nova rodada isolada foi concluída.|AUDITORIA_FINAL.md, resultado dos testes.
Faltavam imagens de edição e exclusão de metas e eventos|A coleta complementar criou uma conta de demonstração e registrou os dois ciclos, incluindo a leitura final.|E45–53 e seções 8.2 e 8.3.
Integração remota interrompida|A falha foi mantida no relatório. A causa depende da análise do log detalhado do job.|E11–13. Pendência aberta.""",[46,76,46],10,6)
sub("Controle de versões")
para("As capturas originais antecedem parte das correções de texto. Os registros da auditoria e da rodada complementar são apresentados separadamente. Os 44 arquivos originais permanecem íntegros em relação ao índice.")

new(16)
para("O Requisito1.txt define o conteúdo do BRD. O Requisito2.txt reúne as obrigações do projeto. A matriz considera os documentos já produzidos e distingue existência do artefato, comprovação prática e aceite do professor.")
matrix("""Introdução e objetivo|O BRD caracteriza o FinTrack e delimita o uso do documento.|01 §§1–2 e §1|Atendido
Escopo e problema|Controle individual e separação de registros e compromissos.|01 §§3–4 e §1|Atendido
Objetivos de negócio|OB01–OB06 ligados aos critérios de sucesso.|01 §5 e §1|Atendido
Stakeholders|Papéis, interesses e responsabilidades previstos.|01 §6 e §2|Atendido
Necessidades e regras|RB01–RB10 e RN01–RN20, incluindo propriedade e cálculos.|01 §§7–8 e §9|Atendido
Fluxos recomendados|Quatro fluxos ilustrados no BRD, incluindo a importação autorizada.|01 §9 e §8|Incluído
Critérios de sucesso|CS01–CS08 com condições verificáveis de aceite.|01 §10 e §17|Atendido
BRD em PDF|01_BRD_FinTrack.pdf disponível localmente.|§18|Atendido
ERS/SRS|18 RF, 12 RNF, 24 cenários e matriz com regras e testes.|02 §§3–8 e §1|Atendido
Plano e cronograma|A00–A12 e cinco ciclos relativos, sem durações de calendário confirmadas.|04 §§2–4 e §2|Parcial
Divisão de tarefas|Há papéis previstos, sem distribuição individual documentada.|04 §5 e §2|Não atendido
Diagramas|Casos de uso, classes, ER, sequência e arquitetura confrontados com o código.|03 §§2–5 e 7, §§4–5|Atendido""")
note("Os números 01, 02, 03 e 04 identificam documentos da série. Um número precedido apenas de § indica seção deste relatório. A inclusão do fluxo opcional não cria obrigação adicional.")
more("16.1  Implementação e entrega")
matrix("""Tema e linguagem|Finanças pessoais em Python com FastAPI. O enunciado permite a escolha.|§§1 e 4|Atendido
API REST|Rotas versionadas e métodos de consulta e alteração.|E02, E06, §6|Atendido
Tela e lógica de login|Cadastro, entrada e recusa de credenciais inválidas.|E17–18, E29, §§7 e 11|Atendido
Autenticação e credenciais|Argon2id, sessão revogável e verificações de titularidade em testes locais.|E38–39, §7|Atendido
CRUD principal|Transações, metas e eventos com leitura, criação, edição e exclusão.|E06, E20–26, E45–53, §8|Atendido
Swagger online|Interface interativa e autorização no servidor local.|E03, E07, §10|Atendido
Erros e exceções|Validação, resposta 401 e falhas simuladas em testes.|E19, E36–39, §11|Atendido
Cinco testes ou mais|35 execuções no backend, incluindo mais de cinco cenários distintos.|E38–43, §13|Atendido
Banco em Docker|PostgreSQL, revisão 0001 e leitura após recriação.|E08–16, §§5 e 12|Atendido
ORM|Entidades SQLAlchemy e verificação de migração.|E05, E08, §5|Atendido
Arquitetura e módulos|Separação por camadas com dependências concretas da infraestrutura.|E04–05, §4|Parcial
Clean Code|Ruff aprovado. Estado global e eventos no HTML exigem revisão.|E40, E44, §14|Parcial
README e guia|Configuração, execução e testes descritos.|README, §12|Atendido
Análise e tecnologias|Requisitos, arquitetura e decisões explicados.|02, 03 e §4|Atendido
GitHub e código final|Repositório existente. Acesso e versão final do grupo a confirmar.|E13, E30–31, §3|Parcial
Documento de evidências|Relatório ilustrado com planejamento, execução e limitações explícitas.|§§1–18|Produzido
Apresentação em sala|Ensaio técnico documentado. Sem registro da apresentação à turma.|§17|Não verificada""".replace("E08–16","E09, E14–16"))
new(17)
sub("Resultados demonstrados")
tab("Pergunta inicial|Resultado|Referência","""O saldo é explicável?|Uma receita de R$ 4.200,00 e duas despesas de R$ 410,00 e R$ 120,00 produzem R$ 3.670,00. O painel coincide com a consulta.|E02, E24 e E27
Os registros são privados?|Uma consulta anônima recebeu 401. Os testes com outro titular verificaram lista vazia e 404 para os três tipos de registro.|E36–39 e test_owned_crud
O volume preserva os dados?|A meta de R$ 75,00 manteve o mesmo identificador após a recriação auditada.|Auditoria final, verificação prática
A edição e a exclusão aparecem na tela?|A coleta adicional registrou a atualização e o estado vazio em metas e eventos. O histórico confirma os dois PATCH e DELETE.|E45–53""",[48,82,38],10,6)
sub("Provas que ainda faltam")
para("Antes de fechar o pacote, conferir o acesso à revisão final no GitHub. Se houver nova execução do pipeline, registrar o resultado e o hash correspondentes. A captura de autorização do Swagger pode ser complementada pela execução das operações diretamente nessa interface, sem expor o token.")
para("Não há registro de divisão individual de tarefas ou comprovação da apresentação em sala. Uma captura posterior não pode substituir um registro histórico inexistente. A restauração de backup, o teste de carga e a matriz completa de acessibilidade também continuam sem comprovação.")
sub("Conclusão")
para("A execução local demonstrou o controle financeiro por titular, a coerência do saldo e a integração dos três recursos com a API. O relatório amplia a prova disponível na auditoria de 13/12. A revisão final do repositório, a divisão de atividades e a apresentação permanecem abertas para fins de conformidade acadêmica.")
new(18)
para("Os arquivos da série e os registros da execução estão em docs/projeto-final/. O índice usa caminhos relativos à pasta evidencias/. O código de cada figura permite localizar a imagem original e a saída textual associada.")
tab("Fonte primária|Uso neste documento","""Requisito1.txt e Requisito2.txt|Enunciados em docs/requisitos_professor/. Conteúdo do BRD e critérios da disciplina.
01_BRD_FinTrack e 02_ERS_SRS_FinTrack|Necessidades, regras, especificação e aceitação. Conferir também REGRAS_NEGOCIO.md e RASTREABILIDADE.md.
03_Documentacao_Tecnica e 04_Planejamento_Projeto|Diagramas, decisões técnicas, ciclos e papéis. A proposta inicial consta em PLANEJAMENTO.md.
REGISTRO_EXECUCAO.md e AUDITORIA_FINAL.md|Histórico das verificações e limitações. A matriz anterior está em MATRIZ_REQUISITOS.md.
INDICE_EVIDENCIAS.md|Nome, data, contexto, resultado e SHA-256 dos 53 arquivos. A coleta E45–53 complementa a série E01–44.
MATERIAL_DOCUMENTO_EVIDENCIAS.md|Cenário original, operações, dados fictícios e roteiro de reprodução da primeira coleta.
Git e GitHub Actions|Histórico E30–31 e execução remota 49029069195. A revisão do código analisado parte de 00dab67.""",[69,99],10,6)
sub("Como conferir uma figura")
para("Localize o identificador no índice, abra o arquivo indicado e compare o resumo SHA-256 com o valor registrado. As figuras usam enquadramentos dos arquivos originais para ampliar campos e resultados. As telas de comandos são capturas no Chrome dos extratos locais. Os diagramas são reproduções do material técnico.")
note("Repositório   •   https://github.com/rth-ur/controle_financeiro")
note("Pipeline   •   https://github.com/rth-ur/controle_financeiro/actions/runs/49029069195")
print('figuras',count)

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

