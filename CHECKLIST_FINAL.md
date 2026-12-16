# FinTrack — checklist final de entrega

<<<<<<< HEAD
Revisão local de 14/12/2026. Este quadro atualiza o estado dos artefatos após a auditoria. Os números 01–07 indicam os documentos finais. E01–E53 remetem a docs/projeto-final/evidencias/INDICE_EVIDENCIAS.md dentro do código. Os PDFs registram uma etapa anterior. Consulte também [R1](docs/requisitos_professor/Requisito1.txt), [R2](docs/requisitos_professor/Requisito2.txt), [auditoria](docs/projeto-final/AUDITORIA_FINAL.md) e VALIDACAO.txt no pacote.

| Critério do professor | Situação | Prova ou lacuna |
|---|---|---|
| BRD com objetivos, escopo, problema, stakeholders, necessidades, regras, critérios e PDF | Comprovado | 01 §§1–10, incluindo fluxos recomendados |
| ERS/SRS com requisitos funcionais e não funcionais | Comprovado | 02, RF01–18, RNF01–12 e TA01–24 |
| Planejamento e execução | Comprovado | 04, E30–34 e 05 §§2–3 |
| Cronograma | Parcial | PLANEJAMENTO.md propõe 13 semanas em cinco ciclos. Prazo e capacidade sem confirmação |
| Divisão de tarefas | Não atendido | 04 §5 registra papéis propostos, sem atribuição individual comprovada |
| Casos de uso, classes, entidade-relacionamento e sequência | Comprovado | Diagramas 2–5 do documento 03 e arquitetura na figura 1 |
| API REST e linguagem permitida | Comprovado | FastAPI, backend/app/api/routes.py, E06 e E53 |
| Tela e lógica de login | Comprovado | src/auth.js, E17–18 e E29 |
| Autenticação e isolamento | Comprovado nos casos locais | E36–39 e backend/tests/test_api.py |
| Credenciais protegidas | Comprovado nos casos locais | Argon2id, infrastructure/security.py e teste de cadastro |
| CRUD completo das entidades principais | Comprovado | E06, E20–26, E45–53 e test_owned_crud |
| Swagger navegável | Comprovado localmente | /docs, /openapi.json, E03 e E07 |
| Tratamento de erros | Comprovado nos cenários locais | E19, E29, E36–37, api/errors.py e testes |
| Cinco testes ou mais | Comprovado | E38–44, 44 casos de backend na revisão atual e 28 legados, incluindo parametrizações |
| Banco em Docker | Comprovado | compose.yaml, E14–16 e auditoria de persistência |
| ORM e migrações | Comprovado | SQLAlchemy, Alembic 0001, E08–10 |
| Arquitetura limpa | Parcial | Serviços dependem de classes concretas de infraestrutura. Documento 03 §2 |
| Modularidade e organização | Comprovado no backend | E04–05 e 03 §4 |
| Clean Code | Parcial | Ruff aprovado, responsabilidades concentradas em src/script.js e eventos no HTML |
| README e guia | Disponíveis | README.md, APRESENTACAO.md e fintrack.cmd |
| Análise de requisitos, arquitetura e tecnologias | Comprovado | 01, 02 e 03 |
| Código compactado e GitHub do grupo | Parcial | FinTrack_Fonte.zip e repositório existente. Revisão publicada e acesso ainda a conferir |
| Evidências profissionais | Produzido | 05 com cabeçalho, rodapé, figuras, execução e matriz. Mantida a lacuna sobre divisão de tarefas |
| Apresentação à turma | Pendente | 06 e 07 disponíveis. Ensaio local não equivale à apresentação em sala |
=======
Preparação de 15/12/2026, base 67d8c6d e mudanças locais. Fontes: [Requisito 1](docs/requisitos_professor/Requisito1.txt), [Requisito 2](docs/requisitos_professor/Requisito2.txt) e [auditoria independente](docs/projeto-final/AUDITORIA_FINAL.md). **18 de 23 critérios comprovados, quatro parciais e um não atendido.** Os caminhos documentais da tabela são relativos a docs/projeto-final; os de código referem-se à raiz/backend/app conforme indicado. Resultados históricos não são apresentados como nova execução.

