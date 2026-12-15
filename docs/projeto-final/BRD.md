# FinTrack — Documento de Requisitos de Negócio (BRD)

> Atualização de 14/12/2026: o entregável [01_BRD_FinTrack.pdf](01_BRD_FinTrack.pdf), versão 0.2, já existe e foi inspecionado. As declarações abaixo sobre PDF/equipe/implementação pendentes descrevem o levantamento histórico. Integrantes confirmados: Arthur Clemente, Wendel Cavalcante e Wadson Venancio; divisão e datas ainda não confirmadas. O estado vigente de comprovação está em [AUDITORIA_FINAL.md](AUDITORIA_FINAL.md), sem afirmar que todos os critérios de sucesso foram cumpridos.

## Revisão da implementação em 13/12/2026

Esta revisão mantém RB01–RB10 e a estrutura acadêmica, conciliando o negócio com a versão implementada. Centralização financeira, identidade privada, CRUD de movimentações/metas/eventos e indicadores estão descritos em [DOCUMENTACAO_TECNICA.md](DOCUMENTACAO_TECNICA.md). O [fluxograma atual](diagramas/07-processo-financeiro.svg) substitui desenhos preliminares para representar o processo executado pelo sistema.

Categorias são catálogo fixo, sem personalização. Perfil é consulta de identidade. Importação é CLI local explícita com lote preparado, sem extração remota automática. Metas/eventos não movimentam saldo nem geram recorrência. Foto, notificações, 2FA, recuperação de senha e plano não são benefícios implementados. Essas delimitações consolidam D11–D30, sem ampliar escopo nem presumir aprovação de stakeholders.

Critérios de sucesso permanecem sujeitos às evidências de [testes](RELATORIO_TESTES.md). Docker/PostgreSQL, restauração, desempenho e apresentação ainda precisam ser comprovados. Nomes, responsáveis, agenda, aceite e BRD PDF continuam pendentes. As seções originais abaixo preservam o levantamento e os identificadores.

Versão documental: 0.1. Estado: proposta para revisão, sem aceite registrado. Referência da elaboração: 12/12/2026. Responsáveis pela aprovação, composição do grupo, instituição e prazo de entrega: **a confirmar**. Este Markdown será fonte para exportação posterior; não constitui o PDF exigido pelo professor.

## 1. Introdução

O FinTrack é uma aplicação de controle financeiro pessoal cuja evolução acadêmica pretende centralizar movimentações, metas e eventos financeiros, com acesso individual e indicadores coerentes. A interface existente oferece transações, metas, calendário, distribuição e câmbio, mas a auditoria identificou dados distribuídos entre Supabase e armazenamento do navegador, ausência de login real e indicadores parcialmente simulados.

Este documento segue a estrutura de [Requisito1](../requisitos_professor/Requisito1.txt) e considera a entrega de software definida em [Requisito2](../requisitos_professor/Requisito2.txt). A situação existente está documentada na [auditoria](AUDITORIA_INICIAL.md); os compromissos futuros são especificados na [ERS/SRS](ERS_SRS.md). Não foram realizadas entrevistas, pesquisa de mercado ou medição de satisfação nesta etapa.

## 2. Objetivo do documento

Definir o problema, os resultados esperados, o escopo e as regras de negócio que orientarão a implementação e sua avaliação. Os identificadores RB representam necessidades de negócio; RN representam políticas de domínio; RF e RNF, definidos na ERS, detalham o software. A [rastreabilidade](RASTREABILIDADE.md) liga essas definições às exigências acadêmicas e aos testes de aceitação.

## 3. Escopo do projeto

O sistema deverá permitir que uma pessoa cadastre sua conta, autentique-se e controle exclusivamente seus próprios dados. Poderá registrar, consultar, alterar e excluir receitas/despesas, metas e eventos; classificar movimentações pelo catálogo de categorias; visualizar saldo, totais e histórico; consultar calendário, distribuição e conversor de moedas.

A evolução preservará a interface e as funções reais existentes, substituindo a persistência financeira por uma API própria com banco local em container. Inclui documentação, testes, execução reproduzível e demonstração acadêmica. Importação de dados antigos é uma atividade controlada e condicionada à confirmação de origem e proprietário, não uma autorização para acessar banco remoto.

Categorias serão um catálogo fixo na especificação inicial, coerente com a base observada. Não há modelagem de categorias personalizadas formalmente aprovada. A seleção e alteração da categoria de uma transação estão incluídas; criação/edição/exclusão do catálogo pelo usuário ficam pendentes de mudança de escopo.

## 4. Problema ou oportunidade de negócio

Informações distribuídas entre sistemas e armazenamento local dificultam uma visão consistente das finanças e a recuperação após recarregar a aplicação ou mudar de dispositivo. Na base auditada, metas e eventos podem não ser gravados imediatamente, não há separação autenticada de usuários e alguns indicadores usam números fixos.

