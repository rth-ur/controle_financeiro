# Arquitetura proposta — FinTrack

> Os diagramas desta proposta são históricos. Consulte os [quatro desenhos da implementação e a validação PostgreSQL](AUDITORIA_FINAL.md).

Status: proposta para autorização, não implementada. Data: 12/12/2026. Requisitos: [matriz](MATRIZ_REQUISITOS.md). Evidências da base: [auditoria](AUDITORIA_INICIAL.md).

Complemento da etapa de especificação: [ERS/SRS](ERS_SRS.md) e [regras](REGRAS_NEGOCIO.md) refinam esta arquitetura com limites de entrada, formato decimal, mês/histórico, catálogo fixo somente leitura (`GET /api/v1/catalogs`), políticas propostas de sessão e testes de aceitação. Para esses detalhes, usar a especificação 0.1 e registrar mudanças antes de implementar. Nenhuma dessas propostas foi marcada como aprovada.

## Escolha recomendada

Manter HTML, CSS e JavaScript existentes e acrescentar um monólito modular com FastAPI, PostgreSQL em Docker, SQLAlchemy 2, Alembic, Pydantic, JWT, Argon2id e pytest. Requisito2 permite linguagem livre. Python já aparece no ferramental de testes e Docker, embora isso não prove experiência da equipe com backend Python. Não há justificativa para migrar para React ou introduzir microsserviços.

| Alternativa | Benefício | Custo/decisão |
|---|---|---|
| FastAPI + SQLAlchemy | Contratos tipados, validação e OpenAPI próximos ao código; combina com proposta do usuário | Exige aprender sessões ORM, segurança e deploy; recomendada |
| ASP.NET Core + EF Core | Alinha-se à preferência do professor; stack adequada | Acrescenta ecossistema não presente; escolher se experiência da equipe justificar |
| Node + ORM | Mesma linguagem do frontend | Viável, mas não elimina desenho de autenticação, banco e contratos; sem vantagem significativa comprovada |
| Continuar só com Supabase | Menor mudança imediata | Não entrega API própria, ORM próprio e banco local nos termos solicitados |

Fixar versões compatíveis e dependências transitivas na implementação, depois de testar o conjunto. Não usar “latest” como estratégia de reprodução. Preferir acesso síncrono ao PostgreSQL com sessões curtas nesta escala; não introduzir async ORM sem necessidade medida.

