# Registro de execução — auditoria FinTrack

## Documentação técnica e diagramas em 13/12/2026

Produzidos DOCUMENTACAO_TECNICA.md, DOCUMENTACAO_API.md, DICIONARIO_DADOS.md e openapi.json. Scripts export_documentation.py e render_diagrams.py permitem regeneração. OpenAPI obtido da fábrica real via TestClient, sem banco remoto, com 14 caminhos e 23 operações. GET /docs e bundle local retornaram 200. Limitadores de schema automático foram documentados sem inventar comportamento.

Oito fontes Mermaid criadas e renderizadas em SVG e PNG por Mermaid CLI 11.12.0 usando Chromium Playwright local. Comando executado `python -m scripts.render_diagrams` com interpretador .venv, exit 0, oito pares exportados. Comando de exportação `python -m scripts.export_documentation`, exit 0. Inspeção visual realizada em DER, classes, casos de uso e sequência de criação. Nenhum diagrama contém Category, serviço de notificação ou infraestrutura remota inexistentes. Implantação é configuração, sem homologação Docker.

README ampliado com exemplos PowerShell, comandos Linux, troubleshooting, contribuição e referências. BRD/ERS e rastreabilidade conciliados com o código. Não houve alteração do runtime nesta etapa, nem repetição de resultados antigos como se fossem testes novos. PDF/DOCX acadêmicos continuam pendentes. Instalação do renderizador em cache exibiu depreciação Puppeteer, sem impedir exportação. Uma leitura de arquivo falhou por criação de processo Windows (1909) e foi concluída com execução autorizada fora do sandbox.

## Revisão de qualidade de 13/12/2026

Executada coleta real por scripts/collect_quality_evidence.py, com resultados em evidencias/ e análise em RELATORIO_TESTES.md, REVISAO_SEGURANCA.md e REVISAO_QUALIDADE.md. Resultado de 56 Pytest, 12 Node e um roteiro browser aprovados. Cinco novos testes cobrem regras puras, configuração, CORS, SQL literal/recurso inexistente e expiração do bloqueio. Cobertura medida, dependências auditadas e pipeline ampliado. Docker indisponível, nenhum banco remoto utilizado e nenhum CI remoto declarado aprovado. Alterações anteriores do frontend preservadas.

> Histórico cumulativo. As etapas de auditoria/especificação abaixo ocorreram sem alteração de aplicação. A implementação posteriormente autorizada e suas verificações estão registradas na última seção.

Data da sessão: 12/12/2026, referência America/Sao_Paulo. Diretório: `D:\GitHub\controle_financeiro`. Shell: PowerShell. Commit-base: `ba699c6998604fde8a913900f8ba1caf532dc5e0`. Horários e duração total não foram medidos; não são inferidos dos tempos dos subprocessos.

## Escopo efetivamente executado

Inspeção local de código, requisitos, testes, infraestrutura e documentação; testes Node; tentativas de Python/Docker; experimentos locais com mocks; consulta de documentação técnica pública; produção dos sete Markdown pedidos. Não houve alteração de código da aplicação, instalação de dependências do projeto, migração, acesso aos dados remotos, push, merge ou deploy.

## Descoberta e leitura

Comandos de inventário e identificação executados:

```powershell
Get-Location
git status --short
rg --files -g AGENTS.md -g '*Requisito*' -g package.json -g '*lock*' -g '*docker*' -g '*Docker*' -g '*README*' -g '*config*' -g '*.yml' -g '*.yaml'
rg --files --hidden -g '!.git' -g '!node_modules' -g '!package-lock.json'
git ls-files
git rev-parse HEAD
git remote -v
Get-Content docs/Requisito1.txt -Encoding utf8
Get-Content docs/Requisito2.txt -Encoding utf8
```

Resultados: árvore inicial limpa; requisitos localizados em `docs/` e lidos integralmente; dois remotes (`origin` e `meu-repo`) para `https://github.com/rth-ur/controle_financeiro.git`. Não foi encontrado AGENTS.md pelo inventário local; as instruções AGENTS fornecidas na conversa foram consideradas.

