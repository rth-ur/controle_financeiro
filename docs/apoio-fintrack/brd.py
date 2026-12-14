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
out=base/"01_BRD_FinTrack"
tmp=Path(".venv")
instit=sys.argv[1]
grupo=sys.argv[2]
ink="1A1714"; green="166534"; muted="514F49"; pale="EAF5EC"
doc=Document()
sec=doc.sections[0]
sec.page_height=Mm(297);sec.page_width=Mm(210)
sec.left_margin=sec.right_margin=Mm(21)
sec.top_margin=Mm(25);sec.bottom_margin=Mm(23)
sec.header_distance=sec.footer_distance=Mm(12)
doc.core_properties.title="FinTrack | Documento de Requisitos de Negócio"
doc.core_properties.author="FinTrack"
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
stripe(sec.header.paragraphs[0],"FinTrack    /    BACKEND","REQUISITOS DE NEGÓCIO     •     BRD")
foot=sec.footer.paragraphs[0]
stripe(foot,"ENGENHARIA DE SOFTWARE","VERSÃO 0.2      /      ")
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
page()
text(instit,19,True,green,28,4)
text("Engenharia de Software   /   Disciplina de Backend",12,False,muted,0,76)
text("FinTrack",52,True,ink,0,0)
text("Controle financeiro pessoal",20,False,green,0,33)
text("Documento de Requisitos de Negócio",21,True,ink,0,2)
text("BRD   /   Business Requirements Document",12,False,muted,0,45)
table(["IDENTIFICAÇÃO","PROJETO ACADÊMICO"],[["Professor","Daniel Lim-Apo"],["Integrantes",grupo],["Versão","0.2   •   13 de dezembro de 2026"]],[43,125],11.5,9)
page();title("Sumário")
sections=["Introdução","Objetivo do documento","Escopo do projeto","Problema ou oportunidade de negócio","Objetivos de negócio","Stakeholders","Requisitos de negócio","Regras de negócio","Fluxos de processo","Critérios de sucesso"]
table(["Seção","Conteúdo","Página"],[[f"{i:02}",t,str(p)] for i,(t,p) in enumerate(zip(sections,[3,3,4,4,5,5,6,7,9,11]),1)],[22,122,24],11,5)
sub("Controle de versão")
table(["Versão","Data","Alteração"],[["0.1","12/12/2026","Proposta inicial do BRD, preservada em BRD.md."],["0.2","13/12/2026","Revisão acadêmica com regras individualizadas, fluxos ilustrados e critérios de aceite vinculados à ERS."]],[23,35,110],10,5)
sub("Base documental")
note("Enunciados Requisito1.txt e Requisito2.txt. Documentos do projeto em docs/projeto-final — BRD.md, REGRAS_NEGOCIO.md, ERS_SRS.md e RASTREABILIDADE.md. Esta edição incorpora a revisão local posterior ao commit 00dab67.")
note("Repositório do projeto   •   https://github.com/rth-ur/controle_financeiro")
page();title("1. Introdução")
text("Uma pessoa que recebe o salário hoje e precisa pagar uma conta no próximo mês tem duas perguntas distintas. Quanto sobrou das movimentações deste mês? Quais compromissos ainda precisam de atenção? Para responder com clareza, é preciso separar os lançamentos registrados dos valores que a pessoa planeja gastar ou reservar.")
text("O FinTrack reúne receitas, despesas, metas e compromissos em uma área individual. A pessoa pode conferir a origem do saldo de cada mês, identificar como os gastos se distribuem e acompanhar o progresso de uma meta sem lançar a mesma quantia duas vezes.")
sub("Exemplo de leitura do mês")
table(["Informação","Valor ilustrativo","Efeito no saldo do mês"],[["Receita registrada","R$ 4.200,00","Soma R$ 4.200,00."],["Duas despesas","R$ 410,00 e R$ 120,00","Subtrai R$ 530,00."],["Conta agendada","R$ 99,00","Permanece no calendário. Só o lançamento da despesa afeta o saldo."],["Saldo do período","R$ 3.670,00","Resulta das três movimentações."]],[46,50,72],10,5)
note("Exemplo fictício. Registrar uma despesa não remove automaticamente o compromisso do calendário.")
text("2. Objetivo do documento",22,True,ink,17,10,"Heading 1")
text("Este BRD define quais necessidades o FinTrack deve atender, quem participa das decisões e como avaliar o resultado. O grupo e o professor podem usá-lo para conferir se os fluxos demonstrados respeitam as regras financeiras e os limites de acesso de cada pessoa.")
text("Os identificadores de negócio ligam cada necessidade aos objetivos e aos critérios de sucesso. A Especificação de Requisitos de Software (ERS) detalha o comportamento esperado e os testes de aceitação correspondentes.")
page();title("3. Escopo do projeto")
text("O FinTrack atende pessoas que organizam suas próprias finanças em reais. Cada conta tem um único titular. O usuário informa os lançamentos e decide como classificá-los.")
table(["Área","O que a pessoa pode fazer"],[
["Acesso individual","Criar uma conta, entrar, consultar os próprios registros e encerrar a sessão."],
["Movimentações","Registrar, consultar, corrigir e excluir receitas e despesas. Escolher categoria e método de pagamento em listas predefinidas."],
["Análise mensal","Conferir receitas, despesas, saldo e taxa de poupança. Comparar seis meses e consultar a distribuição por categoria e método."],
["Planejamento","Definir metas, atualizar o valor acumulado e consultar eventos e vencimentos em um calendário mensal."],
["Apoio à consulta","Converter moedas para referência. A recuperação de registros antigos depende de autorização, da identificação da origem e da conferência do titular."]],[43,125],10.5,6)
sub("Limites desta versão")
text("Ficam fora do escopo pagamentos, integração bancária, investimentos automáticos, aconselhamento financeiro, contas compartilhadas e registros em várias moedas. Também ficam de fora categorias personalizadas, recorrências automáticas, notificações, recuperação de senha, segundo fator e edição completa do perfil.",11)
text("4. Problema ou oportunidade de negócio",20,True,ink,14,8,"Heading 1")
text("Na versão inicial, as movimentações e os planos pessoais ficavam em locais diferentes. A recuperação de metas e eventos dependia do navegador, e alguns indicadores exibiam valores fixos. Isso dificultava explicar uma diferença no saldo ou retomar o planejamento após uma nova entrada.")
text("A oportunidade é permitir que o titular reconstrua cada total a partir dos próprios registros e saiba o que ainda está planejado. A análise do projeto fundamenta essa necessidade. O grupo não dispõe de pesquisa que quantifique economia de tempo ou dinheiro.",11)
page();title("5. Objetivos de negócio")
text("O resultado esperado é que o titular consiga explicar os totais do mês, recuperar os registros e distinguir movimentações de planos futuros. Cada objetivo remete a uma verificação da seção 10.")
table(["ID","Objetivo","Critérios"],[[i,t,k] for (i,t,_),k in zip(rows("BRD","OB"),["CS01, CS02","CS03","CS04","CS05","CS06, CS07","CS08"])],[21,112,35],10.5,5)
text("6. Stakeholders",22,True,ink,17,5,"Heading 1")
text("As partes interessadas têm responsabilidades distintas na definição, no uso e na avaliação da solução. Uma mesma pessoa pode exercer mais de um papel.",11)
table(["Parte interessada","Interesse","Responsabilidade"],[
["Titular da conta","Compreender as próprias finanças e manter a privacidade.","Informar dados, conferir resultados e proteger o acesso à conta."],
["Responsável pelo escopo","Alinhar prioridades e limites da entrega.","Conferir necessidades e registrar decisões sobre mudanças."],
["Equipe do projeto","Entregar uma solução coerente e demonstrável.","Analisar requisitos, desenvolver, testar e documentar o trabalho."],
["Professor Daniel Lim-Apo","Avaliar a aderência aos enunciados da disciplina.","Examinar os documentos e acompanhar a demonstração."],
["Responsável pela demonstração","Reproduzir os fluxos sem expor dados pessoais.","Preparar exemplos fictícios, ensaiar e conferir as evidências."]],[46,55,67],10,5)
note("Os papéis descrevem responsabilidades previstas. A distribuição individual de tarefas pertence ao planejamento do grupo.")
page();title("7. Requisitos de negócio")
text("Cada requisito descreve uma necessidade e indica o objetivo que ela sustenta. A prioridade essencial corresponde ao núcleo do controle financeiro e à entrega acadêmica. A prioridade complementar preserva a experiência de uso e a consulta de câmbio.")
needs=[
"Permitir que o titular se identifique, mantenha suas credenciais protegidas e controle o encerramento da sessão.",
"Restringir ao titular a consulta e a alteração de seus dados, inclusive relatórios e históricos.",
"Reunir em um só lugar o registro, a consulta, a edição e a exclusão de receitas e despesas.",
"Classificar movimentações por categoria e método de pagamento para permitir comparações consistentes.",
"Definir metas financeiras e acompanhar o valor acumulado, o percentual alcançado e o valor restante.",
"Organizar compromissos e valores planejados no calendário, separados dos lançamentos que compõem o saldo.",
"Apresentar indicadores mensais atualizados que o titular possa conferir a partir de seu histórico.",
"Preservar os registros após reinícios e permitir a recuperação controlada de dados antigos sem perda ou duplicação.",
"Oferecer navegação compreensível, preferências de aparência e consulta informativa de câmbio.",
"Permitir que a equipe mantenha, valide e demonstre a solução com documentação e evidências reproduzíveis."]
table(["ID","Necessidade","Objetivo","Prioridade"],[[i,t,o,"Essencial" if p=="P0" else "Complementar"] for (i,_,o,p),t in zip(rows("BRD","RB"),needs)],[18,91,26,33],10,6)
sub("Como verificar um requisito")
text("Para conferir RB04, altere a categoria de uma despesa. A regra RN13 determina que a distribuição mude. Pelo critério CS03, o saldo do mês deve permanecer idêntico, pois o valor lançado continua o mesmo.",11)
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
for start in [0,10]:
 page();title("8. Regras de negócio"+("  ·  continuação" if start else ""))
 label("ACESSO, MOVIMENTAÇÕES E METAS" if not start else "PLANEJAMENTO, INTEGRIDADE E CONSULTAS")
 table(["ID","Assunto","Regra aplicável"],[[f"RN{i+1:02}",rules[i][0],rules[i][1]] for i in range(start,start+10)],[18,33,117],10,5)
