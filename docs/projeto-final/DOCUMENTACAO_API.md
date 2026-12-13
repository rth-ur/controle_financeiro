# Documentação da API FinTrack

Contrato exportado diretamente da fábrica FastAPI. São 23 operações em 14 caminhos. O gerador consulta OpenAPI e Swagger pelo TestClient sem conexão ao banco.

## Endpoints

| Método | Rota | Finalidade | Bearer | Entrada | Sucesso | Erros declarados |
|---|---|---|---|---|---|---|
| POST | `/api/v1/auth/register` | Cadastrar usuário | Não | JSON Register | 201 UserOut | 401, 404, 409, 422, 429, 500, 503 |
| POST | `/api/v1/auth/login` | Entrar | Não | JSON Login | 200 TokenOut | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/auth/me` | Consultar identidade autenticada | Sim | — | 200 UserOut | 401, 404, 409, 422, 429, 500, 503 |
| POST | `/api/v1/auth/logout` | Encerrar sessões | Sim | — | 204 sem corpo | 401, 404, 409, 422, 429, 500, 503 |
| POST | `/api/v1/transactions` | Criar transações | Sim | JSON TransactionCreate | 201 TransactionOut | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/transactions` | Listar transações | Sim | limit (query); offset (query); date_from (query); date_to (query); type (query); method (query) | 200 Page_TransactionOut_ | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/transactions/{identifier}` | Detalhar registro de transações | Sim | identifier (path) | 200 TransactionOut | 401, 404, 409, 422, 429, 500, 503 |
| PATCH | `/api/v1/transactions/{identifier}` | Atualizar registro de transações | Sim | identifier (path); JSON TransactionPatch | 200 TransactionOut | 401, 404, 409, 422, 429, 500, 503 |
| DELETE | `/api/v1/transactions/{identifier}` | Excluir registro de transações | Sim | identifier (path) | 204 sem corpo | 401, 404, 409, 422, 429, 500, 503 |
| POST | `/api/v1/goals` | Criar metas | Sim | JSON GoalCreate | 201 GoalOut | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/goals` | Listar metas | Sim | limit (query); offset (query); date_from (query); date_to (query); type (query); method (query) | 200 Page_GoalOut_ | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/goals/{identifier}` | Detalhar registro de metas | Sim | identifier (path) | 200 GoalOut | 401, 404, 409, 422, 429, 500, 503 |
| PATCH | `/api/v1/goals/{identifier}` | Atualizar registro de metas | Sim | identifier (path); JSON GoalPatch | 200 GoalOut | 401, 404, 409, 422, 429, 500, 503 |
| DELETE | `/api/v1/goals/{identifier}` | Excluir registro de metas | Sim | identifier (path) | 204 sem corpo | 401, 404, 409, 422, 429, 500, 503 |
| POST | `/api/v1/events` | Criar eventos | Sim | JSON EventCreate | 201 EventOut | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/events` | Listar eventos | Sim | limit (query); offset (query); date_from (query); date_to (query); type (query); method (query) | 200 Page_EventOut_ | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/events/{identifier}` | Detalhar registro de eventos | Sim | identifier (path) | 200 EventOut | 401, 404, 409, 422, 429, 500, 503 |
| PATCH | `/api/v1/events/{identifier}` | Atualizar registro de eventos | Sim | identifier (path); JSON EventPatch | 200 EventOut | 401, 404, 409, 422, 429, 500, 503 |
| DELETE | `/api/v1/events/{identifier}` | Excluir registro de eventos | Sim | identifier (path) | 204 sem corpo | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/catalogs` | Consultar categorias e métodos | Sim | — | 200 CatalogOut | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/dashboard/summary` | Resumo mensal privado | Sim | month (query) | 200 SummaryOut | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/health/live` | Verificar processo | Não | — | 200 HealthOut | 401, 404, 409, 422, 429, 500, 503 |
| GET | `/api/v1/health/ready` | Verificar banco e schema | Não | — | 200 HealthOut | 401, 404, 409, 422, 429, 500, 503 |

