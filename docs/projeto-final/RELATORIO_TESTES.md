# Relatório de testes

Execução em 13/12/2026, America/Sao_Paulo. Versão-base `eaba0af8c782a1637353740333967657dc72b80a`, com alterações locais identificadas por SHA-256 em [manifest.json](evidencias/manifest.json). O manifesto distingue a versão testada de um commit limpo. Executor técnico foi o assistente, sem atribuição de contribuição acadêmica individual.

| Suíte | Executados | Aprovados | Reprovados | Ignorados |
|---|---:|---:|---:|---:|
| Pytest backend | 40 | 40 | 0 | 0 |
| Pytest legado | 16 | 16 | 0 | 0 |
| Node | 12 | 12 | 0 | 0 |
| Smoke Chromium | 1 roteiro | 1 | 0 | 0 |

São 68 casos automatizados das suítes e um roteiro browser. A contagem de Pytest inclui parametrizações, cujos nomes estão no JUnit. Nenhum caso anterior foi excluído. O aviso de depreciação do transporte httpx do TestClient permanece visível. Docker indisponível é uma verificação bloqueada, fora da contagem de testes ignorados.

## Cobertura medida

Escopo `backend/app`, sem CLI de importação, migrações ou JavaScript. Foram cobertas 675 de 693 instruções (97,40%) e 71 de 88 ramificações (80,68%). Cobertura combinada de 95,52%, arredondada para 96% na saída textual. Não foi imposto limiar artificial. Arquivos [JSON](evidencias/coverage.json) e [XML](evidencias/coverage.xml) detalham os trechos não executados.

## Cenários e rastreabilidade

| Solicitação | Evidência |
|---|---|
| Cadastro válido, duplicado e senha com hash | test_registration_credentials_and_duplicate |
| Login válido/incorreto e validação sem exposição | test_login_messages_and_validation_redaction e fixture account |
| Sem token, token inválido/expirado/inativo/revogado | test_invalid_tokens e test_logout_revokes_all_tokens |
| CRUD de transações, metas e eventos, proteção entre usuários | test_owned_crud, parametrizado nas três entidades |
| Dinheiro inválido, limites e campos imutáveis | test_money_rejects_invalid_without_writing e test_patch_validation_and_boundaries |
| Recurso inexistente e conteúdo SQL literal | test_sql_payload_is_literal_and_missing_resource |
| Saldo, períodos, distribuição e paginação | test_summary_precision_periods_and_mutations e test_pagination_filters_and_catalog |
| Persistência, integridade e rollback | test_integrity.py, test_import.py e test_migration_matches_models |
| Erros sem detalhes sensíveis | test_unexpected_error_redacted e test_unavailable_database_does_not_expose_driver_details |
| CORS, segredos, regras puras e expiração de bloqueio | test_security_review.py, cinco novos casos relevantes |
| UI, dois usuários, CRUD, recarga, falhas, temas e Swagger | scripts/smoke_browser.py |

Categorias seguem catálogo fixo aprovado, com consulta e rejeição de mutação testadas. CRUD de categorias personalizadas não faz parte da modelagem atual.

## Ambiente e reprodução

Python 3.13.5 no Windows, banco SQLite temporário criado por Alembic, dados sintéticos. Testes habilitam FKs e usam limpeza isolada. O modo PostgreSQL exige banco local dedicado com sufixo `_test` e schema aleatório. Não foi utilizado serviço de produção.

Instale `backend/requirements-quality.txt` e execute `python scripts/collect_quality_evidence.py`. O script grava comando, início com fuso, código de saída e saída real. A execução foi feita com `.venv/Scripts/python.exe`. Consulte [pytest](evidencias/pytest.txt), [JUnit](evidencias/pytest.xml), [Node](evidencias/node.txt), [browser](evidencias/browser.txt), [lint](evidencias/lint.txt), [formatação](evidencias/format.txt) e [Docker](evidencias/docker.txt).

## Limites da comprovação

Docker e psql não foram encontrados. YAML foi analisado estruturalmente, mas build, containers, healthchecks em rede, migração PostgreSQL, concorrência, reinício de volume e restauração continuam bloqueados neste ambiente. O workflow prevê PostgreSQL e Compose, porém não foi executado no GitHub nesta etapa. GitHub Pages só serve arquivos estáticos e segue opt-in.

Para homologar a stack final, usar os comandos do README, executar a suíte PostgreSQL, criar dados sintéticos, reiniciar serviços e comparar registros/saldo, depois restaurar backup em banco descartável. Acessibilidade completa, carga e expiração natural da UI continuam pendentes. Cobertura alta não comprova esses comportamentos.