page();title("9. Fluxos de processo")
text("Os fluxos mostram as decisões do titular e o resultado esperado em cada etapa. As condições abaixo de cada figura explicam quando o processo deve parar ou voltar a uma etapa anterior.")
sub("FP01   Registrar uma receita ou despesa")
flow(1,[("Identificação","Entrar ou criar|uma conta"),("Lançamento","Informar tipo, valor,|data e classificação"),("Validação","Conferir os dados|e salvar"),("Resultado","Atualizar a lista|e o saldo do mês")])
text("Se a pessoa ainda não possui conta, o cadastro deve ocorrer antes do acesso. Dados inválidos ou e-mail repetido exigem correção. Se a identificação falhar, a pessoa permanece na tela de entrada e não vê informações financeiras.",11)
text("Se um campo estiver incorreto, o titular corrige o formulário. Se a gravação falhar, a aplicação mantém os dados digitados e informa a falha. A lista e os totais só mudam após a confirmação.",11)
note("Figura 1   •   Acesso e lançamento. Requisitos RB01–RB04 e RB07. Regras RN01–RN09 e RN13–RN15.")
sub("FP02   Conferir o período e corrigir um registro")
flow(2,[("Consulta","Escolher o mês e|conferir os totais"),("Seleção","Localizar o item|na lista"),("Decisão","Editar ou confirmar|a exclusão"),("Conferência","Rever a lista e|os indicadores")])
text("A edição exige nova validação. Se a pessoa cancelar a exclusão, o item permanece intacto. Se a sessão expirar, o titular deve entrar novamente e conferir o registro antes de tentar outra gravação.",11)
note("Figura 2   •   Revisão de movimentações. Requisitos RB02–RB04 e RB07. Regras RN03, RN04 e RN13–RN17.")
page();title("9. Fluxos de processo  ·  continuação")
sub("FP03   Planejar metas e compromissos")
flow(3,[("Escolha","Definir uma meta|ou um evento"),("Dados","Informar valores|ou compromisso"),("Registro","Validar e salvar|o plano"),("Consulta","Rever o progresso|ou o calendário")])
text("Na meta, o titular informa o alvo e o valor atual. Uma reserva de R$ 3.500,00 para um alvo de R$ 10.000,00 representa 35,0% de progresso. Faltam R$ 6.500,00. O titular atualiza o valor acumulado manualmente.",11)
text("No calendário, a pessoa informa o título, a data e o tipo do compromisso. Mesmo sem valor previsto, o evento aparece na contagem do mês. Editar ou excluir o compromisso não altera o saldo das movimentações.",11)
note("Figura 3   •   Planejamento independente do saldo. Requisitos RB05 e RB06. Regras RN08 e RN10–RN12.")
sub("FP04   Recuperar registros anteriores")
flow(4,[("Origem","Confirmar titular|e arquivo de origem"),("Prévia","Conferir totais|e rejeições"),("Autorização","Aprovar a carga|do lote válido"),("Conciliação","Comparar registros|e valores finais")])
text("O responsável pela recuperação deve suspender a carga se não puder confirmar a origem ou o titular. Com essas informações, apresenta uma prévia para conferência. Qualquer inconsistência impede a aplicação do lote inteiro.",11)
text("Após a autorização, o responsável confere quantidades e totais. Repetir um lote já aplicado não pode duplicar registros. O arquivo original permanece preservado e fora das evidências públicas.",11)
note("Figura 4   •   Recuperação condicionada à autorização. Requisito RB08. Regras RN04, RN17 e RN18.")
note("Fonte das figuras 1 a 4   •   Elaboração a partir dos fluxos FP01–FP04 do BRD do FinTrack e do catálogo de regras do projeto.")
page();title("10. Critérios de sucesso")
text("A avaliação usa dados fictícios com valores esperados definidos antes de cada verificação. Os códigos TA remetem aos testes de aceitação da ERS. Os critérios abaixo estabelecem o que deve ser demonstrado para o aceite.")
checks=[
("Operações completas","Criar, listar, consultar, editar e excluir transações, metas e eventos. As 15 combinações devem produzir o resultado esperado.","05, 06, 07"),
("Recuperação","Comparar identificadores, campos, quantidades e totais antes e depois de reiniciar e entrar novamente. Aceitar somente se não houver perda nem divergência.","14"),
("Indicadores","Confirmar saldos de R$ 0,00 e −R$ 50,00 nos exemplos da ERS. Conferir mais de 100 lançamentos sem repetição ou omissão. Reclassificar uma despesa sem alterar o saldo. Nenhuma diferença de centavos é aceitável.","08, 09, 10"),
("Planejamento","Conferir o progresso e o valor restante da meta, além das datas e dos totais do calendário. Nenhuma alteração de meta ou evento pode afetar o saldo registrado.","06, 07"),
("Privacidade","Usar duas contas fictícias. Impedir toda consulta, alteração e exclusão de dados alheios. Confirmar que nenhuma senha é armazenada ou exibida em texto aberto.","04, 16"),
("Uso acessível","Percorrer as sete páginas e operar os três conjuntos de registros por teclado nos dois temas e nas larguras de 360, 768 e 1.366 pixels. Exigir foco visível e nenhuma operação bloqueada.","19"),
("Reprodução","Repetir a preparação em ambiente limpo. Executar ao menos cinco testes automatizados do backend e as suítes anteriores. Verificar os fluxos centrais sem internet e restaurar a cópia com contagens e somas idênticas.","14, 15, 22"),
("Entrega verificável","Conferir os documentos, os diagramas, o cronograma, os responsáveis e o acesso ao repositório. Ensaiar a demonstração e vincular cada exigência obrigatória a uma evidência. Nenhuma pendência obrigatória pode permanecer aberta.","23")]
table(["ID","Resultado","Condição de aceite","TA"],[[f"CS{i:02}",a,b,c] for i,(a,b,c) in enumerate(checks,1)],[17,33,94,24],10,5)
note("Para cada verificação, registrar o cenário, o resultado esperado, o resultado observado e a evidência correspondente. Uma verificação parcial permanece pendente até a conclusão de todas as condições do critério.")
for para in doc.paragraphs:
 if para.style.name=='Heading 1' and 'continuação' in para.text:
  para.style=doc.styles['Normal']
