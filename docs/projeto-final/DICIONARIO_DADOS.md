# Dicionário físico do banco

Gerado da metadata SQLAlchemy com tipos PostgreSQL. A tabela alembic_version é administrada pelo Alembic e aparece separadamente no DER.

## login_buckets

| Coluna | Tipo PostgreSQL | Nulo | Chave |
|---|---|---|---|
| key | VARCHAR(64) | False | PK |
| window_start | INTEGER | False | — |
| count | INTEGER | False | — |

Índices adicionais 

## users

| Coluna | Tipo PostgreSQL | Nulo | Chave |
|---|---|---|---|
| name | VARCHAR(100) | False | — |
| email | VARCHAR(254) | False | UK |
| password_hash | VARCHAR(255) | False | — |
| active | BOOLEAN | False | — |
| token_version | INTEGER | False | — |
| id | UUID | False | PK |
| created_at | TIMESTAMP WITH TIME ZONE | False | — |
| updated_at | TIMESTAMP WITH TIME ZONE | False | — |

Índices adicionais 

## events

| Coluna | Tipo PostgreSQL | Nulo | Chave |
|---|---|---|---|
| title | VARCHAR(150) | False | — |
| type | VARCHAR(16) | False | — |
| date | DATE | False | — |
| value | NUMERIC(14, 2) | True | — |
| notes | VARCHAR(1000) | True | — |
| user_id | UUID | False | FK |
| id | UUID | False | PK |
| created_at | TIMESTAMP WITH TIME ZONE | False | — |
| updated_at | TIMESTAMP WITH TIME ZONE | False | — |

Índices adicionais ix_events_owner_date (user_id, date, id)

## goals

| Coluna | Tipo PostgreSQL | Nulo | Chave |
|---|---|---|---|
| name | VARCHAR(100) | False | — |
| target | NUMERIC(14, 2) | False | — |
| current | NUMERIC(14, 2) | False | — |
| emoji | VARCHAR(32) | True | — |
| user_id | UUID | False | FK |
| id | UUID | False | PK |
| created_at | TIMESTAMP WITH TIME ZONE | False | — |
| updated_at | TIMESTAMP WITH TIME ZONE | False | — |

Índices adicionais ix_goals_owner_created (user_id, created_at, id)

## import_batches

| Coluna | Tipo PostgreSQL | Nulo | Chave |
|---|---|---|---|
| user_id | UUID | False | FK |
| source | VARCHAR(200) | False | — |
| digest | VARCHAR(64) | False | — |
| id | UUID | False | PK |
| created_at | TIMESTAMP WITH TIME ZONE | False | — |
| updated_at | TIMESTAMP WITH TIME ZONE | False | — |

Índices adicionais uq_import_owner_digest (user_id, digest) UNIQUE

## transactions

| Coluna | Tipo PostgreSQL | Nulo | Chave |
|---|---|---|---|
| description | VARCHAR(200) | False | — |
| value | NUMERIC(14, 2) | False | — |
| type | VARCHAR(7) | False | — |
| method | VARCHAR(20) | False | — |
| category | VARCHAR(32) | False | — |
| date | DATE | False | — |
| user_id | UUID | False | FK |
| id | UUID | False | PK |
| created_at | TIMESTAMP WITH TIME ZONE | False | — |
| updated_at | TIMESTAMP WITH TIME ZONE | False | — |

Índices adicionais ix_transactions_owner_date (user_id, date, id)
