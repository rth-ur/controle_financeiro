# Auditoria final do FinTrack • 13/12/2026

**Parecer de entrega pendente.** Base 00dab67 e alterações locais desta revisão. Foram lidos integralmente [Requisito 1](../requisitos_professor/Requisito1.txt) e [Requisito 2](../requisitos_professor/Requisito2.txt). A unidade de contagem é cada um dos 23 critérios solicitados, sem repetir exigências comuns aos dois textos. [Matriz atual](MATRIZ_REQUISITOS.md) e [pendências](PENDENCIAS_FINAIS.md).

Os exemplos de pedidos do R1 ilustram o formato dos RB. O tema financeiro e Python são permitidos pelo R2. Fluxograma do BRD é recomendado. O PDF do BRD é obrigatório. Para o relatório de evidências o professor exige apresentação profissional com cabeçalho, rodapé e imagens, sem impor DOCX. A apresentação em sala é uma obrigação futura distinta do preparo.

## Avaliação individual

Caminhos a partir da raiz, exceto documentos nesta pasta. E01–E44 remetem ao [índice](evidencias/INDICE_EVIDENCIAS.md). Os 44 hashes SHA-256 coincidiram com os arquivos locais. Isso verifica integridade em relação ao índice, sem provar autoria ou data histórica.

| Nº | Critério | Classificação | Fundamentação e limite |
|---|---|---|---|
| 01 | BRD | Parcialmente atendido | BRD.md §§1–11 contém problema, escopo, objetivos, stakeholders, RB, regras, fluxo e indicadores. Minuta sem o PDF exigido. A descrição do Supabase refere-se à situação inicial. |
| 02 | ERS/SRS | Atendido e comprovado | ERS_SRS.md §§4–6 e 9–10 define RF01–18, RNF01–12 e critérios de aceitação. Documentar um RNF não comprova seu cumprimento. |
| 03 | Planejamento | Atendido e comprovado | PLANEJAMENTO.md A00–A12 e REGISTRO_EXECUCAO.md, E32–34. Dependências, estimativas e revisão após especificação documentam a etapa de backend. |
| 04 | Cronograma | Parcialmente atendido | PLANEJAMENTO.md organiza cinco ciclos e marcos sem duração de cada janela ou vínculo com prazos confirmados. O professor não exige Gantt. |
| 05 | Divisão de tarefas | Não atendido | PLANEJAMENTO.md mantém responsáveis a confirmar. Créditos no README e commits não documentam distribuição acordada. |
| 06 | Diagramas | Atendido e comprovado | Quatro desenhos revisados abaixo substituem os preliminares para avaliação. Conferidos contra E08–10, models.py, routes.py e finance.py. Revisar a renderização antes de imprimir. |
| 07 | API REST | Atendido e comprovado | backend/app/api/routes.py, src/api.js, E06. Recursos versionados, verbos, paginação, códigos HTTP e integração. |
| 08 | Login | Atendido e comprovado | src/index.html, src/auth.js, E17–18 e E29. Cadastro e login novos na stack e novo login após recriação. |
| 09 | Autenticação segura | Atendido e comprovado | backend/app/application/auth.py, api/dependencies.py e backend/tests/test_api.py. Suíte verifica expiração, logout, limitação de tentativas e identidade. Escopo local, sem certificação para internet. |
| 10 | Credenciais | Atendido e comprovado | backend/app/infrastructure/security.py, scripts/configure_env.py e test_registration_credentials_and_duplicate. Argon2id com hashes distintos, sem senha no retorno. |
| 11 | CRUD completo | Atendido e comprovado | test_owned_crud em backend/tests/test_api.py cobre transactions, goals e events com dois titulares. E20–24 mostram transações. RF10 mantém catálogo fixo. |
| 12 | Swagger | Atendido e comprovado | backend/app/main.py, api/routes.py, api/schemas.py, E03 e E07. Interface local, Bearer, modelos e respostas. A visualização de autorização não prova envio pelo Swagger. |
| 13 | Erros | Atendido e comprovado | backend/app/api/errors.py e backend/tests/test_integrity.py. Erros estruturados, validação e falha de banco simulada. E36–37 mostram 401 real. |
| 14 | Cinco testes | Atendido e comprovado | backend/tests/test_api.py cobre cadastro, duplicidade, login, logout, CRUD, resumo e paginação. Mesmo sem contar variantes há mais de cinco casos. |
| 15 | Banco Docker | Atendido e comprovado | compose.yaml, deploy/init-db.sh e E08–16. PostgreSQL 17, volume e leitura após recriação nesta auditoria. |
| 16 | ORM | Atendido e comprovado | backend/app/infrastructure/models.py, repositories.py e backend/migrations/versions/0001_initial.py. SQLAlchemy, revisão 0001 e test_migration_matches_models. |
| 17 | Arquitetura limpa | Parcialmente atendido | backend/app/domain/rules.py independente. application/finance.py importa SQLAlchemy, Transaction e OwnedRepository concreto. A direção das dependências difere da proposta com interfaces. |
| 18 | Modularidade | Atendido e comprovado | backend/app separa API, domínio, serviços e persistência. resource_routes compartilha operações dos três recursos. |
| 19 | Clean Code | Parcialmente atendido | Ruff aprovado. src/script.js concentra estado, DOM e operações assíncronas em cerca de mil linhas. src/index.html mistura marcação e handlers. |
| 20 | README | Atendido e comprovado | README.md contém requisitos, configuração, URLs, testes, tecnologias e limites. Atualizado o relato anterior de Docker indisponível. |
| 21 | GitHub | Parcialmente atendido | E11–13 identificam o SHA remoto do código-base. A titularidade pelo grupo e o acesso à revisão final ainda precisam ser confirmados. Alterações locais fora do SHA. |
| 22 | Documento de evidências | Parcialmente atendido | evidencias/MATERIAL_DOCUMENTO_EVIDENCIAS.md e índice organizam as provas. Falta peça com figuras incorporadas, cabeçalho e rodapé. |
| 23 | Preparação da demonstração | Parcialmente atendido | E17–29, seed.py e CHECKLIST_ENTREGA.md. Falta ensaio integral na máquina de apresentação. A apresentação em sala não foi verificada. |

