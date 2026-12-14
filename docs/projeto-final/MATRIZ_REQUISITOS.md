# Matriz de requisitos — FinTrack

## Parecer vigente em 13/12/2026

A [auditoria final](AUDITORIA_FINAL.md) substitui as classificações históricas para a decisão de entrega. Dos 23 critérios avaliados, 15 estão comprovados, 7 parciais e 1 não atendido. Os IDs compartilhados foram desdobrados conforme os critérios solicitados. DOC-02 é transversal à ERS, arquitetura e diagramas. TEC-01 permite Python. VAL-01 e U-01/02 não acrescentam itens à contagem. A apresentação em sala permanece sem verificação.

Nº | Referência | Critério | Situação | Prova e ressalvas
---|---|---|---|---
01 | BRD-01–08 | BRD | Parcialmente atendido | BRD.md §§1–11 contém problema, escopo, objetivos, stakeholders, RB, regras, fluxo e indicadores. Minuta sem o PDF exigido. A descrição do Supabase refere-se à situação inicial.
02 | SRS-01–02 | ERS/SRS | Atendido e comprovado | ERS_SRS.md §§4–6 e 9–10 define RF01–18, RNF01–12 e critérios de aceitação. Documentar um RNF não comprova seu cumprimento.
03 | PLN-01 | Planejamento | Atendido e comprovado | PLANEJAMENTO.md A00–A12 e REGISTRO_EXECUCAO.md, E32–34. Dependências, estimativas e revisão após especificação documentam a etapa de backend.
04 | PLN-01 | Cronograma | Parcialmente atendido | PLANEJAMENTO.md organiza cinco ciclos e marcos sem duração de cada janela ou vínculo com prazos confirmados. O professor não exige Gantt.
05 | PLN-02 | Divisão de tarefas | Não atendido | PLANEJAMENTO.md mantém responsáveis a confirmar. Créditos no README e commits não documentam distribuição acordada.
06 | UML-01–04 | Diagramas | Atendido e comprovado | Quatro desenhos revisados abaixo substituem os preliminares para avaliação. Conferidos contra E08–10, models.py, routes.py e finance.py. Revisar a renderização antes de imprimir.
07 | API-01 | API REST | Atendido e comprovado | backend/app/api/routes.py, src/api.js, E06. Recursos versionados, verbos, paginação, códigos HTTP e integração.
08 | API-02 | Login | Atendido e comprovado | src/index.html, src/auth.js, E17–18 e E29. Cadastro e login novos na stack e novo login após recriação.
09 | SEC-01/03 | Autenticação segura | Atendido e comprovado | backend/app/application/auth.py, api/dependencies.py e backend/tests/test_api.py. Suíte verifica expiração, logout, limitação de tentativas e identidade. Escopo local, sem certificação para internet.
10 | SEC-02 | Credenciais | Atendido e comprovado | backend/app/infrastructure/security.py, scripts/configure_env.py e test_registration_credentials_and_duplicate. Argon2id com hashes distintos, sem senha no retorno.
11 | CRUD-01–03 | CRUD completo | Atendido e comprovado | test_owned_crud em backend/tests/test_api.py cobre transactions, goals e events com dois titulares. E20–24 mostram transações. RF10 mantém catálogo fixo.
12 | API-03 | Swagger | Atendido e comprovado | backend/app/main.py, api/routes.py, api/schemas.py, E03 e E07. Interface local, Bearer, modelos e respostas. A visualização de autorização não prova envio pelo Swagger.
13 | ERR-01 | Erros | Atendido e comprovado | backend/app/api/errors.py e backend/tests/test_integrity.py. Erros estruturados, validação e falha de banco simulada. E36–37 mostram 401 real.
14 | TST-01–02 | Cinco testes | Atendido e comprovado | backend/tests/test_api.py cobre cadastro, duplicidade, login, logout, CRUD, resumo e paginação. Mesmo sem contar variantes há mais de cinco casos.
15 | DB-01 | Banco Docker | Atendido e comprovado | compose.yaml, deploy/init-db.sh e E08–16. PostgreSQL 17, volume e leitura após recriação nesta auditoria.
16 | DB-02 | ORM | Atendido e comprovado | backend/app/infrastructure/models.py, repositories.py e backend/migrations/versions/0001_initial.py. SQLAlchemy, revisão 0001 e test_migration_matches_models.
17 | ARC-01 | Arquitetura limpa | Parcialmente atendido | backend/app/domain/rules.py independente. application/finance.py importa SQLAlchemy, Transaction e OwnedRepository concreto. A direção das dependências difere da proposta com interfaces.
18 | ARC-01 | Modularidade | Atendido e comprovado | backend/app separa API, domínio, serviços e persistência. resource_routes compartilha operações dos três recursos.
19 | CODE-01 | Clean Code | Parcialmente atendido | Ruff aprovado. src/script.js concentra estado, DOM e operações assíncronas em cerca de mil linhas. src/index.html mistura marcação e handlers.
20 | DOC-01 | README | Atendido e comprovado | README.md contém requisitos, configuração, URLs, testes, tecnologias e limites. Atualizado o relato anterior de Docker indisponível.
21 | REP-01–02 | GitHub | Parcialmente atendido | E11–13 identificam o SHA remoto do código-base. A titularidade pelo grupo e o acesso à revisão final ainda precisam ser confirmados. Alterações locais fora do SHA.
22 | EVD-01 | Documento de evidências | Parcialmente atendido | evidencias/MATERIAL_DOCUMENTO_EVIDENCIAS.md e índice organizam as provas. Falta peça com figuras incorporadas, cabeçalho e rodapé.
23 | DEM-01 | Preparação da demonstração | Parcialmente atendido | E17–29, seed.py e CHECKLIST_ENTREGA.md. Falta ensaio integral na máquina de apresentação. A apresentação em sala não foi verificada.

