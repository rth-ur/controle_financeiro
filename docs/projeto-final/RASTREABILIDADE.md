# FinTrack — Rastreabilidade de requisitos e aceitação

## Artefatos técnicos finais da versão de 13/12/2026

| Exigência | Artefato atual | Correspondência | Estado |
|---|---|---|---|
| UML-01 | diagramas/01-casos-de-uso.mmd, SVG e PNG | RB01–RB10, RF01–RF17 no escopo real | Produzido e renderizado, revisão acadêmica pendente |
| UML-02 | diagramas/02-classes.mmd, SVG e PNG | Entidades, AuthService, FinanceService e OwnedRepository reais | Produzido e conferido com código |
| UML-03 | diagramas/03-entidade-relacionamento.mmd, SVG/PNG e DICIONARIO_DADOS.md | RF14, RNF03, RN17, metadata ORM e tabela Alembic | Gerado do modelo, banco PostgreSQL em execução não inspecionado |
| UML-04 | diagramas/04-sequencia-login e 05-sequencia-transacao | RF02, RF04, RF05, RF13, RN03, RN04, RN15 | Fontes, SVG e PNG produzidos |
| BRD-06 | diagramas/07-processo-financeiro | RB03, RB07, RF05, RF11 | Processo de registro e consulta representado |
| DOC-02/ARC-01 | DOCUMENTACAO_TECNICA.md e diagramas/06-arquitetura | RNF06, RNF12 | Camadas, fluxo e limitações documentados |
| DB-01/DOC-02 | diagramas/08-implantacao | RNF07, TA22 | Configuração representada, execução ainda não comprovada |
| API-03 | DOCUMENTACAO_API.md e openapi.json | RF18, TA17 | 23 operações exportadas, rotas de documentação verificadas |
| DOC-01 | README.md | RNF07/RNF12 | Windows/Linux, operação, exemplos, problemas comuns e links atualizados |

BRD e ERS revisados para delimitar catálogo fixo, perfil consultável, importação local, recuperação após escrita e funcionalidades demonstrativas. Diagramas preliminares anteriores são históricos. A produção desses artefatos não fecha TA23, que ainda inclui PDF, evidências profissionais completas, pessoas/prazos e apresentação.

## Revisão de testes e segurança de 13/12/2026

TST-01/TST-02 e RNF05 têm 56 Pytest aprovados (40 backend e 16 legados), 12 Node e um roteiro Chromium. TA01–TA18 possuem cenários locais no [relatório](RELATORIO_TESTES.md), sem alegar aceites integrais. RNF01/RNF02 e TA16 receberam provas adicionais de CORS, proteção de configuração, SQL literal e janela de rate limit. TA21 possui lint e formatação aprovados. Cobertura de backend medida em 97,40% das instruções e 80,68% das ramificações. A cobertura não inclui CLI, migrações ou frontend.

DB-01, DB-02 no PostgreSQL e TA22 permanecem não comprovados em execução Docker. O pipeline foi ampliado, sem evidência de execução remota. Catálogos seguem RN13 e não incluem CRUD de categorias personalizadas. [Revisão de segurança](REVISAO_SEGURANCA.md), [qualidade](REVISAO_QUALIDADE.md) e [evidências](evidencias/manifest.json) documentam limites e versão testada.

> As tabelas 1 e 2 preservam o contrato planejado. A seção 4 registra implementação e validação atuais, com limites por teste de aceitação.

Versão 0.1 — referência: 12/12/2026. Esta tabela relaciona a especificação futura, não comprova execução. Origem: [Requisito1](../requisitos_professor/Requisito1.txt), [Requisito2](../requisitos_professor/Requisito2.txt), [matriz inicial](MATRIZ_REQUISITOS.md) e solicitação do usuário (U). Identificadores de professor abaixo são os IDs de decomposição criados na matriz, não códigos fornecidos pelo professor.

Definições: RB em [BRD](BRD.md), RN em [regras](REGRAS_NEGOCIO.md), RF/RNF e TA em [ERS/SRS](ERS_SRS.md). A01–A12 referem-se ao [planejamento](PLANEJAMENTO.md). Todos os TA são **planejados/não executados nesta etapa**. “N/A” indica que uma exigência documental/técnica não possui regra de negócio direta; não se inventa uma regra financeira para preencher a célula.