Foram lidos com `Get-Content`, por inteiro ou em blocos com `Select-Object`, e pesquisados com `rg -n`: `package.json`, `README.md`, `src/finance.js`, `src/script.js`, `src/index.html`, `src/style.css`, os três arquivos de testes, Dockerfile, Compose, workflow, requirements, pytest.ini, arquivos ignore, documentação e scripts de apresentação e index raiz. Pesquisas focaram funções, chamadas de API/storage, pontos de HTML, autenticação, scripts externos e responsividade. A linha da chave Supabase não foi reproduzida: um comando Node leu somente sua classificação e imprimiu os booleanos `supabaseKeyPresent: true`, `publishablePrefix: true`, além da contagem de linhas.

Skills consultadas: `C:/Users/arthu/.agents/skills/unslop/SKILL.md` e `C:/Users/arthu/.codex/skills/.system/skill-installer/SKILL.md`. `unslop` já estava disponível; não foi reinstalada nem aplicado redesign. A instrução de instalação recebida não gerou mudança no ambiente global nesta auditoria.

## Linha de base real

| Comando executado | Resultado observado | Interpretação |
|---|---|---|
| `node --version` | `v24.16.0` | Node disponível |
| `npm.cmd run check` | Concluído sem erro; grupo terminou com código 0 | `node --check` aprovado para finance.js e script.js |
| `npm.cmd test` | 12 testes, 12 aprovados, 0 falhas, 0 cancelados/ignorados; código 0 | Linha de base Node aprovada |
| `python --version` | Falha ao executar python.exe: acesso ao arquivo não permitido pelo sistema | Versão Python não determinada |
| `python -m pytest -v -p no:cacheprovider` | Mesma falha, antes de iniciar pytest; grupo código 1 | Suíte não executada, não “testes falharam” |
| `py --version` | Falha ao executar py.exe: acesso ao arquivo não permitido pelo sistema | Launcher também indisponível |
| `py -m pytest -v -p no:cacheprovider` | Mesma falha antes do pytest | Suíte não executada |
| `docker --version` | Comando não reconhecido | Docker indisponível no PATH |
| `docker compose version` | Comando não reconhecido | Versão Compose não determinada |
| `docker compose config --quiet` | Comando não reconhecido | Configuração não validada pelo Compose |
| `docker info --format '{{.ServerVersion}}'` | Comando não reconhecido | Daemon não consultado |
| `Test-Path .venv/Scripts/python.exe` | `False` | Sem ambiente virtual nesse caminho |
| `Get-Command py,python,python3,docker -ErrorAction SilentlyContinue` | Aliases WindowsApps para py/python/python3; Docker ausente | Não comprova runtime Python instalado |
| `Test-Path 'C:/Program Files/Docker/Docker/resources/bin/docker.exe'` | `False` | Docker também não encontrado nesse caminho usual |
| Listagem de `C:/Users/arthu/AppData/Local/Programs/Python` | Sem itens retornados | Não foi encontrado runtime nesse local |

Alguns comandos foram agrupados no mesmo processo PowerShell. O código de saída do grupo não representa todos os comandos: a indisponibilidade de Docker e `py` ocorreu mesmo em grupos que terminaram com código 0 após outra leitura bem-sucedida. A tabela registra as mensagens individuais, não deduz aprovação do exit code final.

Resumo real do Node:

```text
CT01 saldo vazio e saldo negativo: aprovado
CT02 soma monetaria em centavos e valores do banco: aprovado
CT03 transacao valida: aprovado
CT04 descricao e tipo obrigatorios: aprovado
CT05 valores invalidos: aprovado
CT06 integracao do adaptador com transporte simulado: aprovado
CT07 falha HTTP: aprovado
CT08 rede e timeout propagados: aprovado
CT09 JSON invalido: aprovado
CT10 campos ausentes e cotacoes invalidas: aprovado
CT11 conversao direta, inversa, cruzada e mesma moeda: aprovado
CT12 conversao rejeita valor ou moeda invalidos: aprovado
tests 12; pass 12; fail 0; cancelled 0; skipped 0; todo 0
duration_ms 118.0107
```

Essa saída é um resumo transcrito do resultado da ferramenta, não um arquivo bruto de CI. Não mede cobertura ou desempenho da aplicação. Os 16 casos pytest foram contados pela inspeção das parametrizações, não pela execução.