Os handlers globais declaram o mesmo conjunto de erros para todas as rotas. Isso não significa que cada rota produza todos esses códigos em operação normal. 401 indica autenticação inválida, 404 recurso ausente ou de terceiro, 409 conflito, 422 entrada inválida, 429 limite de login, 500 falha inesperada e 503 persistência/schema indisponível. Métodos não implementados recebem 405. Erros possuem `error.code`, `message`, `details` e `request_id`.

## Schemas de entrada e saída

Os nomes abaixo correspondem aos componentes do [OpenAPI JSON](openapi.json). Campos obrigatórios aparecem marcados. Restrições adicionais e propriedades calculadas são descritas no contrato e na seção seguinte.

### CatalogOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| categories | array | Sim | `{}` |
| methods | array | Sim | `{}` |

### ErrorDetail

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| code | string | Sim | `{}` |
| message | string | Sim | `{}` |
| details | array | Não | `{"default": []}` |
| request_id | string | Sim | `{}` |

### ErrorResponse

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| error | ErrorDetail | Sim | `{}` |

### EventCreate

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| title | string | Sim | `{"maxLength": 150, "minLength": 1}` |
| type | string | Sim | `{"enum": ["salario", "extra", "fixo", "recorrente", "vencimento", "outro"]}` |
| date | string (date) | Sim | `{}` |
| value | number ou string ou null | Não | `{}` |
| notes | string ou null | Não | `{}` |

### EventOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| id | string (uuid) | Sim | `{}` |
| created_at | string (date-time) | Sim | `{}` |
| updated_at | string (date-time) | Sim | `{}` |
| title | string | Sim | `{}` |
| type | string | Sim | `{"enum": ["salario", "extra", "fixo", "recorrente", "vencimento", "outro"]}` |
| date | string (date) | Sim | `{}` |
| value | string ou null | Sim | `{}` |
| notes | string ou null | Sim | `{}` |

### EventPatch

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| title | string ou null | Não | `{}` |
| type | string ou null | Não | `{}` |
| date | string (date) ou null | Não | `{}` |
| value | number ou string ou null | Não | `{}` |
| notes | string ou null | Não | `{}` |

### GoalCreate

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| name | string | Sim | `{"maxLength": 100, "minLength": 1}` |
| target | number ou string | Sim | `{}` |
| current | number ou string | Não | `{"default": "0.00"}` |
| emoji | string ou null | Não | `{}` |

### GoalOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| id | string (uuid) | Sim | `{}` |
| created_at | string (date-time) | Sim | `{}` |
| updated_at | string (date-time) | Sim | `{}` |
| name | string | Sim | `{}` |
| target | string | Sim | `{}` |
| current | string | Sim | `{}` |
| emoji | string ou null | Sim | `{}` |
| progress | string | Sim | `{}` |
| remaining | string | Sim | `{}` |
| completed | boolean | Sim | `{}` |

### GoalPatch

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| name | string ou null | Não | `{}` |
| target | number ou string ou null | Não | `{}` |
| current | number ou string ou null | Não | `{}` |
| emoji | string ou null | Não | `{}` |

### HealthOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| status | string | Sim | `{}` |

### Login

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| email | string (email) | Sim | `{"maxLength": 254}` |
| password | string | Sim | `{"maxLength": 128, "minLength": 1}` |

### MonthOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| income | string | Sim | `{}` |
| expenses | string | Sim | `{}` |
| balance | string | Sim | `{}` |
| month | string | Sim | `{}` |

### Page_EventOut_

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| items | array | Sim | `{}` |
| total | integer | Sim | `{}` |
| limit | integer | Sim | `{}` |
| offset | integer | Sim | `{}` |

### Page_GoalOut_

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| items | array | Sim | `{}` |
| total | integer | Sim | `{}` |
| limit | integer | Sim | `{}` |
| offset | integer | Sim | `{}` |

### Page_TransactionOut_

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| items | array | Sim | `{}` |
| total | integer | Sim | `{}` |
| limit | integer | Sim | `{}` |
| offset | integer | Sim | `{}` |

### Register

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| email | string (email) | Sim | `{"maxLength": 254}` |
| password | string | Sim | `{"maxLength": 128, "minLength": 15}` |
| name | string | Sim | `{"maxLength": 100, "minLength": 1}` |

### SummaryOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| income | string | Sim | `{}` |
| expenses | string | Sim | `{}` |
| balance | string | Sim | `{}` |
| month | string | Sim | `{}` |
| date_from | string (date) | Sim | `{}` |
| date_to | string (date) | Sim | `{}` |
| savings_rate | string ou null | Sim | `{}` |
| balance_change | string | Sim | `{}` |
| income_change_percent | string ou null | Sim | `{}` |
| expenses_change_percent | string ou null | Sim | `{}` |
| history | array | Sim | `{}` |
| categories | object | Sim | `{}` |
| methods | object | Sim | `{}` |

### TokenOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| access_token | string | Sim | `{}` |
| token_type | string | Não | `{"default": "bearer"}` |
| expires_in | integer | Sim | `{}` |
| user | UserOut | Sim | `{}` |

### TransactionCreate

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| description | string | Sim | `{"maxLength": 200, "minLength": 1}` |
| value | number ou string | Sim | `{}` |
| type | string | Sim | `{"enum": ["receita", "despesa"]}` |
| method | string | Sim | `{}` |
| category | string | Sim | `{}` |
| date | string (date) | Sim | `{}` |

### TransactionOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| id | string (uuid) | Sim | `{}` |
| created_at | string (date-time) | Sim | `{}` |
| updated_at | string (date-time) | Sim | `{}` |
| description | string | Sim | `{}` |
| value | string | Sim | `{}` |
| type | string | Sim | `{"enum": ["receita", "despesa"]}` |
| method | string | Sim | `{}` |
| category | string | Sim | `{}` |
| date | string (date) | Sim | `{}` |

### TransactionPatch

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| description | string ou null | Não | `{}` |
| value | number ou string ou null | Não | `{}` |
| type | string ou null | Não | `{}` |
| method | string ou null | Não | `{}` |
| category | string ou null | Não | `{}` |
| date | string (date) ou null | Não | `{}` |

### UserOut

| Campo | Tipo | Obrigatório | Restrições declaradas |
|---|---|---|---|
| id | string (uuid) | Sim | `{}` |
| name | string | Sim | `{}` |
| email | string | Sim | `{}` |

## Contratos complementares

Dinheiro de entrada exige string decimal sem sinal ou expoente, por exemplo `"125.50"`. O validador personalizado rejeita números JSON mesmo quando a representação Decimal automática do OpenAPI os inclui. Esse é um limite conhecido do schema gerado. Frações de centavo são rejeitadas, zeros excedentes são normalizados e o máximo por registro é 999999999999.99. Datas civis exigem YYYY-MM-DD. Campos desconhecidos são proibidos.

PATCH deve conter ao menos um campo. null só é aceito em emoji, notes e value de evento. IDs, proprietário e timestamps não podem ser enviados. Categorias e métodos são obtidos por GET /api/v1/catalogs, sem operações de alteração. O perfil permite consulta, sem atualização de conta.

Listagem usa limit padrão 20, máximo 100, offset mínimo zero. Ordenação por data decrescente e ID ascendente, ou criação para metas. Transações aceitam type, method e datas inclusivas. Eventos recusam method. Metas recusam filtros de tipo, método e data, embora os parâmetros sejam exibidos pela fábrica compartilhada no Swagger.

Resumo mensal usa YYYY-MM, ano mínimo 0002, padrão America/Sao_Paulo. Agregados não dependem da paginação. Categorias somam despesas e métodos somam receitas e despesas. Ausência de base percentual resulta em null.

## Uso pelo Swagger

Abra /docs, cadastre usuário sintético e execute POST /api/v1/auth/login. Copie apenas access_token em Authorize. Execute um POST de transação usando o exemplo do schema e consulte GET /api/v1/transactions. DELETE exige o UUID retornado. Logout revoga todos os tokens anteriores do usuário. A documentação usa assets locais.

## Reprodução e limites

Execute `python -m scripts.export_documentation` na raiz com as dependências de desenvolvimento instaladas. A exportação valida /openapi.json, /docs e o bundle local. Não substitui os testes de endpoints com banco. Resultados funcionais e pendências PostgreSQL estão em [RELATORIO_TESTES.md](RELATORIO_TESTES.md).