## 1. Exigências do professor

| Requisito do professor / origem | Requisito de negócio | RF ou RNF | Regra de negócio | Implementação ou artefato previsto | Teste de aceitação |
|---|---|---|---|---|---|
| BRD-01 — introdução, objetivo, escopo, problema (R1/R2) | RB01 a RB10 | RNF12 | N/A — contexto | BRD seções 1–4; revisão A01 | TA23 |
| BRD-02 — objetivos (R1) | RB01 a RB10 | RNF12 | N/A — objetivos | OB01–OB06 e CS01–CS08 no BRD | TA23 |
| BRD-03 — stakeholders (R1) | RB10 | RNF12 | N/A — governança | BRD seção 6, confirmar papéis/pessoas em A01 | TA23 |
| BRD-04 — requisitos de negócio (R1/R2) | RB01 a RB10 | RF01 a RF18, RNF01 a RNF12 | RN01 a RN20 | BRD seção 7 e ERS, A01/A02 | TA23 e aceites funcionais associados |
| BRD-05 — regras de negócio (R1/R2) | RB01 a RB09 | RF01 a RF17 | RN01 a RN20 | Catálogo RN e validações, A01/A04–A08 | TA01 a TA14, TA16, TA18 a TA20 |
| BRD-06 — fluxos opcionais recomendados (R1) | RB01, RB03, RB05, RB06, RB08 | RF01, RF02, RF05, RF07, RF08, RF17 | RN03, RN15, RN18 | FP01–FP04 no BRD; fluxograma a renderizar | TA23 |
| BRD-07 — critérios de sucesso (R1) | RB01 a RB10 | RNF12 | RN20 | CS01–CS08 e resultados reais futuros | TA23 |
| BRD-08 — BRD PDF (R1) | RB10 | RNF12 | N/A — formato | Exportação/revisão do BRD, A11 | TA23 |
| SRS-01 — requisitos funcionais (R2) | RB01 a RB10 | RF01 a RF18 | RN01 a RN20 | ERS com contratos e aceites, A01/A02 | TA23 |
| SRS-02 — requisitos não funcionais (R2) | RB01, RB02, RB07, RB08, RB09, RB10 | RNF01 a RNF12 | RN02, RN04, RN05, RN15, RN20 | ERS seção 5 e evidências de qualidade | TA12 a TA17, TA19 a TA24 |
| PLN-01 — cronograma (R2) | RB10 | RNF12 | N/A — processo | Planejamento relativo convertido em agenda confirmada, A01 | TA23 |
| PLN-02 — divisão/evidências de tarefas (R2) | RB10 | RNF12 | N/A — processo | Responsáveis confirmados e registro real por atividade | TA23 |
| UML-01 — casos de uso (R2) | RB01 a RB09 | RF01 a RF17, RNF12 | RN03, RN04, RN12 | Diagrama formal de atores/casos, A02; revisão A11 | TA23 |
| UML-02 — classes (R2) | RB03, RB05, RB06, RB10 | RF05, RF07, RF08, RNF06, RNF12 | RN05, RN10, RN11, RN17 | Classes de domínio/serviços e relações, A02 | TA21, TA23 |
| UML-03 — entidade-relacionamento (R2) | RB02, RB08 | RF04, RF14, RNF03, RNF12 | RN04, RN05, RN17 | DER User/Transaction/Goal/CalendarEvent, A02/A04 | TA14, TA23 |
| UML-04 — sequência (R2) | RB01, RB03, RB08 | RF02, RF05, RF13, RNF12 | RN03, RN15 | Sequências de login, CRUD e falhas, A02 | TA23 |
| API-01 — backend REST próprio (R2/U) | RB03, RB05, RB06, RB08 | RF05, RF07, RF08, RF14 | RN04, RN15 | FastAPI e adaptador frontend, A03/A06/A07 | TA05, TA06, TA07, TA14 |
| API-02 — tela/lógica login (R2) | RB01 | RF01, RF02, RF03 | RN01, RN02, RN03 | Rotas de auth e tela, A05/A07 | TA01, TA02, TA03 |
| SEC-01 — autenticação segura (R2) | RB01, RB02 | RF02, RF03, RNF01, RNF02 | RN03, RN04 | JWT, verificação de usuário e rate limit, A05 | TA03, TA04, TA16 |
| SEC-02 — credenciais adequadas (R2) | RB01 | RF01, RNF01 | RN02 | Argon2id e configuração externa, A05 | TA16 |
| CRUD-01 — CRUD transações (R2) | RB03, RB04 | RF05, RF06, RF10 | RN05, RN06, RN13, RN16 | ORM/repositório/serviço/rotas de transações, A04/A06 | TA05, TA09, TA10, TA11 |
| CRUD-02 — CRUD metas (R2) | RB05 | RF07 | RN10, RN12, RN16 | ORM/repositório/serviço/rotas de metas, A04/A06 | TA06, TA11 |
| CRUD-03 — CRUD eventos (R2) | RB06 | RF08, RF09 | RN08, RN11, RN12, RN16 | ORM/repositório/serviço/rotas de eventos, A04/A06 | TA07, TA11 |
| API-03 — Swagger bem documentado (R2) | RB10 | RF18 | RN03, RN14, RN15 | OpenAPI com exemplos/erros/security, A06 | TA17 |
| TEC-01 — linguagem livre, preferência .NET (R2) | RB10 | RNF06, RNF07 | N/A — tecnologia | FastAPI proposto com justificativa técnica existente, A03 | TA21, TA22 |
| ERR-01 — erros/exceções (R2) | RB08, RB09 | RF13, RNF04 | RN14, RN15 | Handlers, rollback e mensagens UI, A06/A07 | TA11, TA13, TA17 |
| TST-01 — mínimo cinco testes (R2) | RB10 | RNF05 | RN01 a RN20 conforme cenário | Preservar Node/pytest e adicionar backend, A04–A09 | TA15 |
| DB-01 — banco em Docker (R2) | RB08, RB10 | RF14, RNF03, RNF07 | RN15 | PostgreSQL/volume/healthcheck, A03/A04 | TA14, TA22 |
| DB-02 — ORM (R2) | RB08, RB10 | RF14, RNF03, RNF06 | RN05, RN15, RN17 | SQLAlchemy/Alembic e constraints, A04 | TA14, TA21 |
| ARC-01 — arquitetura limpa/modular (R2) | RB10 | RNF06 | N/A — organização técnica | Camadas/portas/composição, A02/A03 | TA21 |
| CODE-01 — Clean Code (R2) | RB10 | RNF06 | N/A — qualidade de código | Lint, nomes claros e revisão, A03–A10 | TA21 |
| DOC-01 — README completo (R2) | RB10 | RNF07, RNF12 | N/A — guia | Instalação, configuração, execução/testes e limites, A11 | TA22, TA23 |
| DOC-02 — documentação de requisitos/arquitetura/tecnologias (R2) | RB10 | RNF12 | RN01 a RN20 | BRD/ERS/diagramas/decisões atualizados, A11 | TA23 |
| REP-01 — repositório GitHub próprio (R2) | RB10 | RNF12 | N/A — entrega | Versão final acessível após publicação autorizada | TA23 |
| REP-02 — link ou pacote sem dependências desnecessárias (R2) | RB10 | RNF12 | N/A — entrega | Link/versão identificada ou pacote revisado, A12 | TA23 |
| EVD-01 — documento profissional de evidências (R2) | RB10 | RNF12 | RN20 | Cabeçalho, rodapé, prints, comandos, resultados e processo reais, A11 | TA23 |
| DEM-01 — demonstração funcional (R2) | RB01 a RB10 | RF01 a RF18, RNF12 | RN01 a RN20 | Ensaio com dados sintéticos e apresentação, A12 | TA23 e cenários funcionais |
| VAL-01 — criatividade valorizada (R2) | RB05, RB06, RB07, RB09 | RF07, RF09, RF11, RF12, RF15 | RN10, RN11, RN19 | Preservar metas/calendário/distribuição/câmbio sem inventar recursos | TA06, TA07, TA08, TA20; nota cabe ao professor |

