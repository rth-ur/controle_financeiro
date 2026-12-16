# FinTrack

**Preparação da entrega em 15/12/2026:** [18 de 23 critérios comprovados](docs/projeto-final/AUDITORIA_FINAL.md), quatro parciais e um não atendido. A entrega ainda tem pendências obrigatórias. O commit-base `67d8c6d42dc47279cd0327721ee437a29ca909d2` passou em PostgreSQL e Compose na [execução 49438487951](https://github.com/rth-ur/controle_financeiro/actions/runs/49438487951). As mudanças de preparação posteriores são locais. Consulte [validação da cópia limpa](docs/projeto-final/VALIDACAO_ENTREGA.md) e [guia de entrega](ENTREGA_FINAL.md) para resultados, versão do ZIP e limites.
[Ver documento de evidências do FinTrack (PDF)](docs/projeto-final/05_Documento_Evidencias_FinTrack.pdf)

Documentação atual da implementação em [guia técnico](docs/projeto-final/DOCUMENTACAO_TECNICA.md), [referência da API](docs/projeto-final/DOCUMENTACAO_API.md), [OpenAPI JSON](docs/projeto-final/openapi.json) e [diagramas editáveis com SVG/PNG](docs/projeto-final/diagramas/README.md).

Aplicação de controle financeiro pessoal com frontend HTML/CSS/JavaScript, API REST FastAPI e PostgreSQL. Mantém transações, metas, calendário, dashboard, distribuição e conversor de câmbio do projeto original.

Esta versão usa autenticação real e dados privados por usuário. Supabase e localStorage deixaram de ser fontes dos dados financeiros; localStorage guarda apenas preferências de aparência. As chaves financeiras antigas não são apagadas nem importadas automaticamente.

## Início rápido no Windows

Use Python 3.12 ou 3.13 e Docker Desktop com containers Linux e Compose v2. O atalho procura FINTRACK_PYTHON (se definido), .venv, py -3.13, py -3.12 e python, nessa ordem; rejeita versões incompatíveis. Abra o PowerShell na pasta que contém compose.yaml. Para uma cópia nova, escolha nome de projeto exclusivo e porta livre. Mantenha as variáveis na mesma janela. Repita as duas primeiras linhas ao retomar em outro terminal.

```powershell
$env:COMPOSE_PROJECT_NAME = "fintrackaula"
$env:FINTRACK_PORT = "8080"
.\fintrack.cmd diagnostico
.\fintrack.cmd iniciar
.\fintrack.cmd saude
.\fintrack.cmd dados
.\fintrack.cmd app
.\fintrack.cmd swagger
.\fintrack.cmd testes
.\fintrack.cmd parar
```

O diagnóstico é somente leitura: verifica Python, Compose e o daemon Docker em modo Linux, sem criar .env ou iniciar serviços. Se Python estiver instalado fora do PATH, indique seu executável real (sem copiar literalmente o caminho de exemplo):

```powershell
$env:FINTRACK_PYTHON = "C:\caminho\Python313\python.exe"
.\fintrack.cmd diagnostico
```

O atalho funciona em pastas com espaços e não exige bibliotecas Python de terceiros. Git e Node não são necessários para executar a aplicação pelo Compose; o perfil de testes fornece suas próprias dependências. Nenhuma imagem ou dependência é incluída no ZIP: prepare o primeiro build com internet. A consulta de câmbio também precisa de internet; os fluxos financeiros centrais não dependem dela.

Execute uma linha por vez. O comando iniciar gera .env se necessário e aguarda os serviços. Em dados, escolha uma senha fictícia de 15 a 128 caracteres para uma nova conta. Anote o e-mail exibido. Cada chamada cria outro cenário com saldo de R$ 3.670,00. Pule dados para começar com cadastro vazio. Testes usa banco separado. Parar preserva o volume. Veja [apresentação](APRESENTACAO.md) e [entrega](ENTREGA_FINAL.md).

## Alternativa com Docker Compose

Pré-requisitos: Docker Engine/Desktop com Compose v2 e Python 3.12 ou 3.13 para gerar a configuração local. No Windows, execute na raiz do repositório pelo PowerShell. Prepare imagens e dependências com internet antes da apresentação.

```powershell
if (-not (Test-Path .env)) { python scripts/configure_env.py }
docker compose config --quiet
docker compose up -d --build --wait web
docker compose ps -a
```

O gerador cria `.env` com segredos aleatórios, sem imprimir valores ou sobrescrever arquivo existente. Alternativamente, copie `.env.example` e substitua todos os placeholders por valores aleatórios locais; senhas na URL devem ser codificadas para URL (o gerador usa hexadecimal). Nunca versione `.env`.

- Aplicação: http://127.0.0.1:8080
- Swagger com autorização Bearer: http://127.0.0.1:8080/docs
- OpenAPI: http://127.0.0.1:8080/openapi.json
- Readiness: http://127.0.0.1:8080/api/v1/health/ready

Crie uma conta na tela inicial: nome, email e senha de 15 a 128 caracteres. Não há conta padrão, senha compartilhada ou dados fictícios pré-carregados. Use dados sintéticos na demonstração. O token dura 15 minutos e fica apenas na memória; recarregar a página exige novo login. Sair revoga os tokens anteriores daquela conta.

O PostgreSQL usa volume persistente; `migrate` aplica Alembic antes de iniciar a API. Apenas o Nginx está exposto, por padrão em `127.0.0.1:8080`. API e banco ficam na rede interna. O papel `fintrack_app` tem permissões DML; migrações usam `fintrack_admin`. O script de criação de papéis roda somente na inicialização de um volume vazio.

```powershell
docker compose stop
docker compose start
docker compose down
```

Esses comandos preservam o volume. Não use `down -v` para encerrar uma apresentação com dados a preservar. Mudanças de senha no `.env` não alteram automaticamente os papéis de um volume existente.

**Validação em 13/12/2026.** A [auditoria](docs/projeto-final/AUDITORIA_FINAL.md) verificou a stack em porta alternativa, a migração e a leitura de uma meta após recriação dos containers com o mesmo volume. Se 8080 estiver ocupada, consulte o [roteiro de entrega](docs/projeto-final/CHECKLIST_ENTREGA.md).

## Estrutura e tecnologias

```text
backend/
  app/
    api/             rotas, schemas, dependências e handlers
    application/     autenticação, operações financeiras e importação
    domain/          regras e erros independentes de HTTP/ORM
    infrastructure/  SQLAlchemy, repositórios, sessões e criptografia
    static/          Swagger UI local e licença
    config.py        variáveis de ambiente validadas
    main.py          composição da aplicação
  migrations/        revisões Alembic
  tests/             testes HTTP, segurança, integridade e importação
  import_data.py     importação local explícita, dry-run por padrão
src/                 frontend existente e adaptador HTTP
deploy/              Nginx e inicialização do papel PostgreSQL
scripts/             configuração e smoke test de navegador
docs/projeto-final/   requisitos, arquitetura, decisões e evidências de execução
```

Python 3.13; FastAPI; SQLAlchemy 2; PostgreSQL 17; Alembic; Pydantic; PyJWT/HS256; Argon2id; Pytest; Nginx e Docker Compose. Dependências Python resolvidas e fixadas em `backend/requirements*.txt`; arquivos `.in` registram dependências diretas. Chart.js 4.4.1, fontes e Swagger UI estão locais com licenças. Câmbio continua dependente de AwesomeAPI, com tratamento de indisponibilidade.

## API

Prefixo `/api/v1`. Dinheiro entra e sai como **string decimal**, por exemplo `"125.50"`; frações de centavo, negativos, NaN, expoentes e números JSON são rejeitados. Datas usam `YYYY-MM-DD`. IDs são UUIDs gerados pelo servidor. Todas as rotas financeiras exigem Bearer e derivam o proprietário do token, nunca de `user_id` enviado pelo cliente.

| Método | Caminho | Finalidade |
|---|---|---|
| POST | `/auth/register` | Cadastro, 201 |
| POST | `/auth/login` | JWT e perfil mínimo, 200 |
| GET | `/auth/me` | Usuário autenticado |
| POST | `/auth/logout` | Revogação por versão de sessão, 204 |
| POST / GET | `/transactions` | Criar / listar movimentações |
| GET / PATCH / DELETE | `/transactions/{id}` | Detalhar / alterar / excluir |
| POST / GET | `/goals` | Criar / listar metas |
| GET / PATCH / DELETE | `/goals/{id}` | Detalhar / alterar / excluir |
| POST / GET | `/events` | Criar / listar eventos |
| GET / PATCH / DELETE | `/events/{id}` | Detalhar / alterar / excluir |
| GET | `/catalogs` | Treze categorias e seis métodos fixos |
| GET | `/dashboard/summary?month=2026-12` | Totais, seis meses reais e distribuições |
| GET | `/health/live`, `/health/ready` | Processo e banco/schema |

Listas retornam `items`, `total`, `limit` e `offset`; limite padrão 20, máximo 100. Transações aceitam filtros `type`, `method`, `date_from`, `date_to`; eventos aceitam `type` e intervalo de datas. PATCH exige ao menos um campo e não aceita alteração de ID/proprietário. POST retorna 201; exclusão retorna 204; recurso inexistente ou de outro usuário retorna 404. Swagger detalha schemas, filtros, exemplos, autenticação e respostas 401/409/422/429/500/503.

O catálogo de categorias é somente leitura, conforme D11/RN13. Não há CRUD de categorias personalizadas nesta modelagem. Metas e eventos planejados não alteram saldo. Alterações/exclusões de transações recalculam indicadores. Saldo pode ser negativo; percentuais sem base retornam `null`. Valores por registro usam `NUMERIC(14,2)`; cálculos do backend usam Decimal.

## Desenvolvimento e testes

```powershell
py -3.13 -m venv .venv
.venv/Scripts/python.exe -m pip install -r backend/requirements-dev.txt
npm.cmd run check
npm.cmd test
.venv/Scripts/python.exe -m pytest backend/tests tests -v -p no:cacheprovider
.venv/Scripts/python.exe -m ruff check backend scripts
```

Se o launcher py não estiver disponível, use o caminho do Python 3.12/3.13 instalado (ou `& $env:FINTRACK_PYTHON -m venv .venv`). Para verificar os atalhos e o empacotador, execute `.venv/Scripts/python.exe -m pytest scripts/tests -v`. Em Linux/macOS, use `.venv/bin/python`, `npm` e os equivalentes de variáveis de ambiente. Não é necessário `npm install` para o frontend ou a suíte Node.

Sem `TEST_DATABASE_URL`, os testes de backend criam banco SQLite temporário e aplicam Alembic. Para testar PostgreSQL com Compose:

```powershell
docker compose run --build --rm tests
docker compose run --build --rm backend-tests
```

O segundo comando usa `db-test`, banco descartável independente do banco da aplicação. Fora de Docker, `TEST_DATABASE_URL` deve apontar para banco local dedicado cujo nome termine em `_test`. Os testes usam schema aleatório e o removem ao encerrar; nunca aponte para dados reais.

Teste real de navegador, sem serviços remotos:

```powershell
$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD/.cache/browsers"
.venv/Scripts/python.exe -m playwright install chromium
.venv/Scripts/python.exe -m scripts.smoke_browser
```

O smoke inicia API e frontend em porta local aleatória com banco temporário; testa cadastro/login, movimentação, meta/evento, reload, saldo, XSS, erro de envio, logout, largura móvel e Swagger offline. Fecha o servidor e descarta somente os dados sintéticos criados pelo próprio teste.

Para executar apenas Python com PostgreSQL local já preparado, configure `DATABASE_URL` e `JWT_SECRET`, execute `alembic -c backend/alembic.ini upgrade head` com papel de migração e `uvicorn backend.app.main:create_app --factory --host 127.0.0.1 --port 8000` com papel da aplicação. O frontend precisa do proxy `/api` e `/docs` descrito em `deploy/nginx.conf`; abrir HTML por `file://` não equivale ao full-stack.

## Importação e backup

Nenhum dado remoto ou pessoal foi migrado. O importador aceita JSON versão 1 preparado explicitamente com `source` e listas `transactions`, `goals`, `events`. Cada entrada contém `legacy_id` textual e `data` no schema de criação da API. Veja [guia de importação](docs/projeto-final/IMPORTACAO.md). O padrão é dry-run, com contagens/somas; aplicação exige confirmação do UUID do proprietário. Transação atômica e digest por usuário evitam repetição do mesmo lote. Um arquivo modificado é um lote diferente e exige reconciliação manual.

Backup local (contém dados privados; mantenha fora do Git):

```powershell
New-Item -ItemType Directory -Force backups
docker compose exec -T db pg_dump -U fintrack_admin -d fintrack -Fc -f /tmp/fintrack.dump
docker compose cp db:/tmp/fintrack.dump backups/fintrack.dump
```

Valide restauração apenas no banco descartável `db-test`, nunca sobre o banco de uso:

```powershell
docker compose --profile backend-tests up -d --wait db-test
docker compose cp backups/fintrack.dump db-test:/tmp/fintrack.dump
docker compose exec -T db-test pg_restore -U fintrack_test -d fintrack_test --no-owner --no-privileges /tmp/fintrack.dump
```

Use um `db-test` vazio para esse ensaio e confira contagens/somas. Restauração ainda não executada nesta entrega.

## Segurança, limitações e CI

Senhas Argon2id com salt; JWT de curta duração validando assinatura, algoritmo, emissor, público, expiração e versão; 404 para dados de terceiros; erros sem SQL/credenciais; CORS fechado por padrão. Rate limit persistente: cinco falhas por par IP/email e cinquenta tentativas por IP em quinze minutos. O proxy substitui o IP encaminhado; não exponha a porta da API com confiança irrestrita em proxies. Para publicação externa, configurar HTTPS, proxy confiável, backup e operação; a configuração atual destina-se à apresentação local.

Configurações ampliadas (foto, senha, notificações, plano etc.) continuam demonstrativas e não devem ser apresentadas como implementadas. Não há refresh token, recuperação de senha, recorrência automática, notificações ou integração bancária. Não foi feita certificação de segurança nem varredura CVE completa. Acessibilidade completa, desempenho, recuperação de backup e entrega acadêmica final ainda exigem validação registrada.

A [execução histórica 49029069195](https://github.com/rth-ur/controle_financeiro/actions/runs/49029069195) falhou no navegador e pulou Compose/deploy. A [execução 49200009047](https://github.com/rth-ur/controle_financeiro/actions/runs/49200009047), do commit-base `2647460`, passou nos testes, backend/PostgreSQL, navegador e Compose; Pages foi pulado. Essa prova remota não inclui as alterações locais posteriores da auditoria. Pages hospeda arquivos estáticos e não executa a API. Demonstre a aplicação pelo Compose.

Resultados e limitações: [registro de execução](docs/projeto-final/REGISTRO_EXECUCAO.md), [matriz](docs/projeto-final/MATRIZ_REQUISITOS.md), [rastreabilidade](docs/projeto-final/RASTREABILIDADE.md), [planejamento](docs/projeto-final/PLANEJAMENTO.md), [BRD](docs/projeto-final/BRD.md) e [ERS/SRS](docs/projeto-final/ERS_SRS.md). Os PDFs e editáveis da série 01–07 ficam na entrega acadêmica.

## Exemplo de uso no PowerShell

Com os containers ativos, os comandos abaixo criam uma conta de demonstração nova e uma receita. Use email diferente se a conta já existir.

```powershell
$base = 'http://localhost:8080/api/v1'
$credentials = @{email='demo-documentacao@example.com'; password='Senha demonstrativa longa 123!'}
$registration = @{name='Pessoa de demonstração'; email=$credentials.email; password=$credentials.password}
Invoke-RestMethod -Method Post -Uri "$base/auth/register" -ContentType 'application/json' -Body ($registration | ConvertTo-Json)
$session = Invoke-RestMethod -Method Post -Uri "$base/auth/login" -ContentType 'application/json' -Body ($credentials | ConvertTo-Json)
$headers = @{Authorization="Bearer $($session.access_token)"}
$transaction = @{description='Receita demonstrativa'; value='100.00'; type='receita'; method='pix'; category='geral'; date='2026-12-13'}
Invoke-RestMethod -Method Post -Uri "$base/transactions" -Headers $headers -ContentType 'application/json' -Body ($transaction | ConvertTo-Json)
Invoke-RestMethod -Uri "$base/dashboard/summary?month=2026-12" -Headers $headers
Invoke-RestMethod -Method Post -Uri "$base/auth/logout" -Headers $headers
```

Exemplo sintético para execução pelo leitor. Não representa uma requisição realizada nesta etapa documental. Evite imprimir ou persistir o token.

## Linux e migrações

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r backend/requirements-quality.txt
.venv/bin/python scripts/configure_env.py
docker compose up -d --build --wait web
docker compose run --rm migrate
docker compose run --build --rm backend-tests
.venv/bin/python -m pytest backend/tests tests -q
```

O serviço migrate já roda na primeira inicialização. Para atualizações de código, pare api/web antes de aplicar mudanças incompatíveis de schema, faça backup e reinicie após a migração. Não execute downgrade sobre dados importantes sem plano de recuperação validado. Configure DATABASE_URL do banco de testes local somente quando usar PostgreSQL fora dos serviços Compose.

## Problemas comuns

| Sintoma | Conferência e ação |
|---|---|
| docker não encontrado ou daemon indisponível | Instalar/iniciar Docker Engine/Desktop com Compose v2 e conferir `docker version` |
| Configuração ausente ou JWT_SECRET inválido | Executar o gerador na raiz. Se .env já existe, revisar localmente os placeholders sem publicar valores |
| Erro de autenticação no banco após mudar .env | Variáveis novas não alteram papéis no volume existente. Atualizar a senha do papel de forma controlada |
| Readiness 503 | Conferir `docker compose ps -a` e `docker compose logs migrate api`. Verificar revisão Alembic e disponibilidade do banco |
| Porta 8080 ocupada | Liberar a porta ou ajustar o mapeamento loopback de web e a URL de acesso |
| Login exigido após reload | Comportamento da sessão em memória. Entrar novamente |
| 422 em valor monetário | Enviar string com ponto decimal, por exemplo `"10.00"`, sem owner/ID ou campos desconhecidos |
| 429 no login | Aguardar a janela indicada por Retry-After, sem tentar contornar o limite |
| Tela informa gravação concluída, mas pede nova entrada | A leitura posterior falhou. Entrar novamente e consultar antes de repetir a operação |
| Câmbio indisponível | Conferir conectividade com AwesomeAPI. CRUD local não depende desse serviço |
| Frontend aberto por file:// ou Pages não autentica | Usar a origem servida pelo Nginx com API. Pages sozinho não executa FastAPI/PostgreSQL |

## Contribuição e documentação

Crie uma branch, mantenha mudanças focadas e use dados sintéticos nos testes. Execute lint, testes e browser conforme este guia, atualize requisitos/diagramas quando houver mudança de contrato e descreva resultados reais no PR. Não inclua .env, backups ou dados pessoais. Alterações de schema precisam de revisão Alembic própria. Não atribua contribuições individuais com base apenas no nome do autor de um commit.

Para regenerar a referência de API e o DER, execute `python -m scripts.export_documentation`. Para renderizar diagramas, siga o [índice e comandos](docs/projeto-final/diagramas/README.md). Testes de qualidade e cobertura usam `backend/requirements-quality.txt`.

## Créditos e licença

Projeto original de Wadson Samuel e Arthur Clemente, conforme créditos preexistentes. Esta seção não atribui contribuições individuais da adequação acadêmica. O `package.json` declara MIT, mas não há arquivo LICENSE do projeto nesta cópia; confirmar sua formalização com os autores. Assets de terceiros mantêm suas licenças junto aos arquivos.

## Gerar um pacote de entrega

Na cópia Git original, use Python 3.12/3.13. O empacotador não requer bibliotecas externas e inclui o conteúdo atual dos arquivos selecionados, inclusive mudanças locais. Não equivale a git archive de um commit puro.

```powershell
.venv/Scripts/python.exe scripts/package_delivery.py --output entrega/FinTrack-nova-revisao
```

Use um nome de subpasta novo: o comando recusa sobrescrita. Se não houver .venv, execute com o Python instalado. O ZIP mantém manifestos, arquivos de versões fixadas, migrações, testes e assets locais/licenças. Exclui ambientes, caches, bancos, .env reais, Git e ferramentas temporárias de autoria em docs/apoio-fintrack. Documentos e fontes também ficam em Documentos/, com sua estrutura de links. VERSAO_ENTREGA.json registra o commit-base e os hashes de cada arquivo; SHA256SUMS.txt permite conferir o pacote. Revise arquivos antes de publicar: a inspeção automática cobre padrões conhecidos de tokens/chaves, não qualquer segredo possível. Veja ENTREGA_FINAL.md para publicação sugerida, não executada.