A oportunidade proposta é oferecer um registro central e confiável, reduzir inconsistências de cálculo e permitir acompanhamento de objetivos e compromissos. Trata-se de uma hipótese de valor apoiada na inspeção do produto, não de uma demanda validada com uma população de usuários. Não se promete economia financeira, retorno de investimento ou redução percentual de esforço sem estudo posterior.

## 5. Objetivos de negócio

| ID | Objetivo | Resultado verificável associado |
|---|---|---|
| OB01 | Centralizar informações financeiras pessoais | CS01 e CS02: registros recuperáveis e completos |
| OB02 | Oferecer visão consistente de receitas, despesas e saldo | CS03: cálculos e atualização corretos |
| OB03 | Apoiar acompanhamento de metas e compromissos | CS04: progresso e calendário corretos |
| OB04 | Proteger o acesso individual às informações | CS05: isolamento e credenciais protegidas |
| OB05 | Viabilizar uso e demonstração reproduzíveis | CS06 e CS07: fluxos acessíveis e execução documentada |
| OB06 | Evidenciar o atendimento acadêmico de forma rastreável | CS08: requisitos, implementação e evidências vinculados |

## 6. Stakeholders, interesses e responsabilidades

| Papel | Interesse | Responsabilidade prevista | Identificação/validação |
|---|---|---|---|
| Usuário de finanças pessoais | Registrar e compreender suas próprias finanças | Informar dados e proteger credenciais; avaliar clareza dos fluxos | Público proposto; participantes reais a confirmar |
| Solicitante/responsável pelo projeto | Adequação acadêmica sem regressões | Confirmar escopo, prioridades e aceite | Papel identificado pela solicitação; nome não atribuído |
| Equipe de desenvolvimento | Construção sustentável e demonstrável | Análise, implementação, revisão, testes e documentação | Integrantes e divisão individual a confirmar |
| Professor avaliador | Verificar requisitos e funcionamento | Avaliar entregáveis segundo os documentos fornecidos | Requisito2 é assinado por Daniel Lim-Apo; sem inferir reuniões ou aprovações |
| Responsável por operação/demonstração | Ambiente reproduzível e dados de exemplo | Preparar serviços, backups, execução e evidências | Pessoa a confirmar; pode integrar a equipe |

Supabase, AwesomeAPI e provedores de assets são dependências técnicas, não participantes consultados ou responsáveis pelo projeto. Autores presentes no README não são automaticamente responsáveis pelas novas atividades.

## 7. Requisitos de negócio

Todos são requisitos futuros propostos, não declaração de implementação concluída. P0 indica essencial para integridade/entrega; P1 indica preservação e qualidade.

| ID | Necessidade de negócio | Objetivo | Prioridade |
|---|---|---|---|
| RB01 | Permitir acesso pessoal identificado, com credenciais protegidas e controle de sessão | OB04 | P0 |
| RB02 | Manter cada conjunto financeiro acessível somente ao seu proprietário | OB04 | P0 |
| RB03 | Centralizar o ciclo completo de registro, consulta, alteração e exclusão de receitas e despesas | OB01 | P0 |
| RB04 | Organizar movimentações por categoria e método de pagamento consistentes | OB01, OB02 | P0 |
| RB05 | Estabelecer e acompanhar metas financeiras com valores e progresso válidos | OB03 | P0 |
| RB06 | Organizar eventos e valores planejados em calendário, distinguindo-os de movimentações registradas | OB03 | P0 |
| RB07 | Apresentar indicadores verificáveis e atualizados sobre o histórico do usuário | OB02 | P0 |
| RB08 | Preservar integridade e disponibilidade local dos registros, inclusive após reinício e migração controlada | OB01, OB05 | P0 |
| RB09 | Oferecer interação compreensível, preservando aparência, navegação e consulta informativa de câmbio | OB05 | P1 |
| RB10 | Permitir manutenção, validação e demonstração acadêmica com documentação e evidências reproduzíveis | OB06 | P0 |

RB10 é uma necessidade de entrega acadêmica, não uma função financeira do usuário final. Artefatos e controles de processo devem ser avaliados como tais.

## 8. Regras de negócio

O catálogo normativo está em [REGRAS_NEGOCIO.md](REGRAS_NEGOCIO.md). O resumo abaixo faz parte do BRD e usa os mesmos IDs; não redefine regras em conflito.

| Regras | Política |
|---|---|
| RN01, RN02, RN03 | Identidade única, credenciais não reversíveis e sessão válida |
| RN04 | Propriedade exclusiva e isolamento inclusive em relatórios/importações |
| RN05, RN06, RN07 | BRL decimal, tipos válidos e saldo calculado por diferença |
| RN08, RN09 | Datas civis e escopo temporal explícito nos indicadores |
| RN10 | Metas com alvo positivo, valor atual não negativo e progresso derivado |
| RN11, RN12 | Eventos válidos e independência entre planejamento, metas e transações |
| RN13, RN14 | Categorias/métodos controlados e campos textuais válidos |
| RN15, RN16 | Mutação atômica, atualização dos indicadores e exclusão confirmada |
| RN17, RN18 | Identificadores estáveis e importação sem perda ou duplicação de lote |
| RN19, RN20 | Câmbio apenas informativo e ausência de resultados fictícios em dados reais |