## 2. Complementos do usuário e do domínio observado

| Origem complementar | RB | RF/RNF | RN | Implementação prevista | Aceite |
|---|---|---|---|---|---|
| U / SEC-03 — isolamento financeiro | RB02 | RF04, RNF02 | RN04 | Filtro obrigatório por proprietário, A05/A06 | TA04 |
| U — categorias conforme modelo | RB04 | RF10 | RN13 | Catálogo fixo somente leitura e classificação, A06; personalização não aprovada | TA10 |
| U — precisão/saldo/indicadores | RB03, RB07 | RF05, RF11, RF12, RNF03 | RN05, RN06, RN07, RN09 | Decimal, agregados e período explícito, A04/A06/A08 | TA08, TA09, TA11 |
| U-01 — preservar frontend | RB09 | RF15, RF16, RNF08 | RN19, RN20 | Integração incremental e correções justificadas, A07 | TA19, TA20 |
| U-02 — preservar Docker/CI | RB10 | RNF05, RNF07, RNF11 | N/A — infraestrutura | Ampliar Compose/workflow sem retirar verificações, A10 | TA15, TA22 |
| U / TST-02 — baseline pytest | RB10 | RNF05 | N/A — verificação | Preparar ambiente e executar suite ainda bloqueada, A03 | TA15 |
| U — migração de storage/Supabase | RB08 | RF14, RF17 | RN17, RN18 | API como fonte e importador controlado, A08 | TA14, TA18 |
| U — execução previsível e desempenho | RB07, RB09 | RNF09, RNF10 | RN07, RN19 | Medição em ambiente confirmado e assets locais, A09/A10 | TA20, TA22, TA24 |