| Nº | Referência | Critério | Classificação | Evidência e limites |
|---|---|---|---|---|
| 01 | BRD-01–08 | BRD | Atendido e comprovado | 01_BRD_FinTrack.pdf, 11 páginas, §§1–10: introdução, objetivo, escopo, problema, OB01–06, stakeholders, RB01–10, RN01–20 e CS01–08. PDF aberto, texto conferido e páginas 7/9 inspecionadas visualmente. Fluxos FP01–04 incluídos; são opcionais no R1. BRD.md preserva o levantamento anterior. |
| 02 | SRS-01–02 | ERS/SRS | Atendido e comprovado | ERS_SRS.md §§4–10 e 02_ERS_SRS_FinTrack.pdf: 18 RF, 12 RNF e 24 aceites rastreáveis. A existência da especificação não comprova todos os RNFs; carga, acessibilidade integral e restauração permanecem sem validação. |
| 03 | PLN-01 | Planejamento | Atendido e comprovado | PLANEJAMENTO.md A00–A12, dependências e esforço; 04_Planejamento_Projeto.pdf §§2–4 e REGISTRO_EXECUCAO.md. Proposta e reconstrução da execução são distinguidas. Soma das estimativas corrigida para 94–154 horas-pessoa. |
| 04 | PLN-01 | Cronograma | Parcialmente atendido | PLANEJAMENTO.md organiza cinco ciclos, mas não define duração das janelas, capacidade nem prazo confirmado. PDF 04 §§3–4 separa sequência proposta e datas do Git. Commits não comprovam início/fim de cada tarefa. Não se exige Gantt nem ferramenta específica. |
| 05 | PLN-02 | Divisão de tarefas | Não atendido | PLANEJAMENTO.md e PDF 04 §5 não vinculam pessoas a atividades realizadas. Nesta auditoria o usuário confirmou Arthur Clemente, Wendel Cavalcante e Wadson Venancio, sem atribuições ou datas. Papéis genéricos não atendem à divisão exigida. |
| 06 | UML-01–04 | Diagramas | Atendido e comprovado | diagramas/01-casos-de-uso.mmd, 02-classes.mmd, 03-entidade-relacionamento.mmd, 04-sequencia-login.mmd e 05-sequencia-transacao.mmd; SVG/PNG e PDF 03 §§2–7. Confrontados com models.py, routes.py, auth.py e finance.py. Classes reais, FKs RESTRICT e sequência commit/refresh correspondem ao código. Os desenhos são recortes, não contratos completos. |
| 07 | API-01 | API REST | Atendido e comprovado | backend/app/api/routes.py e src/api.js: 23 operações em 14 caminhos, verbos GET/POST/PATCH/DELETE, paginação e códigos HTTP. pytest local e smoke_browser exercitaram a API real. OpenAPI exportado comparado com a fábrica atual. |
| 08 | API-02 | Login | Atendido e comprovado | src/auth.js e src/index.html: cadastro, login, erro, logout e retorno ao login após reload. scripts/smoke_browser.py passou com API, Uvicorn e Chromium reais em banco SQLite temporário. |
| 09 | SEC-01/03 | Autenticação segura | Atendido e comprovado | infrastructure/security.py, api/dependencies.py e application/auth.py: assinatura HS256, claims obrigatórios, validade, usuário ativo, versão revogável e limite de tentativas persistido. test_invalid_tokens, test_logout_revokes_all_tokens e testes de rate limit passaram. Escopo: demonstração local; não é certificação de produção/HTTPS. |
| 10 | SEC-02 | Armazenamento de credenciais | Atendido e comprovado | backend/app/infrastructure/security.py usa Argon2id; test_registration_credentials_and_duplicate verifica hashes diferentes e válidos para a mesma senha. UserOut não expõe hash. scripts/configure_env.py gera segredos e .gitignore exclui .env. Credenciais sintéticas de testes não são credenciais de operação. |
| 11 | CRUD-01–03 | CRUD completo | Atendido e comprovado | resource_routes e FinanceService implementam criar/listar/detalhar/alterar/excluir transactions, goals e events. test_owned_crud verifica nova leitura após PATCH e 404 após DELETE e acesso de terceiro. Smoke de navegador passou nos três ciclos. Categorias são catálogo fixo (RF10/RN13); não há CRUD de usuários administrativos ou categorias prometido. |
| 12 | API-03 | Swagger | Atendido e comprovado | backend/app/main.py, schemas.py, routes.py e openapi.json: interface local, Bearer, schemas, exemplos e erros. Smoke carregou /docs sem rede externa. Corrigido tipo monetário no schema; quatro regressões confrontam schema e HTTP. Filtros compartilhados ainda aparecem para metas/eventos, mas a descrição avisa quais geram 422. |
| 13 | ERR-01 | Tratamento de erros | Atendido e comprovado | backend/app/api/errors.py e domain/errors.py: envelope com request_id, validação redigida, 401/404/409/422/429/500/503. test_unexpected_error_redacted e test_unavailable_database_does_not_expose_driver_details passaram. Falhas de banco foram injetadas; queda real de PostgreSQL não foi executada nesta rodada. |
| 14 | TST-01–02 | Pelo menos cinco testes automatizados | Atendido e comprovado | backend/tests/test_api.py, test_integrity.py, test_import.py e test_security_review.py: 44 execuções backend após correção; 16 pytest legadas e 12 Node adicionais. Total 72, incluindo parametrizações, sem contar o smoke. Há mais de cinco cenários distintos; ver pytest.xml e node.txt desta rodada. |
| 15 | DB-01 | Banco de dados em Docker | Atendido e comprovado | compose.yaml, backend/Dockerfile e deploy/init-db.sh. GitHub Actions 49200009047 no SHA 2647460: serviço PostgreSQL, testes de migração e job Compose com build, up --wait, readiness e suítes concluídos com sucesso. Evidência remota consultada nesta auditoria; Docker ausente nesta máquina. Persistência de volume só possui registro histórico, não novo ensaio local. |
| 16 | DB-02 | ORM | Atendido e comprovado | backend/app/infrastructure/models.py e repositories.py; backend/migrations/versions/0001_initial.py. SQLAlchemy real nas operações, constraints e índices. Migração aplicada em SQLite na rodada local; test_migration_matches_models passou. PostgreSQL passou na CI do SHA-base. |
| 17 | ARC-01 | Arquitetura limpa | Parcialmente atendido | domain/rules.py é independente, mas application/finance.py importa SQLAlchemy, Transaction e OwnedRepository concreto; application/auth.py acessa modelos; application/importing.py importa DTOs de api/schemas.py. Camadas existem, mas a direção das dependências não é integralmente invertida. Refatoração relevante não executada. |
| 18 | ARC-01 | Modularidade | Atendido e comprovado | backend/app separa API, aplicação, domínio e infraestrutura, com composição em main.py, handlers e schemas separados. resource_routes evita três implementações duplicadas de CRUD. Modularidade não implica aderência integral à arquitetura limpa. |
| 19 | CODE-01 | Clean Code | Parcialmente atendido | Ruff check e format aprovados; regras financeiras isoladas e DTOs tipados. src/script.js mantém estado global, nomes abreviados e várias responsabilidades; src/index.html contém handlers inline. Serviços/helpers têm tipagem parcial. São achados qualitativos concretos, sem impor um limite arbitrário de linhas. |
| 20 | DOC-01 | README | Atendido e comprovado | README.md inclui pré-requisitos, configuração, Compose, URLs, testes, migrações, tecnologias e limitações. Atualizado com resultados desta auditoria e ressalva do Python/Docker ausentes no PATH desta máquina. Guia local e CI fornecem evidência complementar; reprodução limpa na máquina da sala continua pendente. |
| 21 | REP-01–02 | Repositório GitHub | Atendido e comprovado | https://github.com/rth-ur/controle_financeiro: main remoto e HEAD inicial iguais a 26474603ed5081384693ca01f6251ac4c103c375. Consulta de branch e Actions confirmou acesso ao código-base. As correções e os relatórios desta rodada permanecem locais, sem push/merge; publicar a revisão final é ação de entrega pendente. |
| 22 | EVD-01 | Documento de evidências | Atendido e comprovado | 05_Documento_Evidencias_FinTrack.pdf: 24 páginas, cabeçalho, rodapé, sumário, figuras, legendas, planejamento, resultados e limites. Inspeção visual nas páginas 7/11/21 e leitura do texto. Os 53 hashes E01–E53 coincidiram. Este relatório e evidencias/auditoria-2026-12-14 complementam o recorte histórico de 13/12. |
| 23 | DEM-01 | Preparação da demonstração | Parcialmente atendido | APRESENTACAO.md, fintrack.cmd, scripts/apresentacao.py, PDFs 06/07 e PPTX organizam roteiro, dados, tempo e contingência. Smoke técnico passou. Faltam ensaio integral na máquina da sala, divisão das falas e prazo. Apresentação à turma: não verificada, obrigação futura distinta deste preparo. |
>>>>>>> 3aa728d (Zip projeto final)