## Verificação prática e limites

- Docker Compose em projeto isolado ftauditcb1027aa, com substituição apenas da porta web para 127.0.0.1:18139. Após `docker compose up -d --build --wait web`, db, api e web saudáveis. migrate terminou com 0. Consulta SQL a alembic_version retornou 0001.
- Cadastro sintético via HTTP, login e POST de meta Reserva, alvo 900,00 e atual 75,00. Após `docker compose up -d --force-recreate --wait web`, novo login e GET por ID retornaram o mesmo identificador e 75,00. O volume foi mantido durante a prova. Isso não testa restauração de backup.
- GET /docs retornou 200 e /openapi.json continha 14 caminhos. Em paralelo, Chrome com Playwright abriu a instância de demonstração na porta 18080, confirmou Entrar e 23 operações Swagger. Os artefatos E01–44 pertencem à coleta anterior. Os ajustes finais de texto não aparecem nelas.
- Em banco PostgreSQL de testes separado, test_owned_crud verificou listagem vazia e 404 em leitura, alteração e exclusão por outra conta. A edição de transação e evento antes podia retornar 200 sem gravar. Agora há comparação de cada campo alterado na resposta e em nova leitura, inclusive valor nulo do evento. A leitura após recriação foi realizada apenas para meta.
- A contagem de caminhos em test_openapi_and_health não detecta troca de rota por outra. O teste de navegador scripts/smoke_browser.py simula uma falha de gravação e usa SQLite. O script de evidências cria metas e eventos, sem editar e excluir ambos na interface. As provas dos ciclos completos dessas entidades são HTTP.
- A execução [49029069195](https://github.com/rth-ur/controle_financeiro/actions/runs/49029069195) registrou falha no navegador e pulou Compose e deploy. E12 não permite determinar causa. A execução local não altera esse resultado. O GitHub Pages sozinho não serve a API.

## Diagramas da implementação

### Casos de uso

Representação em Mermaid com atores externos e limite do sistema. Cada gestão inclui criar, listar, detalhar, alterar e excluir.

```mermaid
flowchart LR
 V[Visitante]
 U[Usuário autenticado]
 X[AwesomeAPI]
 subgraph FinTrack
 A([Cadastrar e entrar])
 T([Gerenciar transações])
 G([Gerenciar metas])
 C([Gerenciar eventos no calendário])
 D([Consultar dashboard e distribuição])
 F([Converter moedas])
 S([Encerrar sessão])
 end
 V --- A
 U --- T
 U --- G
 U --- C
 U --- D
 U --- F
 U --- S
 F --- X
```

### Classes principais

```mermaid
classDiagram
 Identity <|-- User
 Identity <|-- Owned
 Identity <|-- ImportBatch
 Owned <|-- Transaction
 Owned <|-- Goal
 Owned <|-- CalendarEvent
 class Identity {
   UUID id
 }
 class Owned {
   UUID user_id
 }
 class User {
   str email
   int token_version
 }
 class Transaction {
   Decimal value
   str category
 }
 class Goal {
   Decimal target
   Decimal current
 }
 class CalendarEvent {
   str title
   date date
 }
 class FinanceService {
   create(values)
   update(identifier, values)
   delete(identifier)
 }
 class OwnedRepository {
   query()
   get(identifier)
   page(limit, offset, filters)
   add(values)
 }
 FinanceService --> OwnedRepository
 AuthService --> User
 AuthService --> LoginBucket
```

### Entidade-relacionamento

Recorte de chaves e campos de negócio. As quatro FKs usam RESTRICT. login_buckets tem chave própria. A tabela técnica alembic_version registra a revisão. DDL completo em E08.

```mermaid
erDiagram
 users ||--o{ transactions : possui
 users ||--o{ goals : possui
 users ||--o{ events : possui
 users ||--o{ import_batches : possui
 users {
   uuid id PK
   string email UK
   string password_hash
 }
 transactions {
   uuid id PK
   uuid user_id FK
   decimal value
   string category
 }
 goals {
   uuid id PK
   uuid user_id FK
   decimal target
   decimal current
 }
 events {
   uuid id PK
   uuid user_id FK
   date date
   decimal value
 }
 import_batches {
   uuid id PK
   uuid user_id FK
   string digest
 }
 login_buckets {
   string key PK
   int count
 }
```

### Sequência de criação de transação

```mermaid
sequenceDiagram
 actor U as Usuário autenticado
 participant F as Frontend
 participant N as Nginx
 participant A as FastAPI
 participant S as FinanceService
 participant R as OwnedRepository
 participant B as PostgreSQL
 U->>F: Salvar transação
 F->>N: POST /api/v1/transactions
 N->>A: Encaminhar requisição
 A->>A: Validar identidade e entrada
 alt Entrada inválida de usuário autenticado
 A-->>N: 422 com detalhes
 N-->>F: Mostrar erro
 else Entrada válida
 A->>S: create com proprietário da sessão
 S->>R: add com dados validados
 R-->>S: Objeto adicionado à sessão
 S->>B: commit e refresh via SQLAlchemy
 B-->>S: Registro
 S-->>A: Entidade persistida
 A-->>N: 201
 N-->>F: Registro criado
 F-->>U: Atualizar lista e indicadores
 end
```

## Resultado dos testes e correções

Em 13/12, a primeira execução registrou 35 aprovações de backend com um aviso Starlette sobre httpx. A limpeza antecipada de db-test interrompeu uma repetição, descartada para o parecer. No projeto independente ftverifica55021ff2, os comandos `docker compose run --build --rm backend-tests` e `docker compose run --build --rm tests` encerraram com sucesso. A suíte de backend manteve os 35 casos, a legada passou 16 casos pytest e 12 Node. Total de 63 execuções, incluindo parametrizações. Ruff e npm.cmd run check passaram. Não houve nova execução do workflow remoto.

Além do teste de PATCH, foram corrigidos os textos de filtros por entidade em backend/app/api/routes.py, a indicação indevida de segundo fator ativo e do seletor de inatividade em src/index.html, uma escrita redundante de mês em src/script.js e o contexto de execução no README. O segundo fator permanece indisponível. As telas de preferências são demonstrativas. A porta padrão segue 8080. Nenhuma mudança arquitetural foi aplicada.

**Balanço dos 23 critérios** — 15 atendidos e comprovados, 7 parciais, 1 não atendido, 0 classificados como “Não verificado”. A preparação pôde ser avaliada em parte. A realização da apresentação em sala continua sem verificação.