## 3. Cobertura e evidências

Os dez RB estão decompostos na matriz da ERS. Todos os RF/RNF possuem TA associado; todas as RN têm origem/estado e aceite no catálogo. Requisitos documentais não passam a “atendidos” por constarem nesta tabela: BRD PDF, diagramas finais, divisão confirmada, evidências e demonstração ainda dependem de trabalho posterior.

Para cada TA, registrar futuramente: requisito(s), commit, ambiente, executor confirmado, comando/ação, resultado esperado/obtido, status (aprovado/reprovado/bloqueado/não executado) e link da evidência sem credenciais. Falhas impedem aceite do requisito afetado; exceções exigem decisão explícita, não remoção do teste. Exemplos de outros temas e pedidos/clientes em R1 não foram transformados em requisitos do FinTrack.

## 4. Implementação e evidências locais

Ambiente: Windows, Python 3.13.5, Node 24.16.0, SQLite temporário e Chromium headless instalado pelo Playwright. Executor técnico: assistente nesta sessão, sem atribuir contribuição a integrantes. Nenhum commit foi criado pelo assistente; estado local inclui commit `cc71641` já encontrado durante o trabalho e alterações posteriores não publicadas. Comandos/resultados: [registro](REGISTRO_EXECUCAO.md). Não há execução PostgreSQL/Docker/CI remoto comprovada.