doc.save(out.with_suffix(".docx"))
css="""<meta charset=utf-8><style>@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Calibri;-webkit-print-color-adjust:exact}section{width:210mm;height:297mm;position:relative;padding:25mm 21mm 23mm;break-after:page}header,footer{position:absolute;left:21mm;right:21mm;display:flex;justify-content:space-between;font-size:9pt;color:#514F49}header{top:11mm;padding-bottom:3mm;border-bottom:1px solid #ccd9cb}footer{bottom:11mm;padding-top:3mm;border-top:1px solid #ccd9cb}b{color:#166534}td{overflow-wrap:break-word}</style>"""
html=css+''.join(f'<section><header><b>FinTrack　 /　 BACKEND</b>REQUISITOS DE NEGÓCIO　 •　 BRD</header><main>{"".join(parts)}</main><footer><b>ENGENHARIA DE SOFTWARE</b>VERSÃO 0.2　 /　 {i:02}</footer></section>' for i,parts in enumerate(pages,1))
h=tmp/"brd.html";h.write_text(html,encoding="utf8")
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="chrome")
 p=b.new_page();p.goto(h.resolve().as_uri());p.emulate_media(media="print")
 print("content mm",p.evaluate("Array.from(document.querySelectorAll('main'),x=>Math.round(x.offsetHeight*25.4/96))"))
 print("bad cells",p.evaluate("Array.from(document.querySelectorAll('td')).filter(x=>x.scrollWidth>x.offsetWidth+1).map(x=>x.innerText)"))
 p.pdf(path=str(out.with_suffix('.pdf')),prefer_css_page_size=True,print_background=True)
