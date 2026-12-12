# FinTrack — Catálogo de regras de negócio

Versão 0.1 — especificação proposta, sem aceite registrado. Referência: 12/12/2026. Aplicação prevista no backend e no banco quando pertinente; validações do frontend não substituem essas regras. As regras abaixo refinam o [BRD](BRD.md) e vinculam-se aos testes definidos na [ERS](ERS_SRS.md).

“Existente” identifica apenas comportamento observado no código da auditoria. Limites quantitativos e decisões adicionais são **propostas desta especificação**, sujeitos à revisão; não foram atribuídos ao professor nem tratados como já implementados.

| ID | Regra normativa proposta | Situação na base auditada | Aceite |
|---|---|---|---|
| RN01 | Cada conta terá email válido e único após remoção de espaços externos e comparação sem distinção de maiúsculas; nome obrigatório. Cadastro não cria movimentações, metas ou eventos fictícios automaticamente | Não existe cadastro real | TA01 |
| RN02 | Senha nunca será persistida em texto puro ou forma reversível, nem retornada por API/log. Armazenar somente hash com salt individual. Não aplicar trim/alteração silenciosa à senha | Não existe armazenamento de senhas | TA16 |
| RN03 | Acesso financeiro exige sessão válida de usuário ativo. Expiração/revogação impede novas operações. Logout invalida todos os tokens anteriores do usuário; recarga exige login na proposta sem refresh | Não existe sessão real | TA02, TA03 |
| RN04 | Proprietário é determinado pelo contexto autenticado, não por campo enviado pelo cliente. Isolar listagens, detalhes, mutações, agregados e importações; nem conhecer um ID permite acesso cruzado | Sem ownership próprio; RLS remota não verificada | TA04 |
| RN05 | Valores persistidos são BRL decimais, com até duas casas significativas decimais, entre 0 e 999999999999.99 conforme campo; transação e alvo exigem valor maior que zero. Rejeitar fração de centavo, valor não finito, excesso de limite e negativo; não arredondar silenciosamente entrada financeira | Transação valida positividade, mas usa Number e arredondamento na soma | TA11 |
| RN06 | Transação exige tipo exatamente `receita` ou `despesa`; seu valor é magnitude positiva. O tipo determina o efeito no saldo, não um sinal informado no valor | Tipo validado no cliente | TA05, TA11 |
| RN07 | Para usuário e intervalo selecionados, receitas = soma das receitas, despesas = soma das despesas e saldo = receitas − despesas. Saldo negativo conserva sinal; ausência de dados retorna zero. Soma é independente de paginação e cabe em precisão ampliada de cálculo | Totais em finance.js; R usa valor absoluto na apresentação | TA08, TA09 |
| RN08 | Datas financeiras são datas civis válidas YYYY-MM-DD, sem conversão de fuso; obrigatórias no envio. Data futura é permitida. Transação registrada conta no período de sua data, sem estado adicional de liquidação. Timestamps técnicos são distintos, em UTC | Formulários têm fallback de data; calendário usa data local | TA11, TA07 |
| RN09 | Dashboard usa mês civil selecionado, inicialmente mês atual em America/Sao_Paulo; limites inclusivos. Histórico contém esse mês e os cinco anteriores, com meses vazios zerados. Poupança = 100 × saldo / receitas; quando receitas = 0, mostrar “não aplicável”. Distribuição por categoria inclui despesas; por método inclui receitas e despesas, com rótulo explícito | Período/histórico parcialmente fixos; métodos já incluem ambos | TA08, TA09 |
| RN10 | Meta exige nome, alvo > 0 e atual >= 0; atual pode exceder alvo. Progresso = 100 × atual / alvo, apresentado com uma casa decimal; barra limitada a 100%. Restante = máximo(alvo − atual, 0); concluída quando atual >= alvo. Não substituir alvo inválido por 10000 | Nome validado; alvo tem fallback e valores negativos não são barrados completamente | TA06, TA11 |
| RN11 | Evento exige título, data e tipo de `salario`, `extra`, `fixo`, `recorrente`, `vencimento`, `outro`; valor é opcional (null) ou não negativo. Contar todos os eventos no mês, inclusive sem valor. Somar valores de salario/extra como entradas planejadas e demais como saídas planejadas | Há CRUD local; resumo atual exclui eventos sem valor da contagem | TA07 |
| RN12 | Metas, eventos e transações são independentes. Alterar uma meta não movimenta dinheiro; evento não gera transação; tipo recorrente não cria novas ocorrências | Independência existente no código | TA06, TA07 |
| RN13 | Transação usa categoria e método do catálogo fixo; qualquer categoria pode classificar receita ou despesa. Catálogo não tem proprietário nem CRUD de usuário; somente os lançamentos são privados. Trocar classificação recalcula a distribuição | Selects fixos no HTML; sem entidade Categoria própria | TA10 |
| RN14 | Campos obrigatórios textuais, após trim, não podem ficar vazios; limites do dicionário da ERS são aplicados. Texto do usuário é conteúdo, não HTML executável. Campos de controle/proprietário recebidos indevidamente são rejeitados | Descrição/nome/título parcialmente validados; HTML inseguro identificado | TA11, TA12 |
| RN15 | Criação/alteração/exclusão só é confirmada após persistência atômica. Falha desfaz a operação e mantém estado anterior; após sucesso, listas e indicadores refletem o novo estado. Duplo clique é bloqueado durante envio; timeout não autoriza repetição automática de POST | Tratamento parcial; sem API própria e metas/eventos não gravam imediatamente | TA13, TA08 |
| RN16 | Exclusão na UI exige confirmação e elimina o registro do proprietário, das listagens e cálculos. Cancelar não altera nada. Nesta versão não há lixeira; exclusão repetida ou ID ausente retorna não encontrado. Não excluir registros de outras entidades por associação inexistente | Há modal de confirmação, mas persistência local incompleta | TA05, TA06, TA07 |
| RN17 | Cada registro persistido tem ID único, imutável e gerado pelo servidor; proprietário também é imutável. Atualização não aceita trocar esses campos | nextId local pode colidir; banco gera ID de transação | TA11, TA18 |
| RN18 | Importação requer origem e proprietário confirmados, prévia e conferência. Lote inválido é rejeitado integralmente; lote aplicado não é reaplicado. IDs duplicados legados não autorizam descartar registros. Origem é preservada e dados não são publicados como evidência | Não existe importador | TA18 |
| RN19 | Câmbio é informativo: não altera transações, metas ou eventos. Converter via BRL com cotação positiva; falha de provedor informa indisponibilidade e impede apresentar simulação como valor ao vivo | Adaptador de câmbio existe; erros simulados testados | TA20 |
| RN20 | Indicadores e perfil devem vir de dados do usuário. Dados fictícios só em seed/demonstração identificada; nenhum percentual ou histórico fixo deve parecer resultado real. Configurações sem implementação não exibem confirmação falsa de sucesso | Perfil e partes dos indicadores são fictícios | TA08, TA19 |