## Experimentos adicionais sem alterar arquivos

Foi usado `tests/run_app.cjs`, que executa funções reais com DOM/storage simulados e sem startup/rede. Substituições abaixo existem só no sandbox em memória. Não são testes de navegador nem casos novos gravados no repositório.

### Persistência de meta

Comando executado:

```powershell
@'
renderGoals=()=>{}; closeGoalModal=()=>{}; toast=()=>{}; GOALS=[]; document.getElementById('g-nome').value='Auditoria'; document.getElementById('g-alvo').value='100'; submitGoal(); ({created:GOALS.length,persisted:localStorage.getItem(STORAGE_KEYS.goals)});
'@ | node tests/run_app.cjs
```

Resultado: `{"created":1,"persisted":null}`. A criação não gravou a chave. Confirma a ausência de chamada de persistência identificada no código; não substitui teste de reload em navegador.

### Persistência de evento e limitação do mock

Primeiro comando executado:

```powershell
@'
renderCal=()=>{}; closeCalModal=()=>{}; toast=()=>{}; CEVS=[]; selEvT_='fixo'; document.getElementById('ev-tit').value='Auditoria'; document.getElementById('ev-dat').value='2026-12-12'; submitCal(); ({created:CEVS.length,persisted:localStorage.getItem(STORAGE_KEYS.cevs)});
'@ | node tests/run_app.cjs
```

Resultado: `TypeError: Cannot read properties of undefined (reading 'remove')`, em `submitCal`, linha 652. Causa: mock existente não define `classList` nesse elemento. Isso não comprova falha de `classList` no navegador real. Foi adicionado apenas esse membro ao mock em memória e repetido:

```powershell
@'
renderCal=()=>{}; closeCalModal=()=>{}; toast=()=>{}; CEVS=[]; selEvT_='fixo'; document.getElementById('ev-tit').classList={remove(){}}; document.getElementById('ev-tit').value='Auditoria'; document.getElementById('ev-dat').value='2026-12-12'; submitCal(); ({created:CEVS.length,persisted:localStorage.getItem(STORAGE_KEYS.cevs)});
'@ | node tests/run_app.cjs
```

Resultado: `{"created":1,"persisted":null}`, sem erro. A gravação imediata não ocorreu.

### Colisão de identificador

```powershell
@'
renderGoals=()=>{}; closeGoalModal=()=>{}; toast=()=>{}; GOALS=[{id:400,nome:'Existente',alvo:100,atual:0}]; document.getElementById('g-nome').value='Nova'; document.getElementById('g-alvo').value='100'; submitGoal(); GOALS.map(g=>g.id);
'@ | node tests/run_app.cjs
```

Resultado: `[400,400]`, sem erro. Cenário simula dado previamente carregado com id 400; `nextId` inicial não é reconciliado com registros existentes. Não foram acessados dados do usuário para isso.

## Fontes públicas consultadas

Consultas somente de leitura, para fundamentar a proposta tecnológica e a distinção entre chave pública e autorização:

- [FastAPI — JWT e hashing](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/).
- [SQLAlchemy 2 — Session Basics](https://docs.sqlalchemy.org/en/20/orm/session_basics.html).
- [OWASP — Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
- [Supabase — API keys](https://supabase.com/docs/guides/getting-started/api-keys).
- [Alembic — documentação](https://alembic.sqlalchemy.org/en/latest/).
- [Repositório informado](https://github.com/rth-ur/controle_financeiro).

Não foram executados testes contra Supabase, AwesomeAPI ou GitHub Actions. Não houve varredura CVE, auditoria de histórico Git para segredos ou comprovação de políticas remotas. Não foram instalados Python/Docker para contornar a limitação; isso permanece como pré-requisito operacional.

## Artefatos desta etapa

Todos em `docs/projeto-final/`:

1. `AUDITORIA_INICIAL.md`: fatos, evidências, limites e diagnóstico.
2. `MATRIZ_REQUISITOS.md`: rastreabilidade das exigências com estados e aceites.
3. `PLANO_IMPLEMENTACAO.md`: fases, migração, regressão e entrega futura.
4. `ARQUITETURA_PROPOSTA.md`: stack, camadas, dados, API, segurança e diagramas preliminares.
5. `RISCOS_E_DECISOES.md`: riscos, decisões e pontos pendentes.
6. `PLANEJAMENTO.md`: atividades, dependências, esforço, marcos e papéis a confirmar.
7. `REGISTRO_EXECUCAO.md`: este registro.

Escrita realizada por `apply_patch`, limitada a esses documentos. Validação final executada:

| Comando/verificação | Resultado real |
|---|---|
| `git status --short` | Somente `?? docs/projeto-final/` |
| `git diff --exit-code` | Sem diferenças em arquivos rastreados |
| `git diff --check` | Sem problemas em diferenças rastreadas; não cobre os novos Markdown ainda não rastreados |
| `Get-ChildItem docs/projeto-final` | Sete Markdown presentes e não vazios |
| Script Node via stdin: enumeração de documentos e verificação dos destinos Markdown relativos com `fs.existsSync` | `documents: 7`, `brokenLocalLinks: []`, código 0 |

O script de links não verifica disponibilidade HTTP nem renderização dos diagramas. Os diagramas são preliminares e não foram renderizados nesta etapa. Código, configurações e requisitos originais permaneceram iguais ao commit-base. Implementação permanece aguardando autorização expressa do usuário.

## Etapa posterior — especificação de negócio e software

Referência: 12/12/2026. Autorização recebida: elaborar documentos e atualizar planejamento/decisões; sem implementar backend. Estado encontrado no início: exclusões rastreadas de `docs/Requisito1.txt` e `docs/Requisito2.txt`, e diretórios não rastreados `docs/requisitos_professor/` e `docs/projeto-final/`. A reorganização já estava presente; não foi realizada nem revertida nesta etapa.

Comandos realizados: `git status --short`, `rg --files docs`, `Get-Content` dos dois requisitos no caminho atual e de todos os sete documentos iniciais; leituras em blocos para evitar truncamento; `rg -n` em `src/index.html`, `src/script.js` e `src/finance.js` para confirmar categorias/métodos e regras existentes. A primeira tentativa de leitura nos caminhos antigos retornou arquivo não encontrado; a leitura posterior em `docs/requisitos_professor/` foi concluída. Não há bloqueio de acesso aos requisitos.

Produzidos: BRD.md, ERS_SRS.md, REGRAS_NEGOCIO.md e RASTREABILIDADE.md. Atualizados planejamento, plano de implementação, riscos/decisões e referências da arquitetura/matriz. Links dos requisitos na auditoria/matriz foram atualizados sem apagar o contexto histórico. Escritas por `apply_patch` e script Node limitaram-se a `docs/projeto-final/`.

Conteúdo proposto: dez RB, vinte RN, dezoito RF, doze RNF e vinte e quatro TA. Limites novos são propostas de especificação; não são funcionalidades existentes ou decisões aprovadas pelo professor. Categorias continuam catálogo fixo, com personalização pendente. Nomes, atribuições individuais, prazo e ambiente de desempenho não foram inventados.

Os testes de aplicação não foram repetidos porque não houve mudança de código. Os TA novos permanecem não executados. PDF/DOCX não foram gerados; o fluxograma Mermaid não foi renderizado. A validação desta etapa é documental: arquivos presentes, links locais válidos, IDs e referências consistentes e ausência de alterações de aplicação.

Resultados da validação documental executada via Node em stdin: 11 Markdown presentes; definições únicas identificadas de 10 RB, 20 RN, 18 RF, 12 RNF e 24 TA; nenhum link local quebrado, referência de ID inexistente ou bloco de código sem fechamento encontrado. Todos os RF/RNF aparecem na rastreabilidade. Essa checagem estrutural não certifica renderização de PDF nem substitui revisão humana dos requisitos.

`git diff --exit-code -- src tests Dockerfile compose.yaml .github package.json README.md` não apresentou diferenças. `git diff --name-only` listou apenas os dois caminhos antigos dos requisitos já ausentes no início; `git status --short` manteve essas exclusões e os dois diretórios documentais não rastreados. Nenhuma alteração de código, banco remoto ou publicação foi realizada.

## Implementação do backend e integração autorizadas

Referência da sessão: 12/12/2026, America/Sao_Paulo. O usuário solicitou expressamente implementar o planejamento e integrar o frontend preservado. Também foi lido o texto anexado com a mesma solicitação. Essa autorização supera a restrição de não implementar das etapas anteriores; não representa aprovação acadêmica nem autorização para dados remotos/publicação.

Foram lidos integralmente os dois requisitos originais, auditoria, plano, arquitetura, BRD, ERS, regras e rastreabilidade. As fontes mantêm linguagem backend livre e exigem BRD PDF, diagramas, evidências profissionais e apresentação, que não são considerados entregues apenas pelo código.

### Ambiente e limites

- Workspace `D:\GitHub\controle_financeiro`, Windows/PowerShell; Node 24.16.0 e Python 3.13.5 pelo runtime uv local. `.venv` e caches foram criados dentro do workspace. O impedimento Python da auditoria inicial foi superado com esse interpretador já disponível.
- Docker não foi encontrado por `Get-Command docker` nem nos locais usuais inspecionados; PostgreSQL local também não foi localizado. Nenhum serviço remoto foi usado como substituto.
- Dependências Python foram resolvidas e instaladas com uv, com cache local e acesso de rede autorizado para download público. Primeira tentativa sem acesso de rede falhou; a tentativa autorizada concluiu. Arquivos `.txt` fixam versões; `.in` registram dependências diretas.
- Playwright 1.66.0/Chromium headless foram instalados em `.cache/browsers`. Testes de navegador usam SQLite temporário, porta loopback aleatória, dados sintéticos e bloqueio de requests externas.
- Durante o trabalho, `git log` passou a apresentar `cc71641` (“Implementações”) como HEAD, contendo parte do código. O assistente não executou commit, push, merge ou force push. O diff final contra esse HEAD não representa sozinho toda a implementação desta sessão; arquivos já presentes também foram revisados/testados.

### Alterações realizadas

Backend em `backend/app`: configuração validada, domínio, infraestrutura SQLAlchemy, repositórios com escopo obrigatório de proprietário, serviços, schemas/rotas e tratamento central de exceções. Entidades User/Transaction/Goal/CalendarEvent e tabelas auxiliares de limites de login/importação. Categorias e métodos permanecem catálogos fixos RN13. Dinheiro Decimal/NUMERIC(14,2), datas civis, UUIDs, FKs RESTRICT, CHECKs e índices por proprietário/ordenação.

Autenticação com cadastro/login/me/logout, Argon2id e JWT HS256 de 15 minutos. Verificação de assinatura, emissor, público, expiração, usuário ativo e versão revogável; token somente na memória do navegador. Limites persistentes por IP e par IP/email. DTOs rejeitam owner/ID/campos desconhecidos. Erros omitindo entrada sensível, SQL e traceback; captura de exceção inesperada antes de relançamento pelo middleware ASGI para evitar logs de parâmetros privados.

API `/api/v1` com cinco operações para cada recurso, consulta de catálogo e resumo mensal com seis meses reais. Contrato inspecionado: **14 caminhos, 23 operações** no OpenAPI. Swagger com exemplos, erros e Authorize; assets hospedados localmente. Migração Alembic explícita `0001`, sem criação automática de tabelas na inicialização da API.

Frontend existente integrado por `src/api.js`/`src/auth.js` e adaptação de `script.js`. Login real, identidade do usuário, dados financeiros via API, preferências de aparência em storage, sem leitura financeira silenciosa do storage/Supabase. UI limpa no logout, textos escapados, confirmação antes de excluir, botão bloqueado enquanto salva e erro sem retry automático. Corrigidos sinal negativo, indicadores fictícios, histórico, eventos e persistência de metas. Configurações ampliadas legadas identificadas como demonstrativas. Chart/fontes locais com licenças; câmbio externo preservado.

Dockerfile/Compose configuram web Nginx, API, banco PostgreSQL 17 com volume, migração antes da API, healthchecks, dois papéis de banco e serviços de testes isolados. `.env.example`, gerador sem sobrescrita e regras de ignore protegem configuração. CI preservada e ampliada com PostgreSQL, browser e Compose; Pages passou a opt-in porque não executa backend. Importador local com dry-run, validação de lote, transação, digest e mapeamento de IDs, sem tocar dados reais.

README refeito e documentos de arquitetura, plano, planejamento, decisões, matriz e rastreabilidade atualizados. Adicionado IMPORTACAO.md. Corrigida codificação de duas seções documentais anteriores que continham `?` em lugar de acentos. Não foram inventados responsáveis, reuniões, datas de prazo ou contribuições. LICENSE do projeto não foi encontrado; README informa a declaração MIT no package.json sem criar licença em nome dos autores.

### Comandos e resultados reais

| Comando / verificação executada | Resultado observado |
|---|---|
| `git status --short`, `git log -3 --oneline`, `rg --files`, leituras `Get-Content -Encoding utf8` | Inspeção de requisitos, fontes e estado local; alterações do usuário preservadas |
| Baseline `npm.cmd test` e pytest legado antes da integração | 12 testes Node e 16 pytest legados aprovados |
| Primeira suíte backend | 28 testes aprovados; avisos de bibliotecas registrados |
| Suíte após alteração de sinal/storage | Duas falhas legadas: esperavam sinal positivo para saldo negativo e dados financeiros em storage. Corrigidos os testes conforme RN05/RF14; casos não removidos |
| `.venv/Scripts/python.exe -m pytest backend/tests tests -q -p no:cacheprovider` | Evolução: 44, 46, 50 e finalmente **51 passed**, um warning, 15,37 s na execução completa final antes do ajuste adicional de logs |
| `.venv/Scripts/python.exe -m pytest backend/tests/test_api.py::test_unexpected_error_redacted -q -p no:cacheprovider` | Após ajuste adicional de logs: **1 passed**, 0,20 s; resposta e caplog sem segredo/SQL, `Cache-Control: no-store` |
| `npm.cmd run check` | Sintaxe de finance.js/script.js/api.js/auth.js aprovada |
| `npm.cmd test` | **12 passed, 0 failed**, execução final de 140,5026 ms |
| `.venv/Scripts/python.exe -m ruff format backend scripts` e `-m ruff check backend scripts` | Formatação aplicada; **All checks passed** |
| `.venv/Scripts/python.exe -m scripts.smoke_browser` | Aprovado no Chromium: cadastro/login, transação criar/editar/excluir, meta/evento criar, reload/persistência, saldo recalculado, XSS como texto, falha 503 preservando formulário, largura 390 px, logout e Swagger offline. Zero requests externas e zero pageerrors |
| `scripts/vendor_assets.py` | Primeira execução falhou por parêntese excedente no script de download; corrigido. Downloads posteriores concluíram para Chart 4.4.1, fontes existentes, Swagger UI 5.17.14 e licenças |
| Python `yaml.safe_load` em compose.yaml e workflow | YAML lido: sete serviços e quatro jobs; não é validação do runtime Compose/Actions |
| Python `alembic.command.upgrade(Config(..., output_buffer=...), 'head', sql=True)` com URL PostgreSQL sintética offline | SQL gerado com NUMERIC(14,2), FKs RESTRICT e tabelas; **nenhuma conexão ao PostgreSQL** |
| Alembic upgrade e `command.check` dentro de testes | Revisão 0001 aplicada a SQLite vazio e metadata correspondente. Testes ativam FKs; verificam órfãos, RESTRICT, CHECK, rollback e readiness/schema |
| `Get-Command docker -ErrorAction SilentlyContinue` | Nenhum comando Docker encontrado; build/up/volume e suítes PostgreSQL não executados |
| `git diff --check` | Identificou CRLF como whitespace nos arquivos frontend já versionados com CRLF |
| `git -c core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol diff --check` | Passou, preservando CRLF legado sem ocultar espaços finais reais. Avisos de normalização LF/CRLF do Git são informativos |
| `git ls-files .env` | Nenhum `.env` rastreado; nenhum segredo impresso |

Contagem final completa: **35 testes backend + 16 pytest legados = 51**, além de **12 Node** e um smoke de navegador. O reteste direcionado de logs não é somado como teste novo. Aviso restante: Starlette informa depreciação do transporte httpx do TestClient e sugere httpx2; a suíte passa, sem suprimir esse aviso. SQLite não prova comportamento de locks/tipos/migração PostgreSQL. Testes de falha injetada não equivalem a derrubar o banco real.

### Cobertura e pendências

Implementados: API própria e login integrado; autenticação/ownership; três CRUDs; catálogo fixo; indicadores; validação/erros; ORM/migração; Swagger; testes; configuração Docker/CI; integração sem Supabase/storage financeiro; importação controlada. Estados de avaliação detalhados em MATRIZ_REQUISITOS.md e RASTREABILIDADE.md, sem promover itens parciais a aceitos por mera presença no README.

Pendentes de validação: build/start/healthchecks reais em Docker; PostgreSQL e concorrência; volume após reinício; backup/restauração; CI remoto; CRUDs completos operados pelo Swagger; matriz visual/teclado/temas/contraste; timeout e expiração UI em todos os fluxos; desempenho p95/TA24. Pendentes acadêmicos: quatro diagramas finais, BRD PDF, evidências profissionais PDF/DOCX, responsáveis e cronograma confirmados, entrega/publicação autorizada e demonstração em sala. Não foi executada auditoria CVE completa.

Nenhum banco remoto foi modificado, nenhum dado pessoal real foi importado, nenhum push/merge ocorreu. Guias operacionais e comandos não executados estão identificados como instruções no README/IMPORTACAO; não são resultados de teste. Próxima ação técnica reproduzível: em máquina com Docker, gerar `.env`, executar `docker compose up -d --build --wait web`, as duas suítes de containers e os ensaios de persistência/backup.

### Verificação final após todos os ajustes de código

Reexecutados em processos independentes: `python -m pytest backend/tests tests -q -p no:cacheprovider` (**51 passed, 1 warning, 16,50 s**), `python -m scripts.smoke_browser` (**PASS**, todos os cenários acima, zero chamadas externas/pageerrors) e `python -m ruff check backend scripts` (**All checks passed**), usando `.venv/Scripts/python.exe`. Essa rodada inclui o ajuste final de captura segura de exceções. Script local `.cache/validate_docs.py` conferiu README e documentos do projeto final: **13 Markdown, nenhum link local quebrado, blocos de código fechados**. Não valida renderização PDF nem disponibilidade de links HTTP. Contagem do contrato OpenAPI confirmada diretamente pela fábrica: 14 caminhos e 23 operações.

## Integração do frontend em 13/12/2026

Em 13/12/2026, no Windows, executei `npm.cmd run check` (sintaxe válida), `npm.cmd test` (12 aprovados), `.venv/Scripts/python.exe -m pytest backend/tests tests -q -p no:cacheprovider` (51 aprovados em 17,35 s, um aviso de depreciação de httpx no TestClient), `.venv/Scripts/python.exe -m ruff check scripts` (aprovado) e `.venv/Scripts/python.exe -m scripts.smoke_browser` (PASS final). O teste inicialmente falhou por codificação do arquivo e de duas mensagens, depois por manter a simulação de 401 no login seguinte. Corrigidos UTF-8 e remoção da interceptação ao terminar o cenário.

Chromium com FastAPI real, Alembic e SQLite descartável, duas contas sintéticas, nenhuma chamada externa ou erro JavaScript não tratado. Fluxos 1–3 aprovados com cadastro, login válido e senha incorreta. Fluxos 4–9 aprovados com receita de 100,25 editada para 150,50, despesa de 30,25 em alimentação, consulta, saldo 120,25 e exclusões até zero. Fluxos 10–11 aprovados com criação, leitura após recarga, edição e exclusão de meta e evento. Fluxos 12–15 aprovados com saída pelo menu, tela privada oculta, API sem token 401, novo login após recarga, segunda conta vazia e 404 ao consultar transação da primeira.

Também passaram tema escuro após reload, retorno ao claro, largura de 390 px, Swagger local e descrição HTML exibida como texto. Simulações de 503 preservaram formulário, 401 exigiu login e falha de rede na leitura após POST confirmado resultou em uma única despesa de 1,00 após reentrada. A expiração por relógio no navegador, câmbio ao vivo, contraste, teclado, Docker e PostgreSQL continuam sem homologação nesta rodada.