## Histórico de avaliações

Data: 12/12/2026. Classificação da **base anterior à implementação**, não do estado futuro descrito nos planos. Fontes: [R1](../requisitos_professor/Requisito1.txt), [R2](../requisitos_professor/Requisito2.txt) e solicitação do usuário (U). Evidências de código e comandos: [auditoria](AUDITORIA_INICIAL.md) e [registro](REGISTRO_EXECUCAO.md).

Legenda: **atendido** = evidência suficiente no escopo indicado; **parcialmente atendido** = existe parte, faltam elementos; **não atendido** = ausência constatada no repositório; **não verificado** = depende de inspeção/execução indisponível. P0 = indispensável para segurança, integridade ou avaliação; P1 = entrega e qualidade; P2 = melhoria/opcional. Repetições de R2 foram consolidadas. Exemplos de outros negócios não viraram requisitos do FinTrack.

| ID / fonte | Descrição | Situação atual | Evidência existente | Alteração necessária | Critério de aceitação | Forma de validação | Prioridade |
|---|---|---|---|---|---|---|---|
| BRD-01 R1/R2 | Introdução, objetivo do documento, escopo e problema/oportunidade | parcialmente atendido | README descreve produto/problema, sem BRD | Elaborar BRD com limites explícitos | Quatro itens presentes e coerentes com FinTrack | Revisão do BRD | P0 |
| BRD-02 R1 | Objetivos de negócio | parcialmente atendido | Benefícios genéricos no README | Definir objetivos e indicadores verificáveis | Cada objetivo ligado a critério de sucesso | Revisão e rastreabilidade | P0 |
| BRD-03 R1 | Stakeholders, interesses e responsabilidades | não atendido | Autores citados, sem análise de stakeholders | Mapear usuário, equipe e avaliador; confirmar envolvidos | Papéis/interesses identificados sem inventar participantes | Validação com equipe | P0 |
| BRD-04 R1/R2 | Requisitos de negócio identificados | não atendido | Funcionalidades descritas, sem RB formal | Escrever RB específicos de finanças | RB numerados e ligados a RF/aceite | Revisão cruzada BRD/ERS | P0 |
| BRD-05 R1/R2 | Regras de negócio levantadas | parcialmente atendido | `finance.js`, formulários e totais | Formalizar regras e ambiguidades financeiras | Regras de valores, datas, metas e propriedade aprovadas | Casos de teste ligados a regras | P0 |
| BRD-06 R1 | Fluxos de processo (opcional, recomendado) | parcialmente atendido | README mostra fluxo técnico, não processo de negócio | Fluxograma entrada/consulta/alteração financeira | Processo compreensível com início/fim e exceções | Revisão do fluxograma | P2 |
| BRD-07 R1 | Critérios de sucesso | não atendido | Sem documento específico | Definir critérios mensuráveis, sem inventar resultados | Metas de sucesso e meios de avaliação explícitos | Checklist de aceite | P0 |
| BRD-08 R1 | Entrega do BRD em PDF | não atendido | Só dependência reportlab em docs | Exportar BRD aprovado e revisar PDF | PDF legível, completo e versionado | Abrir e conferir páginas/links | P0 |
| SRS-01 R2 | ERS/SRS com requisitos funcionais | parcialmente atendido | Tabela de funcionalidades no README | RF identificados, atores, fluxos e aceites | Login e três CRUDs rastreáveis | Revisão e testes de aceitação | P0 |
| SRS-02 R2 | ERS com requisitos não funcionais | não atendido | Sem ERS | Especificar segurança, desempenho, disponibilidade, usabilidade e manutenção | Cada RNF tem medida e ambiente de validação | Checklist e medições futuras | P0 |
| PLN-01 R2 | Cronograma de atividades | não atendido | Roteiro de apresentação não é cronograma | Converter proposta relativa em agenda confirmada | Atividades, dependências, esforço e marcos | Revisão do planejamento | P0 |
| PLN-02 R2 | Divisão de tarefas e evidências de execução | não atendido | Sem atribuições comprovadas | Confirmar responsáveis e registrar trabalho real | Tarefas com responsável, estado e evidência | Histórico de tarefas/commits reais | P0 |
| UML-01 R2 | Casos de uso | não atendido | Sem diagrama na base | Atores e casos de uso com fronteira do sistema | Login, CRUDs e consultas representados | Revisão com RF e cenários | P1 |
| UML-02 R2 | Classes | não atendido | JS funcional, sem diagrama | Modelar entidades e responsabilidades | Classes, atributos e relações consistentes | Revisão com código futuro | P1 |
| UML-03 R2 | Entidade-relacionamento | parcialmente atendido | SQL de uma tabela no README | DER completo com proprietário e constraints | DER corresponde às migrações | Comparação com PostgreSQL | P0 |
| UML-04 R2 | Sequência | não atendido | Fluxo ASCII não é sequência | Login, criação autenticada e falhas | Chamadas, respostas e alternativas coerentes | Revisão com API e testes | P1 |
| API-01 R2/U | Backend REST próprio servindo frontend | não atendido | Apenas SDK/serviços de terceiros | API versionada e integração HTTP | Fluxos financeiros funcionam via API própria | Testes API e navegador | P0 |
| API-02 R2 | Tela e lógica de login | não atendido | Perfil fictício e sair com toast | Formulário, estados de erro e sessão | Login válido/inválido e logout demonstráveis | E2E e testes HTTP | P0 |
| SEC-01 R2 | Autenticação segura | não atendido | Sem autenticação | JWT validado, expiração, limites de tentativas | Token inválido/expirado rejeitado | Testes positivos e negativos | P0 |
| SEC-02 R2 | Armazenamento adequado de credenciais | não atendido | Sem usuários/senhas reais | Argon2id, segredo externo, nenhum hash exposto | Banco não contém senha em claro; respostas/logs sem credenciais | Testes e inspeção local controlada | P0 |
| SEC-03 U | Autorização e isolamento de usuários | não atendido | Não há camada própria; RLS remota desconhecida | Escopo obrigatório por usuário autenticado | Usuário B não lê/altera/exclui dados de A | Testes entre dois usuários | P0 |
| CRUD-01 R2 | CRUD completo de transações | parcialmente atendido | Quatro operações SDK em `script.js` | REST próprio, validação, ownership e persistência | Criar/listar/detalhar/editar/excluir e recarregar | Integração com PostgreSQL e E2E | P0 |
| CRUD-02 R2 | CRUD completo de metas | parcialmente atendido | CRUD em memória; storage incompleto | Persistir via API própria | Quatro operações e reload sem perda | Integração e E2E | P0 |
| CRUD-03 R2 | CRUD completo de eventos | parcialmente atendido | CRUD em memória; storage incompleto | Persistir via API própria | Quatro operações e datas mantidas | Integração e E2E | P0 |
| API-03 R2 | Swagger/documentação online de qualidade | não atendido | Sem OpenAPI | Tags, schemas, exemplos, erros, autenticação | Todos os endpoints usados documentados e executáveis | Conferir `/docs` e contrato OpenAPI | P0 |
| TEC-01 R2 | Linguagem livre; preferência C#/.NET | não atendido | Não há backend de negócio próprio | Adotar FastAPI com justificativa ou alternativa aprovada | Backend executável na linguagem escolhida | Build e revisão técnica | P0 |
| ERR-01 R2 | Tratamento elegante de erros/exceções | parcialmente atendido | catch/toast em Supabase/câmbio | Contrato JSON, validação, rollback e estados da UI | 401/404/409/422/500 coerentes, sem stack exposta | Testes de falha/indisponibilidade | P0 |
| TST-01 R2 | Pelo menos cinco casos automatizados | atendido | 12 testes Node executados e aprovados | Preservar; acrescentar testes de backend | Mínimo preservado, sem exclusões para ocultar falhas | `npm.cmd test` e futura suíte backend | P0 |
| TST-02 U | Linha de base pytest existente | não verificado | 16 cenários identificados estaticamente | Executar em ambiente com Python utilizável | Resultado real registrado | `python -m pytest -v` | P1 |
| DB-01 R2 | Banco SQL/noSQL em container Docker | não atendido | Compose só tem web/tests | Serviço PostgreSQL com volume/healthcheck | Dados sobrevivem ao restart do container | Compose e consulta após reinício | P0 |
| DB-02 R2 | Framework ORM | não atendido | SDK não é ORM próprio | SQLAlchemy 2 e migrações Alembic | CRUD usa ORM; schema reproduzível | Integração e migração do zero | P0 |
| ARC-01 R2 | Arquitetura limpa/modular | parcialmente atendido | `finance.js` separado; script monolítico | Separar domínio, casos de uso, infra e HTTP | Regras não dependem de DOM/HTTP; módulos claros | Revisão de dependências e testes | P1 |
| CODE-01 R2 | Clean Code | parcialmente atendido | Funções reutilizadas, mas estado global e código comprimido | Nomes claros, módulos coesos e lint | Novos módulos consistentes e sem duplicação de regras | Revisão e lint | P1 |
| DOC-01 R2 | README com projeto e guia completo | parcialmente atendido | README e scripts existentes | Corrigir links e uso da stack final | Pessoa reproduz instalação/login/testes sem passos ocultos | Ensaio em ambiente limpo | P1 |
| DOC-02 R2 | Documentação de arquitetura/tecnologias e requisitos | parcialmente atendido | README parcial | BRD, ERS, diagramas e decisões alinhados | Documentos descrevem versão implementada | Revisão de rastreabilidade | P1 |
| REP-01 R2 | Código em repositório próprio no GitHub | atendido | Remotes e página pública do repositório informado | Manter entrega final acessível após autorização de publicação | Avaliador acessa versão final identificada | Conferir URL/commit final; propriedade administrativa não auditada | P1 |
| REP-02 R2 | Entrega por link ou arquivo sem dependências desnecessárias | parcialmente atendido | Repositório existente, sem entrega final | Preparar link/tag ou pacote final | Código personalizado e instruções suficientes | Conferir conteúdo entregue | P1 |
| EVD-01 R2 | Evidências profissionais com cabeçalho, rodapé, organização e prints | não atendido | Roteiros, sem documento final | Gerar documento de evidências real após execução | Prints legíveis, comandos/resultados, versão e processo rastreáveis | Revisão visual do documento final | P0 |
| DEM-01 R2 | Demonstração funcional em sala | não verificado | Roteiros da avaliação anterior | Ensaiar solução final e preparar fallback | Login, CRUD, banco, Swagger e testes demonstrados | Ensaio registrado e apresentação real | P0 |
| VAL-01 R2 | Criatividade/inovação valorizadas | parcialmente atendido | Metas, calendário, distribuição e câmbio no código | Preservar diferenciais e demonstrar utilidade | Funcionalidades coerentes além do CRUD básico | Demonstração; pontuação cabe ao professor | P2 |
| U-01 U | Preservar frontend e funcionalidades | parcialmente atendido | Base visual/funcional identificada | Migração incremental com contrato de regressão | Navegação, modais, temas e três CRUDs preservados | E2E e comparação visual | P0 |
| U-02 U | Preservar Docker e CI existentes sempre que possível | parcialmente atendido | Dockerfile/Compose/workflow inspecionados | Acrescentar backend/banco/testes mantendo validações | Suítes antigas e novas passam; demo sobe | CI real e Compose | P1 |

