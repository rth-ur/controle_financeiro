# Validação da preparação de entrega — FinTrack

Preparação iniciada em 14/12 e concluída em **15/12/2026**, America/Sao_Paulo. Commit-base **67d8c6d42dc47279cd0327721ee437a29ca909d2**, mais alterações locais de preparação. A pasta de evidências conserva a data inicial: [entrega-2026-12-14](evidencias/entrega-2026-12-14/).

**Pacote preparado; entrega acadêmica ainda pendente.** Permanecem 18/23 critérios comprovados, quatro parciais e um não atendido na auditoria. As 78 execuções automatizadas desta etapa não são 78 requisitos. Não houve commit, push, merge ou release.

## O que enviar

A pasta `entrega/FinTrack-2026-12-15-67d8c6d/Para_o_professor/` contém somente cinco PDFs (01–05), slides 06 em PPTX, código-fonte ZIP e identificação com link do GitHub. O documento 03 inclui os diagramas. O roteiro 07 e os editáveis são apoio da equipe, disponíveis em Documentos/, sem necessidade de enviar cada arquivo separadamente.

## Reprodução executada

Foi gerado um ZIP preliminar com os arquivos selecionados da cópia de trabalho e extraído em uma pasta nova com espaços no nome: `.cache/entrega limpa e0371f64/FinTrack`. A extração não continha `.env`, ambiente virtual nem dependências instaladas. Criou-se uma `.venv` nova com Python 3.13.5 instalado na máquina, e instalaram-se as versões fixadas em `backend/requirements-dev.txt`. Não se reutilizou o ambiente Python original do projeto. O Chromium também foi baixado para a `.cache/browsers` da cópia extraída, pelo comando do README.

Após testar, somente o empacotador recebeu o ajuste para separar a pasta Para_o_professor. Essa versão foi copiada para o ambiente limpo e seus seis testes, lint/formato foram repetidos. A aplicação/backend não foram alterados nesta preparação. Documentos e resultados foram então consolidados para o pacote final; os hashes identificam precisamente esse snapshot.