## Precisão, apresentação e exemplos de referência

API recebe valores como string decimal com ponto, sem separador de milhar ou notação exponencial; retorna valores persistidos com duas casas (ex.: `"0.10"`). Uma entrada `"1.230"` pode ser normalizada a `"1.23"` por não conter fração de centavo; `"1.231"` é rejeitada. O frontend aceita formato pt-BR e o converte explicitamente. Os exemplos são dados sintéticos de teste.

- Receitas 0,10 e 0,20 e despesa 0,30 resultam em saldo 0,00.
- Receita 100,00 e despesa 150,00 resultam em saldo −50,00, exibido com sinal.
- Meta alvo 100,00 e atual 125,00: progresso 125,0%, barra 100%, restante 0,00 e concluída.
- Taxa de poupança e variações percentuais são arredondadas apenas para apresentação, com uma casa decimal e regra decimal HALF_UP; não se usa esse resultado arredondado para dinheiro persistido.
- Comparação de saldo entre meses usa diferença absoluta em BRL. Variação percentual de receita/despesa só é exibida quando a base do mês anterior for positiva; base zero gera “não aplicável”. Não conservar percentuais fixos do legado.

## Catálogos iniciais verificados

Categorias em `src/index.html`, campo `f-cat`: `geral`, `alimentação`, `moradia`, `transporte`, `saúde`, `educação`, `lazer`, `assinaturas`, `vestuário`, `salário`, `freelance`, `investimentos`, `outros`.

Métodos em `f-met`: `pix`, `cartao`, `debito`, `dinheiro`, `boleto`, `ted`. Preservar rótulos apresentados pelo frontend. O serviço deverá fornecer esses valores como catálogo somente leitura; não afirmar que esse endpoint já existe.

Importação de categoria desconhecida ou campo obrigatório ausente deve produzir rejeição na prévia, com correção explícita pelo responsável. Não converter silenciosamente para “outros”, data atual ou valor padrão. Customização de catálogo requer decisão posterior, revisão da modelagem e nova estimativa.