f=pdf.open(out.with_suffix(".pdf"));print(len(f))
f.set_toc([[1,str(i)+". "+t,n] for i,(t,n) in enumerate(zip(sections,[3,3,4,4,5,5,6,7,9,11]),1)])
f.set_metadata(dict(f.metadata,title="FinTrack | Documento de Requisitos de Negócio",author=grupo,subject="CEUB • Engenharia de Software • Backend"))
f.saveIncr()
sheet=Image.new('RGB',(4*243,3*345),'#bbbbbb')
for i,pg in enumerate(f):
 px=pg.get_pixmap(matrix=pdf.Matrix(.4,.4));sheet.paste(Image.frombytes("RGB",(px.width,px.height),px.samples),(i%4*243,i//4*345))
sheet.save(tmp/"review.png")

from zipfile import ZipFile
from lxml import etree as et
with ZipFile(out.with_suffix('.docx')) as zipf:
 assert zipf.testzip() is None
 root=et.fromstring(zipf.read('word/document.xml'))
 txt=' '.join(root.itertext())
 print('tables',len(doc.tables),'pictures',len(doc.inline_shapes))
 assert len(doc.inline_shapes)==4
assert len(f)==11
for _,head,num in f.get_toc():
 assert head in ' '.join(f[num-1].get_text().split()),head
for content in (txt,' '.join(p.get_text() for p in f)):
 for code,n in [('OB',6),('RB',10),('RN',20),('CS',8),('FP',4)]:
  assert all(f"{code}{k:02}" in content for k in range(1,n+1)),code
 for name in ['CEUB',grupo,'Daniel Lim-Apo']:assert name in content,name
print('OK')