## Preparação desta revisão

<<<<<<< HEAD
O deploy público e a aprovação da CI não são requisitos expressos. A execução 49200009047 passou na base 2647460, após a falha histórica E11–13.
=======
- [x] Instalar dependências e Chromium em cópia limpa extraída, executar 66 testes Python e 12 Node, smoke e helpers HTTP de saúde/dados. Escopo detalhado em VALIDACAO_ENTREGA.md.
- [x] Revisar 287 arquivos rastreados e regras de exclusão; preparar pacote com hashes, sem ambientes, caches ou .env reais.

- [x] Resolver marcadores de conflito do README preservando auditoria e link do PDF.
- [x] Atualizar identificação da versão, guia de instalação, comandos e pendências.
- [x] Atalhos Windows para diagnóstico, início, saúde, dados fictícios, app, Swagger, testes e parada sem apagar volume.
- [x] Preservar manifestos, versões fixadas, migrações, assets e licenças necessários à instalação.
- [x] Acrescentar testes de proteção dos scripts e empacotamento.
- [x] Consultar a CI 49438487951 do SHA-base: PostgreSQL, migrações, navegador e Compose aprovados; Pages pulado.
- [ ] Confirmar divisão individual, prazo e calendário com o grupo.
- [ ] Tratar as limitações de arquitetura limpa e Clean Code apontadas na auditoria.
- [ ] Ensaiar o pacote completo em Docker na máquina de apresentação, incluindo dados antes/depois de restart com mesmo volume.
- [ ] Realizar a apresentação em sala.
- [ ] Publicar a revisão final após autorização e conferir acesso do professor.

Conferência de ZIP, segredos, dependências instaladas do zero e comandos executados: [VALIDACAO_ENTREGA.md](docs/projeto-final/VALIDACAO_ENTREGA.md). Checklist operacional detalhada: [CHECKLIST_ENTREGA.md](docs/projeto-final/CHECKLIST_ENTREGA.md). O código-base está no GitHub; as alterações desta preparação não foram enviadas. Fluxos de processo BRD são recomendados; C# é preferência, não obrigação. CI verde, deploy público, DOCX, Gantt e percentual de cobertura não são mínimos textuais.
>>>>>>> 3aa728d (Zip projeto final)
