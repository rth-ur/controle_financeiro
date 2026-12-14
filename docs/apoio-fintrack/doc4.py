filename="04_Planejamento_Projeto"
subject="Planejamento do projeto"
subtitle="Escopo, cronogramas e evidências de execução"
banner="PLANEJAMENTO DO PROJETO"
sections=["Escopo do trabalho","Etapas e dependências","Cronograma planejado","Cronograma executado","Divisão de tarefas e responsáveis","Riscos e respostas","Alterações e evidências de execução","Critérios de conclusão"]
numbers=list(range(3,11))
intro="O plano de 12/12/2026 propõe cinco ciclos para a evolução do backend. A execução foi reconstruída a partir do Git, do registro de execução e da auditoria de 13/12. O grupo confirmou que não dispõe de divisão individual ou datas de trabalho confirmadas."
pics=1
codes=[("A",12)]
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
para("O trabalho organiza a evolução do FinTrack para uma aplicação de controle financeiro com acesso individual e persistência centralizada. A base existente já apresentava movimentações e conversão de moedas. A etapa de Backend concentrou a gestão dos dados, a autenticação e as regras de integridade em uma API própria.")
sub("Produtos e fronteiras")
tab("Frente|Resultado previsto|Referência","""Negócio|Definir problemas, objetivos, stakeholders, regras e critérios de sucesso.|BRD.md e RB01–RB10
Especificação|Descrever os requisitos, contratos, cenários de aceite e diagramas.|ERS_SRS.md e RASTREABILIDADE.md
Aplicação|Integrar login, transações, metas, calendário e indicadores por titular.|src/ e backend/app/
Operação|Iniciar banco e aplicação em ambiente local e demonstrar recuperação após reinício.|compose.yaml e README.md
Validação|Executar testes, conferir isolamento e produzir evidências com dados sintéticos.|backend/tests/, tests/ e evidencias/
Entrega|Revisar documentos, disponibilizar a versão final e apresentar a solução.|Requisito1.txt e Requisito2.txt""",[35,81,52],10,6)
sub("Limites de planejamento")
para("O grupo não registrou capacidade semanal, prazo individual ou horas efetivamente gastas. As datas do Git situam alterações no repositório. Elas não definem jornadas de trabalho. A apresentação em sala, a publicação final e o aceite do professor não têm confirmação nos registros analisados.")
note("A importação de dados reais continua condicionada à autorização do titular. O material de demonstração deve conter apenas exemplos fictícios.")
new(2)
para("A00 representa a auditoria inicial e a organização documental. O plano não atribuiu esforço retroativo a essa etapa. A tabela preserva as dependências e os intervalos de A01 a A12, em horas-pessoa.")
tasks=rows("PLANEJAMENTO","A")[:13]
assert [r[0] for r in tasks]==[f"A{i:02}" for i in range(13)]
est=[list(map(int,re.findall(r"\d+",r[3]))) for r in tasks[1:]]
assert [sum(col) for col in zip(*est)]==[94,154]
names=["Confirmar escopo, regras, equipe e prazo. Preparar BRD e ERS.","Definir contratos, modelo e quatro diagramas.","Organizar o ambiente, os módulos e a base de comparação.","Criar modelos, migrações, restrições e dados de teste.","Implementar contas, autenticação, autorização e testes.","Entregar três CRUDs, indicadores, erros e Swagger.","Integrar o login e as operações financeiras à interface.","Validar a importação e a compatibilidade financeira.","Executar integração, regressão e cenários de falha.","Validar automação, imagens e contingência sem rede.","Consolidar guia, documentos e evidências.","Ensaiar, conferir os critérios e realizar a entrega."]
table(["ID","Atividade planejada","Depende de","Estimativa"],[[r[0],t,r[2].replace(';','.'),r[3]] for r,t in zip(tasks[1:],names)],[17,83,41,27],10,5)
sub("Dependências transversais")
para("Os testes começam com A04 e se consolidam em A09. A documentação acompanha o trabalho desde A01, mas as figuras de execução dependem de fluxos reais. A carga de registros antigos exige origem e titular confirmados.")
note("Fonte   •   PLANEJAMENTO.md, tabela de atividades e dependências. A sequência representa o plano proposto e não estabelece as datas de realização.")
new(3)
para("A proposta agrupa as atividades em cinco janelas relativas. Cada coluna indica a ordem do ciclo. A largura das faixas não representa duração em dias ou semanas.")
canvas(695)
for j in range(5):tx(642+226*j,62,"Ciclo "+str(j+1),36,True,green)
for j,(t,r) in enumerate([("Especificação","A01–A02"),("Dados e identidade","A03–A05"),("Recursos e interface","A06–A07"),("Validação e operação","A08–A10"),("Entrega e ensaio","A11–A12")]):
 y=125+110*j
 tx(260,y+40,t,35,True)
 for k in range(5):
  x=535+226*k
  d.rounded_rectangle((x,y,x+211,y+82),10,fill="#166534" if j==k else "#E6E8E3")
  if k==j:tx(x+106,y+40,r,32,True,"FFFFFF")