| Verificação / comando | Resultado | Evidência |
|---|---|---|
| Python instalado `-m venv .venv` | Ambiente novo criado na cópia extraída. Windows, Python 3.13.5. | Caminhos do interpretador nos logs seguintes |
| `.venv/Scripts/python.exe -m pip install -r backend/requirements-dev.txt` | Instalação concluída; dependências obtidas conforme versões fixadas. | [instalacao.txt](evidencias/entrega-2026-12-14/instalacao.txt) |
| `.venv/Scripts/python.exe -m pip check` | Nenhuma dependência incompatível detectada. | [pip-check.txt](evidencias/entrega-2026-12-14/pip-check.txt) |
| `python -m pytest backend/tests tests scripts/tests -q -p no:cacheprovider` | **66 aprovados:** 44 backend, 16 legados e seis dos scripts. Um aviso Starlette/httpx. Migração 0001 aplicada em SQLite temporário. | [pytest.txt](evidencias/entrega-2026-12-14/pytest.txt), [JUnit](evidencias/entrega-2026-12-14/pytest.xml) |
| `node --test tests/api.tests.js` | **12 aprovados**, usando Node 24 já instalado no host. Nenhum npm install necessário. | [node.txt](evidencias/entrega-2026-12-14/node.txt) |
| Ruff check, Ruff format --check e node --check nos quatro módulos | Aprovados; seis testes de scripts repetidos após ajuste final do empacotador. | [qualidade.txt](evidencias/entrega-2026-12-14/qualidade.txt) |
| `python -m playwright install chromium` com PLAYWRIGHT_BROWSERS_PATH local | Chromium e componentes baixados na cópia limpa. | [instalacao-browser.txt](evidencias/entrega-2026-12-14/instalacao-browser.txt) |
| `python -m scripts.smoke_browser` | Uvicorn, API, SQLite e Chromium reais: cadastro/login, três CRUDs, isolamento, erros, reload, XSS e Swagger aprovados. Tráfego externo bloqueado pelo roteiro; zero page errors. | [browser.txt](evidencias/entrega-2026-12-14/browser.txt) |
| Helpers `health()` e `demo()` de scripts/apresentacao.py | Saúde, Swagger e OpenAPI conferidos por HTTP. Conta sintética criada; três transações, uma meta, um evento e saldo 3670.00 conferidos. Uvicorn/SQLite temporários; só a descoberta da porta Compose foi substituída pela porta do servidor local. | [dados-saude.txt](evidencias/entrega-2026-12-14/dados-saude.txt) |
| `fintrack.cmd --help` na pasta com espaços | Código de saída zero; encontrou .venv válida e listou oito ações. | [atalho-ajuda.txt](evidencias/entrega-2026-12-14/atalho-ajuda.txt) |
| `fintrack.cmd diagnostico` | Código de saída 1 com Docker ausente; nenhuma criação de .env. Falha esperada e explícita, não sucesso de inicialização. | [diagnostico.txt](evidencias/entrega-2026-12-14/diagnostico.txt) |
| PostgreSQL/Compose na CI do commit-base | Execução 49438487951 aprovada nos jobs de testes, backend/PostgreSQL e Compose, incluindo build, migrações, readiness e suítes. Pages pulado. Consultada em 14/12; não contém as alterações locais de preparação. | [github.json](evidencias/entrega-2026-12-14/github.json), [execução GitHub](https://github.com/rth-ur/controle_financeiro/actions/runs/49438487951) |

## Limite da reprodução

**Não foi possível executar Docker nesta máquina**, pois o executável/daemon não está disponível. Portanto, não se garante a reprodução integral do pacote final em PostgreSQL apenas com os testes locais. Os comandos Compose do README têm evidência remota no commit-base, e a cópia limpa comprovou instalação Python, API, integração e scripts nos limites acima. A inicialização completa e persistência do volume precisam ser ensaiadas na máquina da apresentação.

As ações `iniciar`, `saude`, `dados`, `app`, `swagger`, `testes` e `parar` passam pelo diagnóstico. Sem Docker elas não executam a stack. Os helpers de saúde/dados foram verificados separadamente com HTTP real; o teste de parada verifica que o comando usado é stop, preservando configuração/volume, sem fingir que um container foi parado. Abrir uma URL pelo navegador padrão depende da configuração da máquina; o smoke comprova acesso à aplicação e ao Swagger.

## Segurança e conteúdo do pacote

Inspeção de **287 arquivos rastreados** e testes do `.gitignore`: nenhum caminho proibido rastreado e nenhum padrão conhecido pesquisado de token/chave encontrado. [seguranca-pacote.json](evidencias/entrega-2026-12-14/seguranca-pacote.json) registra o alcance, sem expor valores. A inspeção não varreu todo o histórico Git nem certifica detecção de qualquer segredo possível.

O empacotador seleciona arquivos de código, configuração, testes, documentação e assets necessários, incluindo alterações locais não ignoradas. Recusa caminhos fora do projeto, links simbólicos, marcadores de conflito, padrões conhecidos de tokens e diretório de saída existente. Verifica a integridade ZIP e o hash de cada entrada. Não apaga nem publica arquivos.

Excluídos: `.git`, `.env` reais e variantes, `.envrc`, bancos, dumps, backups/importações, node_modules, ambientes Python, caches, bytecode, temporários, arquivos de chaves e pacotes gerados. `docs/apoio-fintrack` contém ferramentas intermediárias de autoria e fica fora do pacote. Preservados: `.env.example`, package.json, requisitos fixados `.txt`, fontes `.in`, qualquer lockfile reconhecido existente, Dockerfiles/Compose, workflow, migração e assets/licenças locais. `deploy/init-db.sh` está em LF para Linux; atalhos CMD em CRLF.

As senhas de testes e chaves sintéticas identificadas nos fixtures são intencionais e não são credenciais de operação. O script configure_env cria segredos novos localmente e recusa sobrescrever arquivo existente; esse comportamento foi testado. Nenhuma conta padrão ou senha compartilhada foi adicionada ao pacote.

## Pendências que o pacote não resolve

Cronograma e distribuição individual de tarefas continuam sem confirmação. Arquitetura limpa e Clean Code permanecem parciais, conforme auditoria. Ensaio integral na máquina definitiva e apresentação à turma ainda precisam ocorrer. A versão final precisa ser disponibilizada ao professor após revisão/autorização. Os PDFs antigos registram o recorte de 13/12; este complemento e a auditoria dentro do ZIP atualizam resultados e limites sem reescrever a história.

Para instalação, use [README.md](../../README.md). Para os oito comandos e publicação sugerida, use [ENTREGA_FINAL.md](../../ENTREGA_FINAL.md). Para os 23 critérios, use [CHECKLIST_FINAL.md](../../CHECKLIST_FINAL.md).