## 9. Fluxos de processo propostos

### FP01 — Identificar-se e registrar movimentação

```mermaid
flowchart TD
  A[Pessoa acessa o FinTrack] --> B{Possui conta?}
  B -->|Não| C[Informar cadastro]
  C --> D{Cadastro válido e único?}
  D -->|Não| C
  D -->|Sim| E[Entrar com credenciais]
  B -->|Sim| E
  E --> F{Autenticado?}
  F -->|Não| G[Exibir falha sem liberar dados]
  G --> E
  F -->|Sim| H[Informar receita ou despesa]
  H --> I{Dados válidos?}
  I -->|Não| J[Mostrar campos a corrigir]
  J --> H
  I -->|Sim| K[Gravar para o proprietário]
  K --> L{Gravação confirmada?}
  L -->|Não| M[Manter formulário e informar falha]
  M --> H
  L -->|Sim| N[Atualizar lista e indicadores]
```

### FP02 — Acompanhar e revisar informações

O usuário escolhe o período, consulta indicadores e abre a lista correspondente. Pode editar um registro ou solicitar exclusão. O sistema valida propriedade e conteúdo, pede confirmação antes de excluir e atualiza os indicadores após a confirmação do banco. Cancelamento mantém o registro; falha não produz mensagem de sucesso. Sessão expirada exige novo login, sem repetir automaticamente uma gravação pendente.

### FP03 — Planejar metas e eventos

O usuário cria uma meta com alvo e valor atual, acompanha progresso e atualiza esses valores manualmente. Em fluxo independente, registra evento e consulta o mês do calendário. Pode editar/excluir ambos. Valores planejados não alteram saldo de transações; uma movimentação efetiva deve ser cadastrada separadamente. O tipo “recorrente” não agenda novas ocorrências.

### FP04 — Recuperar dados legados, quando autorizado

Responsável confirma origem/proprietário, fornece exportação, analisa prévia com contagens e rejeições e autoriza carga local. O sistema valida o lote, aplica-o atomicamente e fornece conferência. Repetir o mesmo lote não duplica registros. Sem confirmação de propriedade, a carga não ocorre. O arquivo de origem não é apagado nem publicado.

## 10. Critérios mensuráveis de sucesso

Metas de aceite propostas, **ainda não medidas**. Usar dados sintéticos e os testes TA da ERS; 100% significa todos os casos do conjunto explicitamente enumerado, não garantia universal.

| ID | Critério | Medição/aceite |
|---|---|---|
| CS01 | Completar os três CRUDs financeiros | 100% das operações de TA05, TA06 e TA07 aprovadas |
| CS02 | Recuperar registros confirmados após reinício | Mesmos IDs, campos, quantidades e totais antes/depois em TA14; zero perda no cenário |
| CS03 | Calcular e atualizar corretamente os indicadores | Resultados exatos de TA08, TA09 e TA10; zero divergência de centavos |
| CS04 | Separar planejamento de movimentação | TA06/TA07 demonstram progresso/calendário sem alterar saldo indevidamente |
| CS05 | Impedir acesso cruzado e armazenamento de senha em claro | Todas as tentativas de TA04 rejeitadas e TA16 aprovado |
| CS06 | Disponibilizar os fluxos centrais de uso | TA19 aprovado por teclado e nas larguras especificadas, sem bloqueio funcional |
| CS07 | Reproduzir execução local e testes | TA14, TA15 e TA22 aprovados em ambiente registrado; pelo menos cinco testes backend, além dos legados preservados |
| CS08 | Rastrear e demonstrar a entrega | TA23 aprovado; todos os requisitos obrigatórios com evidência ou pendência explícita; entrega final exige zerar pendências obrigatórias |

## 11. Limitações e fora do escopo

Não inclui integração bancária/Open Finance, pagamentos reais, investimento automático, aconselhamento financeiro, múltiplas moedas no livro de transações, contas compartilhadas, papéis administrativos com acesso a finanças alheias ou faturamento comercial.

Não inclui nesta versão 2FA real, recuperação de senha por email, notificações automáticas, geração automática de recorrências, exportação financeira CSV/PDF pela aplicação, categorias personalizadas ou edição completa do perfil. Esses controles podem existir visualmente no legado, mas não têm implementação comprovada; devem permanecer claramente identificados como demonstrativos/indisponíveis. PDF/DOCX **acadêmicos** são entregáveis documentais posteriores, distintos de exportar dados financeiros pela aplicação.

Não há compromisso de hospedagem pública da API nem SLA 24/7. A demonstração principal será local, com imagens e assets preparados. A consulta ao câmbio depende de rede; o controle financeiro deve continuar operando sem esse serviço. Migração real depende de autorização e identificação do proprietário. Datas, pessoas, capacidade da equipe e eventuais mudanças de escopo permanecem a confirmar.