draw("plan","Figura 1   •   Cronograma relativo do plano de 12/12/2026. A00 antecede os ciclos. A distribuição em faixas não constitui um registro de execução.")
table(["Marco","Condição prevista","Esforço estimado"],[[f"M{i}",t,f"{sum(x[0] for x in est[a:b])}–{sum(x[1] for x in est[a:b])} h"] for i,(a,b,t) in enumerate([(0,2,"Documentos e contratos revisados."),(2,5,"Banco reproduzível e isolamento testado."),(5,7,"Três recursos integrados à interface."),(7,10,"Dados, regressão, CI e Compose validados."),(10,12,"Documentação e ensaio concluídos.")],1)],[25,101,42],10,5)
sub("Conferência da estimativa")
para("O texto original informa 104–174 horas-pessoa. A soma dos mínimos e máximos de A01 a A12 resulta em 94–154 horas-pessoa. A diferença é de 10 horas no mínimo e 20 no máximo. A tabela usa a soma das linhas sem reserva adicional. Não há medição de esforço realizado.")
new(4)
para("A cronologia inclui apenas datas de registros verificáveis. Os fatos de abril a novembro pertencem à evolução anterior ao plano de dezembro. Não é possível associar retroativamente cada ciclo a uma data de início ou fim.")
tab("Data em 2026|Registro|Fato observável","""12 de abril|b42cfe5|Primeira versão funcional com persistência local, conforme o histórico.
17 de maio|bf8392e|Registro da integração de cotações com a AwesomeAPI.
14 de junho|2397918|Integração do Supabase para persistência de transações na versão anterior.
4 de novembro|7fbe65f e 075c4d6|Registros de testes e ajuste da publicação e dos artefatos.
28 e 29 de novembro|4f27df9 e 52bf5d6|Correção do carregamento do módulo financeiro no pytest e configuração Docker.
12 de dezembro|cc71641|Inclusão de módulos de backend, rotas, configuração e primeiras versões dos documentos.
12 de dezembro|eaba0af|Revisão do workflow, contratos, importação, recursos locais de documentação e registros de planejamento.
12 de dezembro|00dab67 e E11–13|Execução remota 49029069195. A integração de navegador falhou. Compose e deploy foram pulados.
13 de dezembro|E01–44 e auditoria|Coleta de evidências, execução Docker, testes e recuperação de uma meta após recriar os serviços.""",[35,40,93],10,6)
sub("Limite da comparação")
para("O histórico permite verificar a sequência das revisões. Sem datas previstas para as entregas de cada ciclo, não há base para calcular atraso, antecipação, produtividade ou desvio de horas.")
note("Fontes   •   git log, alterações de cc71641 e eaba0af, E30–34 e AUDITORIA_FINAL.md.")
new(5)
para("Wendel, Arthur e Wadson são os integrantes confirmados do grupo. O grupo informou que não possui distribuição individual documentada. Os papéis da tabela reproduzem a divisão funcional prevista no plano e podem se sobrepor.")
tab("Papel previsto|Atividades|Resultado pelo qual o papel responde","""Análise e documentação|A01 e A11|Organizar BRD, ERS, regras, matriz e relatório ilustrado. Conferir a coerência das versões.
Arquitetura e backend|A02, A03 e A06|Definir contratos e diagramas, estruturar a aplicação e manter as operações REST.
Dados e segurança|A04, A05 e A08|Preparar esquema, migrações, identidade, autorização e recuperação de dados.
Frontend|A07 e A08|Integrar a API, preservar formulários e apresentar corretamente valores e falhas.
Infraestrutura e qualidade|A03, A09 e A10|Reproduzir o ambiente, executar testes, conferir a automação e preparar a contingência.
Equipe e apresentação|A11 e A12|Conferir os entregáveis, preparar exemplos fictícios e ensaiar a demonstração.""",[48,32,88],10.5,6)
sub("Vínculo individual")
tab("Integrante|Atribuição comprovada|Período de trabalho","""Wendel|Sem registro individual|Não documentado
Arthur|Sem registro individual|Não documentado
Wadson|Sem registro individual|Não documentado""",[37,69,62],10,5)
note("A autoria de um commit isolado não determina a responsabilidade por uma frente inteira. O professor exige evidências da divisão de tarefas. Esta lacuna permanece explícita e impede declarar esse critério concluído.")
new(6)
para("O registro inicial de riscos descreve a situação anterior à implementação. A tabela atualiza uma seleção dos itens com as provas posteriores e conserva seus identificadores para consulta em RISCOS_E_DECISOES.md.")
tab("ID|Risco|Resposta e verificação restante","""R01|Mistura de registros entre contas|A API filtra por titular. Os testes verificam duas contas e os três recursos. Preservar essa verificação a cada mudança.
R03|Perda de metas ou eventos|A auditoria recuperou uma meta após recriação dos serviços. Completar os fluxos visuais de edição e exclusão.
R04|Importação sem origem ou com identificadores repetidos|Exigir prévia e autorização. A suíte verificou lotes sintéticos. Não usar dados pessoais na apresentação.
R05|Divergência de valores ou datas|Usar valores decimais e conferir períodos. Repetir casos de virada de mês no calendário.
R06|Ambiente indisponível|O Compose funcionou em porta alternativa. Verificar disponibilidade da porta e imagens na máquina da sala.
R07|Serviço externo indisponível|Preparar os recursos locais. Se o câmbio falhar, continuar a demonstração pelo controle financeiro.
R12|Duplicação ou perda na recuperação|Conferir o lote antes e depois da carga. A restauração de backup permanece sem prova integral.
R13|Prazo desconhecido|Priorizar os requisitos essenciais. Sem capacidade e prazo confirmados, evitar promessas de duração.
R15|Totais dependentes da página|O teste com 105 registros conferiu a paginação e o agregado. Preservar esse cenário na regressão.
R16|Acesso incompleto por teclado|Completar TA19 em ambos os temas e nas três larguras da ERS.""",[17,50,101],10,5)
note("Risco adicional observado na execução   •   a falha no navegador da CI exige consultar o primeiro erro do job. O extrato disponível não permite atribuir a causa.")
new(7)
para("A comparação entre o planejamento, o histórico e a auditoria permite distinguir alterações de escopo, correções na validação e adaptações temporárias do ambiente.")
tab("Situação anterior|Alteração documentada|Prova","""Dados financeiros distribuídos|A API passou a centralizar transações, metas e eventos por titular. O Supabase pertence ao histórico da aplicação.|README.md, E05–10
Requisitos ainda em elaboração|A01 avançou para minuta. O plano recebeu refinamentos baseados na ERS. Não há aceite formal registrado.|E32–34
Classes propostas na arquitetura|Os desenhos revisados refletem FinanceService e OwnedRepository, além das tabelas auxiliares do modelo real.|Auditoria e documento 03
Porta 8080 ocupada|A coleta usou a porta 18080. A auditoria empregou a porta 18139 em outra instância. A configuração padrão permaneceu em 8080.|E14–16 e auditoria
Categoria incorreta no primeiro ensaio|O seed passou a selecionar a categoria pelo valor. Uma segunda coleta mostrou Transporte classificado corretamente.|E02 e E35
Edição verificada apenas pela resposta em parte dos casos|A suíte passou a comparar os campos alterados com uma nova leitura nos três recursos.|test_owned_crud
Indicação visual de segundo fator ativo|A interface passou a indicar indisponibilidade e a informar o prazo padrão da sessão.|src/index.html""",[48,81,39],10,5)
sub("Validação registrada")
para("A rodada final passou em 35 casos do backend, 16 do Python legado e 12 do Node. Uma repetição intermediária sofreu interrupção durante a limpeza do banco temporário e foi descartada. A falha do navegador no GitHub Actions permanece separada desses resultados locais.")
note("Fontes   •   REGISTRO_EXECUCAO.md, AUDITORIA_FINAL.md, E11–13 e E38–44.")
new(8)
para("Os marcos abaixo são avaliados pela condição integral definida no plano. Uma prova técnica isolada pode confirmar uma atividade sem encerrar o ciclo inteiro.")
tab("Marco|Evidência disponível|Condição ainda aberta","""M1|BRD, ERS, matriz e contratos disponíveis. Os diagramas revisados acompanham o documento técnico.|Revisão do grupo e registro das responsabilidades e prazos que puderem ser confirmados.
M2|PostgreSQL em Docker, revisão 0001, autenticação, testes com dois titulares e leitura de meta após recriação.|Preservar as provas na revisão final. Não extrapolar a leitura da meta para uma restauração completa.
M3|Três ciclos de CRUD pela API. A interface mostra transações, metas e eventos.|Completar a edição e a exclusão de metas e eventos no navegador.
M4|Suítes locais aprovadas e ambiente Compose executado.|Investigar o navegador na CI e completar a verificação de recuperação e funcionamento sem rede.
M5|BRD, especificação, documentação técnica, planejamento e pacote de evidências organizados.|Concluir relatório profissional, conferir GitHub, ensaiar e apresentar em sala.""",[20,73,75],10.5,6)
sub("Ordem de fechamento proposta")
para("Primeiro, revisar a coerência dos documentos e registrar honestamente a ausência de atribuições individuais. Em seguida, concluir os cenários de demonstração e anexar suas provas. Por fim, verificar o acesso do professor à versão selecionada e realizar o ensaio em uma cópia de demonstração.")
note("O parecer de 15 critérios comprovados, sete parciais e um não atendido pertence à auditoria anterior à geração destes documentos. Esta edição não recalcula o parecer nem declara a entrega concluída.")
note("Referências   •   PLANEJAMENTO.md, AUDITORIA_FINAL.md, PENDENCIAS_FINAIS.md e CHECKLIST_ENTREGA.md.")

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

