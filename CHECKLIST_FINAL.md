# FinTrack • Checklist final de conformidade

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

## Antes da aula

- [ ] Confirmar com o professor como registrar a ausência de divisão histórica. Não atribuir tarefas retroativamente sem prova.
- [ ] Revisar arquitetura e organização com o grupo, conferir os documentos e validar o link da revisão publicada.
- [ ] Ensaiar na máquina da apresentação com Docker iniciado, porta disponível e PDFs locais.
- [ ] Apresentar à turma e registrar o resultado real.

O deploy público e a aprovação da CI não são requisitos expressos. A execução 49200009047 passou na base 2647460, após a falha histórica E11–13.