O tutorial oficial oferece integração de JWT e hash Argon2 em FastAPI: [segurança FastAPI](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/). SQLAlchemy documenta a sessão e o ciclo transacional: [Session Basics](https://docs.sqlalchemy.org/en/20/orm/session_basics.html). Alembic é ferramenta de migrações para SQLAlchemy: [documentação Alembic](https://alembic.sqlalchemy.org/en/latest/). Essas referências apoiam a viabilidade; não constituem implementação pronta ou validação de segurança do FinTrack.

## Componentes e dependências

```mermaid
flowchart LR
  UI[Frontend existente] -->|HTTP mesma origem /api/v1| HTTP[Rotas FastAPI e schemas]
  HTTP --> APP[Casos de uso]
  APP --> DOM[Entidades e regras]
  APP --> PORT[Portas de persistência e segurança]
  INF[SQLAlchemy e implementações de segurança] -. implementa .-> PORT
  INF --> DB[(PostgreSQL em Docker)]
  MIG[Alembic] --> DB
  UI --> PREF[localStorage: tema e sidebar]
  UI --> CAM[Câmbio com adaptador existente]
```

Estrutura sugerida, proporcional ao tamanho do projeto:

```text
backend/
  app/
    main.py                  # composição da aplicação
    api/                     # rotas, dependências HTTP e schemas Pydantic
    application/             # casos de uso, portas, unidade de trabalho
    domain/                  # regras e erros de negócio independentes de framework
    infrastructure/          # modelos ORM, repositórios, hash e tokens
    core/                    # configuração e logging
  migrations/                # Alembic
  tests/                     # unitários, HTTP e PostgreSQL
src/
  index.html, style.css      # preservados e ampliados para login
  finance.js                # regras de apresentação/conversão preservadas
  api.js                    # transporte HTTP e tradução de contratos
  auth.js                   # estado de sessão
  script.js                 # integração gradual, sem reescrita total
tests/                      # suítes legadas preservadas
docs/projeto-final/          # documentação e futuras evidências
```

Rotas traduzem HTTP, não concentram regras. Casos de uso recebem identidade autenticada, validam domínio e coordenam transação. Repositórios aplicam filtro de proprietário sempre. A sessão SQLAlchemy é criada por requisição e encerrada ao final; unidade de trabalho define commit/rollback. Domínio não importa FastAPI nem SQLAlchemy. Não criar abstrações genéricas sem uso concreto.

## Modelo de dados proposto

| Entidade | Campos e constraints propostas |
|---|---|
| User | UUID, email normalizado único, nome, password_hash, ativo, token_version, created_at/updated_at UTC |
| Transaction | UUID, user_id FK obrigatório, descrição limitada, valor NUMERIC(14,2) positivo, tipo receita/despesa, método, categoria, data DATE, timestamps |
| Goal | UUID, user_id FK, nome, emoji limitado, alvo NUMERIC(14,2) positivo, atual NUMERIC(14,2) não negativo, timestamps |
| CalendarEvent | UUID, user_id FK, tipo enumerado, título, data DATE, valor opcional não negativo, observação limitada, timestamps |

Moeda das entidades financeiras: BRL, como no comportamento atual. Câmbio continua informativo e não reavalia automaticamente lançamentos. Meta pode superar o alvo; a barra visual permanece limitada a 100%, com valor real preservado. Evento não gera transação e tipo recorrente não agenda duplicações automaticamente. Esses contratos são propostas a validar na ERS.

Categorias e métodos permanecem atributos controlados; não acrescentar CRUD de categorias sem necessidade. Preferências visuais podem ficar locais. Usar Decimal no backend e string decimal na API (ex.: `"123.45"`); adaptador traduz nomes legados e valores para visualização, sem usar float para persistir dinheiro. Datas civis não sofrem conversão de fuso. Criar índices `(user_id, data, id)` e constraints no banco, não apenas no formulário.

IDs UUID exigem remover suposição de IDs numéricos nos handlers atuais. Não interpolar ID ou conteúdo do usuário em código inline; usar listeners/dataset e texto seguro. Importação mantém mapa do identificador legado para UUID, pois metas/eventos podem ter IDs repetidos.

## Contrato REST inicial

Prefixo `/api/v1`. Em todas as entidades, proprietário é obtido da sessão, nunca confiado ao corpo enviado pelo cliente.

| Rotas propostas | Comportamento |
|---|---|
| `POST /auth/register` | Cria usuário; 201, 409 para conflito e 422 para entrada inválida |
| `POST /auth/login` | Credenciais via corpo; token de acesso e validade; 401 genérico para credenciais inválidas, 429 para excesso |
| `GET /auth/me` | Perfil mínimo do usuário autenticado, sem hash |
| `POST /auth/logout` | Invalida versão de token do usuário e encerra sessão na UI; 204 |
| `/transactions`, `/goals`, `/events` | GET lista paginada e POST criação (201) |
| `/{entidade}/{id}` | GET detalhe (200), PATCH parcial (200), DELETE (204) |
| `GET /dashboard/summary` | Totais por período e usuário, histórico real e distribuições; nunca limitados à página da listagem |
| `GET /health/live`, `GET /health/ready` | Processo vivo e dependências disponíveis; sem detalhes internos sensíveis |

Listagem: `limit` limitado a 100, `offset` não negativo, ordem por data e ID; filtros de tipo, método e intervalo quando aplicáveis. Resposta `{items, total, limit, offset}`. Resumo informa o período aplicado. Data inicial/final inclui os limites, comportamento documentado e testado.

Detalhe inexistente ou de outro usuário retorna 404 para não revelar existência. Requisição sem autenticação retorna 401. Conflitos retornam 409; validação 422; erro inesperado 500 com mensagem genérica e `request_id`. Formato de erro proposto: `{error: {code, message, details, request_id}}`; não incluir SQL, stack, senhas ou tokens. Exceções de banco devem causar rollback.

Swagger precisa documentar tags, descrições, exemplos válidos/inválidos, filtros, paginação, autenticação, respostas e schemas. Testar o documento OpenAPI e executar requisições pela UI. Automação de schema não substitui revisão da documentação.

## Autenticação e proteção

Proposta inicial simples: JWT de acesso curto (15 minutos), armazenado somente em memória no frontend. Ao recarregar/expirar, novo login; sem refresh token nesta primeira entrega. Validar assinatura com algoritmo fixo, `sub`, `exp`, `iss`, `aud` e versão do token; usuário ativo deve existir. Logout incrementa `token_version` e invalida tokens anteriores daquele usuário, inclusive de outras abas — comportamento deve constar na ERS. Segredo aleatório é carregado de ambiente e nunca versionado; fail-fast quando ausente.

Argon2id com salt individual gerado pela biblioteca e custo medido no ambiente. A OWASP recomenda Argon2id e oferece parâmetros mínimos de referência; partir de pelo menos 19 MiB, duas iterações e paralelismo 1, ajustando por medição: [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html). Não criptografar senha reversivelmente nem usar SHA-256 puro para esse fim.

Senha não aparece em logs, OpenAPI de resposta ou serialização ORM. Definir limites de entrada e rate limiting de login, com retorno genérico para credenciais inválidas. HTTPS é obrigatório no deploy público. Desenvolvimento local usa loopback. Mesma origem evita CORS desnecessário; se forem origens distintas, allowlist explícita. Token em memória não elimina XSS: corrigir interpolação insegura antes de habilitar sessão real. Se futuramente houver cookie/refresh, projetar HttpOnly/Secure/SameSite e defesa CSRF, sem acrescentá-los implicitamente agora.

## Implantação e operação

Compose proposto: `db` (PostgreSQL com volume e healthcheck), `migrate` (Alembic antes da API), `api` (FastAPI), `web` (servidor de estáticos com proxy `/api`) e perfil de testes. Somente a porta web fica publicada em loopback na demonstração; banco fica na rede interna. Aplicação com usuário sem privilégio e credenciais de banco limitadas; migração usa credencial apropriada. Não usar `create_all` como substituto das migrações.

Separar banco de testes do banco de demonstração. Preparar seed explícito com dados fictícios e credenciais fornecidas localmente; nunca hardcode de senha real. Reiniciar serviços deve preservar dados no volume. Backups e restauração precisam ser ensaiados; não usar `down -v` como comando normal. Preservar os testes atuais no Compose e na CI, adicionando integração PostgreSQL e logs como artifacts.

A estratégia pública de hospedagem fica pendente: Pages é estático. Para apresentação, Compose local completo é suficiente e reduz dependência de internet após preparo. Distribuir Chart.js e fontes localmente quando viável; manter câmbio com mensagem de indisponibilidade e dados de demonstração claramente rotulados.

## Diagramas preliminares para revisão

Os desenhos abaixo documentam a proposta. Não são evidência de software implementado. O diagrama formal de casos de uso UML deve ser produzido na etapa documental; o mapa abaixo é apenas sua especificação inicial.

Casos de uso: visitante cadastra-se e faz login; usuário autenticado gerencia transações, metas e eventos, consulta dashboard/distribuição, usa calendário e câmbio, altera aparência e encerra sessão. Falhas incluem credencial inválida, sessão expirada, entrada inválida e objeto indisponível. Serviço de câmbio é ator externo apenas da consulta de cotações.

```mermaid
erDiagram
  USER ||--o{ TRANSACTION : possui
  USER ||--o{ GOAL : possui
  USER ||--o{ CALENDAR_EVENT : possui
  USER {
    uuid id PK
    string email UK
    string password_hash
    int token_version
  }
  TRANSACTION {
    uuid id PK
    uuid user_id FK
    decimal value
    string type
    date date
  }
  GOAL {
    uuid id PK
    uuid user_id FK
    decimal target
    decimal current
  }
  CALENDAR_EVENT {
    uuid id PK
    uuid user_id FK
    date date
    decimal value
  }
```

```mermaid
classDiagram
  class Transaction {
    UUID id
    UUID user_id
    Decimal value
    Date date
    validate()
  }
  class CreateTransaction {
    execute(actor, input)
  }
  class TransactionRepository {
    <<interface>>
    add(transaction)
    find_owned(user_id, id)
  }
  class SqlAlchemyTransactionRepository
  class UnitOfWork {
    commit()
    rollback()
  }
  CreateTransaction --> Transaction
  CreateTransaction --> TransactionRepository
  CreateTransaction --> UnitOfWork
  SqlAlchemyTransactionRepository ..|> TransactionRepository
```

```mermaid
sequenceDiagram
  actor U as Usuário
  participant F as Frontend
  participant A as API
  participant S as Caso de uso
  participant B as PostgreSQL
  U->>F: Envia login
  F->>A: POST /auth/login
  A->>B: Busca usuário
  B-->>A: Hash e estado
  A->>A: Verifica Argon2id
  alt Credenciais válidas
    A-->>F: JWT e expiração
    U->>F: Salva transação
    F->>A: POST /transactions com Bearer
    A->>A: Valida token e entrada
    A->>S: Criar para usuário autenticado
    S->>B: INSERT e commit
    B-->>S: Registro persistido
    S-->>A: Resultado
    A-->>F: 201 com registro
    F-->>U: Atualiza interface
  else Credenciais inválidas
    A-->>F: 401 genérico
    F-->>U: Mensagem de login inválido
  end
```

Na versão final, completar diagrama de classes com User/Goal/CalendarEvent e atributos, DER com constraints, casos de uso UML e sequências de leitura, atualização, exclusão e rollback; revisar contra o código efetivamente entregue.

## Arquitetura implementada — atualização da etapa autorizada

As seções anteriores registram a proposta. A solicitação posterior do usuário autorizou implementação; não constitui aceite acadêmico do professor. A estrutura efetiva está em `backend/app/{api,application,domain,infrastructure}`. O domínio não importa HTTP/ORM; rotas recebem DTOs, serviços coordenam regras/transações e repositórios aplicam proprietário. A fábrica de rotas elimina repetição mecânica dos três CRUDs, sem criar hierarquia de abstrações.

Entidades ORM: User, Transaction, Goal, CalendarEvent; auxiliares LoginBucket (HMAC de IP/email, contadores) e ImportBatch (digest por proprietário). Categorias/métodos são catálogos fixos com CHECK no banco, sem entidade Category mutável. IDs UUID; dinheiro NUMERIC(14,2); datas DATE; timestamps UTC; FKs RESTRICT. Excluir registro financeiro não exclui outras entidades; não existe endpoint de exclusão de conta. Índices por proprietário/data/ID ou proprietário/criação/ID apoiam consultas paginadas estáveis.

Nginx serve frontend e proxy de mesma origem. PostgreSQL 17 usa volume; serviço Alembic conclui antes da API. Papel de aplicação com DML e papel administrativo separado para migração. API roda sem root, sem porta publicada; UI em loopback. Swagger e assets visuais locais. Apenas câmbio consulta serviço externo. `backend/migrations/versions/0001_initial.py` é revisão explícita congelada; aplicação não usa create_all.

JWT HS256 de 15 minutos, versão revogável por usuário, Argon2id (64 MiB, três iterações, paralelismo 1), nenhuma credencial em DTO de saída. Token apenas em memória; reload pede login. Campos desconhecidos, owner e IDs em DTO de entrada são rejeitados. Estado e DOM financeiros são limpos no logout; texto interpolado é escapado. Navegação e layout existentes foram preservados.

Implementação verificada em testes HTTP e Chromium com SQLite temporário; PostgreSQL/Compose dependem de execução posterior. Diagramas anteriores continuam preliminares: revisão final deve incluir também as duas tabelas auxiliares e o proxy. [README](../../README.md) contém comandos e endpoints atuais.

## Integração do frontend em 13/12/2026

O cliente src/api.js mantém JWT em memória, descarta respostas de sessões anteriores e traduz falhas de transporte. src/auth.js controla validação, progresso, entrada e saída. O perfil vem da resposta autenticada e as opções de categoria e método vêm de GET /api/v1/catalogs. A interface só aparece após carregar os dados. src/script.js usa a versão da consulta para ignorar leituras ultrapassadas. Após escrita confirmada, recarrega listas e indicadores juntos. Se a leitura falha, encerra a sessão local e orienta nova entrada sem repetir a escrita. O logout sem conexão limpa a sessão local e informa que a revogação remota não foi confirmada. Apenas tema e barra lateral usam localStorage.