Os sete documentos desta etapa fornecem auditoria e propostas. Não substituem BRD em PDF, ERS aprovada, cronograma com pessoas confirmadas, diagramas finais ou evidências de uma aplicação ainda não implementada.

## Evolução documental após a auditoria

Foram produzidas minutas de [BRD](BRD.md), [ERS/SRS](ERS_SRS.md), [regras](REGRAS_NEGOCIO.md) e [rastreabilidade](RASTREABILIDADE.md). As linhas acima permanecem como fotografia da base auditada. Na situação documental atual, conteúdo de BRD/ERS e cronograma proposto estão parcialmente atendidos: existem minutas, mas faltam revisão/aceite, confirmações e exportação PDF. Não houve evolução de implementação, execução dos novos aceites, diagramas finais ou demonstração nesta etapa.

## Estado após implementação autorizada

Referência: 12/12/2026. Prioridades, critérios completos e fontes continuam nas linhas originais. Evidências executadas estão em [REGISTRO_EXECUCAO](REGISTRO_EXECUCAO.md). “Atendido” abaixo é limitado ao escopo explicitado, sem presumir aprovação do professor ou execução em produção.

| IDs da matriz | Situação atual | Evidência verificável | Alteração/validação restante |
|---|---|---|---|
| BRD-01 a BRD-07 | parcialmente atendido | BRD.md com estrutura, RB, stakeholders por papéis, fluxos e critérios; regras em documento próprio | Revisão/aceite e confirmação de envolvidos; renderizar fluxo |
| BRD-08 | não atendido | Markdown disponível; nenhum PDF final produzido | Exportar e revisar PDF |
| SRS-01, SRS-02 | parcialmente atendido | ERS_SRS.md com 18 RF, 12 RNF e 24 TA | Aceite humano; medir RNFs e reconciliar diagramas finais |
| PLN-01, PLN-02 | parcialmente atendido | PLANEJAMENTO.md relativo e registro de execução real | Confirmar calendário, responsáveis e divisão da equipe |
| UML-01 a UML-04 | parcialmente atendido | Diagramas preliminares em ARQUITETURA_PROPOSTA.md | Finalizar quatro diagramas contra modelo real, inclusive tabelas auxiliares |
| API-01 | atendido no fluxo local testado | FastAPI + src/api.js, auth.js e integração dos três recursos; smoke real Chromium | Repetir na stack PostgreSQL/Compose |
| API-02 | atendido no fluxo local testado | Cadastro/login/logout na UI; testes HTTP e navegador | Revisão de acessibilidade completa pendente |
| SEC-01, SEC-02, SEC-03 | atendido nos cenários automatizados | Argon2id/JWT/versionamento, erros redigidos, rate limit, ownership; testes de tokens, hashes e dois usuários | Concorrência PostgreSQL, HTTPS externo e auditoria ampliada não verificados |
| CRUD-01, CRUD-02, CRUD-03 | parcialmente atendido | Cinco operações REST por entidade, testes HTTP CRUD/ownership; persistência após reload comprovada no navegador | Critério original exige também integração PostgreSQL; repetir ciclos UI completos de metas/eventos |
| API-03 | parcialmente atendido | OpenAPI dos 23 métodos em 14 caminhos; schemas/exemplos/erros/Bearer; Swagger abriu offline no Chromium | Executar manualmente CRUD de cada entidade pelo Swagger na stack final |
| TEC-01 | atendido | Backend Python/FastAPI executado localmente | Nenhuma mudança de stack necessária; professor permite linguagem livre |
| ERR-01 | parcialmente atendido | Handlers 401/404/409/422/429/500/503; testes de redaction, rollback, falha de gravação UI | Indisponibilidade real PostgreSQL e matriz completa de falhas/rede |
| TST-01, TST-02 | atendido localmente | Suítes Node e pytest legadas preservadas; mais de cinco testes de backend; resultados no registro | CI e repetição PostgreSQL pendentes, não alteram evidência local |
| DB-01 | não verificado | Compose PostgreSQL 17, volume, healthcheck, init e migração configurados | Executar Docker, recriar serviços e comprovar persistência |
| DB-02 | parcialmente atendido | SQLAlchemy 2 usado no CRUD; Alembic do zero e check metadata em SQLite; SQL PostgreSQL gerado offline | Executar migração e operações no PostgreSQL |
| ARC-01, CODE-01 | atendido no backend implementado | Camadas proporcionais, regras fora das rotas, domínio sem HTTP/ORM; Ruff passou | Frontend legado segue com estado global e handlers inline; revisão humana recomendada |
| DOC-01 | parcialmente atendido | README refeito com comandos, entidades, endpoints, testes, segurança/importação/backup e limites | Ensaio reproduzível em máquina limpa com Docker |
| DOC-02 | parcialmente atendido | Especificações, arquitetura atualizada, decisões e rastreabilidade | Diagramas/documentos acadêmicos finais |
| REP-01 | parcialmente atendido para esta entrega | Repositório existente; implementação local | Versão final publicada/acessível não comprovada; nenhum push realizado |
| REP-02 | parcialmente atendido | Código e guia local disponíveis | Preparar entrega final após revisão |
| EVD-01 | não atendido no formato final | Registro Markdown de comandos/resultados real | Documento profissional com prints, cabeçalho/rodapé, PDF/DOCX |
| DEM-01 | não verificado | Smoke automatizado não é apresentação em sala | Ensaiar e apresentar solução final |
| VAL-01 | parcialmente atendido | Metas, calendário, distribuição e câmbio preservados | Avaliação de criatividade cabe ao professor |
| U-01 | parcialmente atendido | Frontend mantido, adapter HTTP, CRUDs e reload, assets locais; testes legados | Revisão completa de sete páginas, temas, teclado e mobile |
| U-02 | parcialmente atendido | Docker/tests anteriores preservados, CI ampliada com PostgreSQL/Compose | Build e CI remotos não executados; Pages não suporta backend |

Catálogo fixo (RF10/RN13) foi mantido deliberadamente; não se considera um CRUD de categorias personalizadas implementado. Nenhum banco remoto foi alterado, nenhum dado real importado e nenhum resultado Docker/CI foi inventado.

## Integração do frontend em 13/12/2026

Atualização sobre a tabela anterior. API-01, API-02 e SEC-03 atendidos nos 15 fluxos locais documentados no registro. CRUD-01 a CRUD-03 agora têm ciclo completo comprovado na interface e permanecem parcialmente atendidos pelo critério de PostgreSQL. ERR-01 e U-01 parcialmente atendidos com recuperação de falhas simuladas e temas verificados. Faltam indisponibilidade real do banco e revisão visual e de acessibilidade completa.
