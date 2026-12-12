# Registro de execução — auditoria FinTrack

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