| Professor / usuário | RB | RF/RNF | RN | Implementação efetiva | Validação e limite |
|---|---|---|---|---|---|
| API-02, SEC-01/02 | RB01 | RF01–RF03, RNF01 | RN01–RN03 | `application/auth.py`, `infrastructure/security.py`, `src/auth.js`, `src/api.js` | TA01/02: cadastro/login HTTP e browser aprovados; TA03: tokens inválidos/expirados/revogados e reload/logout testados; expiração automática UI por relógio não ensaiada integralmente |
| SEC-03 | RB02 | RF04, RNF02 | RN04 | `OwnedRepository`, dependência `current_user` | TA04 aprovado para leitura/lista/alteração/exclusão dos três recursos e dados privados nos agregados nos cenários API |
| CRUD-01 | RB03 | RF05, RF06 | RN05–RN08, RN14–RN17 | `models.Transaction`, `FinanceService`, rotas e adaptador frontend | TA05/09: CRUD, filtros, 105 registros e paginação testados; browser cria/edita/exclui/recarrega; PostgreSQL pendente |
| CRUD-02 | RB05 | RF07 | RN10, RN12, RN16 | `models.Goal`, DTOs e serviço/rotas | TA06: CRUD API, progresso acima do alvo e criação/reload browser testados; ciclo inteiro na UI pendente |
| CRUD-03 | RB06 | RF08, RF09 | RN08, RN11, RN12, RN16 | `models.CalendarEvent`, DTOs, rotas e calendário | TA07 parcial: CRUD API e criação/reload browser; navegação de todos os limites de calendário ainda não coberta |
| Catálogos / domínio | RB04 | RF10 | RN13 | `domain/rules.py`, `/catalogs`, CHECKs | TA10 parcial: catálogo e rejeição de mutação/códigos testados; mudança de categoria e distribuição em UI exige ensaio |
| Indicadores / valores | RB03, RB07 | RF11, RF12, RNF03 | RN05–RN09, RN20 | `application/finance.py`, Decimal, resumo real integrado | TA08/09: soma exata, saldo, histórico, percentuais e independência de paginação testados; mutações refletem no browser |
| ERR-01, SEC-02 | RB08, RB09 | RF13, RNF04 | RN14, RN15 | schemas, handlers, rollback, `saving()` | TA11 parcial amplo: inválidos e PATCH protegidos testados; TA12 parcial: XSS em descrição no browser; TA13 parcial: 500/503 redigidos, rollback e formulário preservado em 503; falha real PostgreSQL/timeout e todos os campos XSS pendentes |
| DB-01/02 | RB08 | RF14, RNF03, RNF07 | RN15, RN17 | ORM, revisão Alembic 0001, Compose/volume | TA14 parcialmente aprovado: migração SQLite/metadata/FK/CHECK/readiness e reload; reinício PostgreSQL e volume não verificados |
| Segurança | RB01, RB02 | RNF01, RNF02 | RN02–RN04 | Argon2id, JWT e LoginBucket persistente | TA16 parcial: hash, JWT, respostas e sexta falha testados; limite IP sob carga/concorrência, deploy HTTPS e auditoria de logs completa pendentes |
| API-03 | RB10 | RF18 | RN03, RN14, RN15 | OpenAPI/Bearer, exemplos e Swagger local | TA17 parcial: contrato automatizado e página offline verificados; CRUD completo via UI Swagger ainda não executado |
| Migração controlada | RB08 | RF17 | RN17, RN18 | `application/importing.py`, `backend/import_data.py` | TA18: dry-run, inválido, idempotência, IDs duplicados e rollback testados com dados sintéticos; CLI/container e dados reais não executados |
| U-01, VAL-01 | RB09 | RF15, RF16, RNF08, RNF10 | RN19, RN20 | Frontend preservado; preferências somente; câmbio legado; assets locais | TA19 parcial: reload, identidade, largura 390 e XSS; faltam matriz visual/teclado/contraste. TA20 parcial: testes legados de câmbio com transporte simulado e fluxos centrais sem chamadas externas; consulta real de câmbio não executada |
| TST-01/02, U-02 | RB10 | RNF05, RNF11 | N/A | `backend/tests`, testes legados e workflow | TA15 aprovado localmente; CI remoto e PostgreSQL não executados |
| ARC-01, CODE-01, TEC-01 | RB10 | RNF06 | N/A | Módulos proporcionais, ORM e Ruff | TA21: lint e revisão estrutural realizados; revisão humana pendente |
| DB-01, DOC-01, U-02 | RB08, RB10 | RNF07, RNF10, RNF11 | RN15, RN19 | Compose, README, papéis separados e assets | TA22 bloqueado no ambiente: Docker ausente; não se comprovou build, restauração nem execução limpa offline |
| BRD/SRS/PLN/UML/DOC/REP/EVD/DEM | RB10 | RNF12 | RN20 | Documentação Markdown atualizada | TA23 não concluído: PDF/DOCX, diagramas finais, pessoas/prazo, evidências profissionais, publicação e apresentação pendentes |
| Desempenho | RB07, RB09 | RNF09 | RN07 | Consultas por owner/data e paginação | TA24 não executado; não há medições p95 nem ambiente de carga confirmado |

Cobertura de um cenário não equivale ao aceite completo do TA. Estados parciais não são convertidos em aprovação por contagem de testes. As estimativas de desempenho da ERS continuam metas, não resultados.

## Integração do frontend em 13/12/2026

A07/A09 — scripts/smoke_browser.py amplia a seção 4. RF01–04 (TA01–04) incluem login inválido, logout pelo menu, 401 simulado e isolamento com duas contas. RF05, RF07–12 (TA05–08 e TA10) incluem CRUD visual dos três recursos, classificação pelo catálogo e conferência do saldo e da distribuição. RF13–14 e RF16 (TA12–14 e TA19) incluem recuperação após leitura interrompida, recarga, temas e texto HTML. Resultados e limites por cenário no [registro](REGISTRO_EXECUCAO.md).
