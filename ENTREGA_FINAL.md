# FinTrack — entrega do projeto final de Backend

<<<<<<< HEAD
CEUB • Engenharia de Software • Professor Daniel Lim-Apo
Grupo informado • Wendel Cavalcante, Arthur Clemente e Wadson Venancio

**Versão candidata local de 14/12/2026** com base em 67d8c6d e revisões posteriores ainda sem commit. O SHA identifica a base. O arquivo SHA256SUMS.txt da entrega identifica os artefatos distribuídos.
=======
CEUB · Engenharia de Software · Professor Daniel Lim-Apo.
Integrantes informados: **Arthur Clemente, Wendel Cavalcante e Wadson Venancio**. Não foram confirmadas atribuições individuais ou datas de trabalho.

**Pacote candidato de 15/12/2026. A entrega acadêmica ainda não está concluída.** A auditoria registra 18/23 critérios comprovados, quatro parciais e um não atendido. Preparar os arquivos não elimina essas pendências.
>>>>>>> 3aa728d (Zip projeto final)

## Repositório e versão

[Repositório GitHub](https://github.com/rth-ur/controle_financeiro). Commit-base desta preparação: **67d8c6d42dc47279cd0327721ee437a29ca909d2**. O ZIP inclui as mudanças locais posteriores de preparação e não deve ser identificado apenas pelo SHA-base. **VERSAO_ENTREGA.json**, dentro do ZIP e na pasta externa, registra o hash de cada arquivo. **SHA256SUMS.txt** verifica o pacote, exceto o próprio manifesto. Nenhum commit, push, merge ou release foi executado nesta preparação.

## Entregáveis

<<<<<<< HEAD
No repositório, os originais da série 01–07 ficam em docs/projeto-final/. O ZIP de código mantém esses originais para preservar os links do README. A pasta PDF facilita a leitura direta. Os recursos de interface e Swagger em src/vendor/ e backend/app/static/ são necessários para a execução local.
=======
Pasta preparada: `entrega/FinTrack-2026-12-15-67d8c6d/`, ignorada pelo Git.
>>>>>>> 3aa728d (Zip projeto final)

**Para enviar ao professor, use apenas Para_o_professor/: cinco PDFs (01–05), os slides 06, o ZIP limpo e a identificação do projeto.** Os diagramas estão no documento 03. O roteiro 07, editáveis, auditorias, logs e manifestos são apoio da equipe; não precisam ser enviados como anexos separados. O repositório GitHub continua indicado no arquivo de identificação.

<<<<<<< HEAD
Extraia o pacote e depois FinTrack_Fonte.zip em uma pasta nova. Instale Python 3.12 ou 3.13 e Docker Desktop com containers Linux. Abra PowerShell na pasta FinTrack que contém compose.yaml. Escolha um nome de projeto exclusivo e uma porta livre. Execute uma linha por vez e preserve as variáveis ao trocar de terminal.
=======

| Conteúdo | Local no pacote | Finalidade |
|---|---|---|
| Código-fonte | Para_o_professor/FinTrack_Fonte.zip → FinTrack/ | Backend, frontend, Compose/Dockerfiles, migração, testes, scripts, manifestos e documentação completa |
| Guia inicial | LEIA-ME.md | Extração e links para os documentos |
| Documentos organizados | Documentos/docs/projeto-final/ | Série 01–07 em PDF, seis DOCX, um PPTX, diagramas e evidências |
| Identificação verificável | VERSAO_ENTREGA.json e SHA256SUMS.txt | Commit-base, arquivos do snapshot e integridade |
| Checklist e validação | Documentos/CHECKLIST_FINAL.md e Documentos/docs/projeto-final/VALIDACAO_ENTREGA.md | Requisito → prova, comandos testados e limitações |

Documentos da série: [01 BRD](docs/projeto-final/01_BRD_FinTrack.pdf), [02 ERS/SRS](docs/projeto-final/02_ERS_SRS_FinTrack.pdf), [03 documentação técnica](docs/projeto-final/03_Documentacao_Tecnica.pdf), [04 planejamento](docs/projeto-final/04_Planejamento_Projeto.pdf), [05 evidências](docs/projeto-final/05_Documento_Evidencias_FinTrack.pdf), [06 apresentação](docs/projeto-final/06_Apresentacao_FinTrack.pdf) e [07 roteiro](docs/projeto-final/07_Roteiro_Apresentacao.pdf). Os PDFs de 13/12 são registros históricos; acompanham-nos a auditoria e a validação atualizadas, sem adulterar capturas antigas.

Os mesmos documentos ficam no ZIP para preservar links relativos. Assets em src/vendor e backend/app/static, com suas licenças, são necessários ao funcionamento offline e foram mantidos. Não incluem node_modules nem bibliotecas Python instaladas. Manifestos e requisitos com versões fixadas, fontes .in, workflow e migrações foram preservados. O projeto não usa npm install para executar o frontend; package.json é suficiente para seus comandos Node e nenhum lockfile existente deve ser removido.

## Reprodução no Windows

Extraia o ZIP em uma pasta nova e abra PowerShell dentro de FinTrack/, onde estão README.md e compose.yaml. Instale Python 3.12/3.13 e Docker Desktop com containers Linux/Compose v2. Abra Docker Desktop. O primeiro build precisa de internet. Se necessário, configure FINTRACK_PYTHON com o caminho absoluto do Python instalado. O atalho também procura .venv, py -3.13, py -3.12 e python.
>>>>>>> 3aa728d (Zip projeto final)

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

Execute uma linha por vez. Use um nome de projeto exclusivo e uma porta livre; repita as variáveis se trocar de janela. Diagnóstico não altera arquivos. Iniciar cria .env somente se ausente e aguarda banco, migração, API e web. Saude mostra a URL efetiva e confere readiness, OpenAPI e Swagger. Testes executa ambos os perfis com banco separado. Parar chama stop e preserva o volume; não há limpeza automática nem down -v.

Por padrão: http://127.0.0.1:8080/ e http://127.0.0.1:8080/docs. Se a porta mudar, use os endereços exibidos. Não compartilhe .env, senha, token ou dados pessoais. O banco não publica porta externa.

<<<<<<< HEAD
## Demonstração em sala

1. Mostre a saúde e o Swagger. Cadastre uma conta vazia e faça login.
2. Crie uma receita de 4200 e despesas de 385 e 120. Edite 385 para 410. Adicione e remova um lançamento de 35. Confira o saldo de 3670.
3. Crie, consulte, edite e exclua uma meta e um evento. Confira que o saldo permanece igual. Entre com uma segunda conta vazia para demonstrar isolamento.
4. Mostre os testes e encerre com parar. Os PDFs 06 e 07 servem de apoio. Registre data, equipamento, falas e resultado do ensaio.

## Pendências antes da entrega definitiva

- Falta confirmar prazo, capacidade e registros de distribuição individual de tarefas ou datas por integrante. Os ciclos relativos e o Git não suprem essa exigência.
- A confirmação da versão final acessível ao professor no GitHub e a apresentação em sala continuam pendentes.
- A CI aprovada em 49200009047 cobre a base histórica 2647460. Restauração, carga e acessibilidade integral são metas adicionais ainda sem prova.
- A auditoria registra aderência parcial à arquitetura limpa e ao Clean Code. Consulte CHECKLIST_FINAL.md.
=======
## Demonstração

`dados` cria uma nova conta fictícia a cada execução; a senha é digitada localmente, sem ser impressa. Confere três transações, uma meta, um evento e saldo de R$ 3.670,00. A conta começa a ser criada somente após verificar saúde; se houver falha intermediária, confira os registros antes de repetir. Não é importação de dados pessoais.
>>>>>>> 3aa728d (Zip projeto final)

Para demonstrar desde uma conta vazia, pule dados e siga APRESENTACAO.md: receita 4200, Mercado 385→410, Transporte 120, item temporário 35 excluído. Saldo final 3670. Crie/edite/exclua uma meta e um evento, sem alterar o saldo das transações. Mostre segundo usuário sem acesso aos dados, consulta anônima 401, readiness 200, Swagger autorizado e testes. Recarregar pede login; token dura 15 minutos. Câmbio depende da internet, mas não bloqueia os CRUDs. Configurações demonstrativas não são recursos implementados.

Ensaie na máquina definitiva, registre os resultados e distribua as falas. PDF 06 e roteiro 07 servem de apoio; não comprovam apresentação à turma.

## Pendências reais

- **Obrigatórias:** cronograma sem calendário confirmado e divisão individual de tarefas não documentada. Não inventar dados históricos.
- **Obrigatórias/qualidade:** aderência parcial à arquitetura limpa e Clean Code, conforme auditoria; refatoração relevante não executada nesta preparação.
- **Demonstração:** Docker ausente na máquina desta preparação. A reprodução local parcial e a CI do commit-base não substituem o ensaio completo do pacote na sala, com PostgreSQL e persistência após reinício. Apresentação à turma não verificada.
- **Publicação:** mudanças locais do pacote ainda precisam de revisão e disponibilização da revisão final ao professor.
- **Metas próprias/opcionais:** restauração de backup, carga/p95 e acessibilidade integral continuam sem comprovação completa; não são novos mínimos textuais do professor.

Detalhes: [auditoria](docs/projeto-final/AUDITORIA_FINAL.md), [pendências](docs/projeto-final/PENDENCIAS_FINAIS.md), [checklist final](CHECKLIST_FINAL.md) e [validação](docs/projeto-final/VALIDACAO_ENTREGA.md). A CI atual do commit-base é a [execução 49438487951](https://github.com/rth-ur/controle_financeiro/actions/runs/49438487951), aprovada; a falha 49029069195 é histórica.

## Comandos Git sugeridos — não executados

Na cópia Git original, revise a branch, o diff e os arquivos. Não inclua entrega/, .env, bancos ou ambientes. A lista abaixo cobre as mudanças desta preparação; ajuste-a se houver outras alterações legítimas.

```powershell
git status --short
git branch --show-current
git diff --check
<<<<<<< HEAD
git add -- .gitignore README.md fintrack.cmd scripts/apresentacao.py ENTREGA_FINAL.md CHECKLIST_FINAL.md docs/projeto-final/PLANEJAMENTO.md docs/projeto-final/CHECKLIST_ENTREGA.md
=======
git diff --stat
git add -- .gitignore .github/workflows/ci.yml README.md APRESENTACAO.md COMANDOS_APRESENTACAO.txt ENTREGA_FINAL.md CHECKLIST_FINAL.md fintrack.cmd scripts/apresentacao.py scripts/package_delivery.py scripts/tests/test_delivery.py docs/projeto-final
>>>>>>> 3aa728d (Zip projeto final)
git diff --cached --stat
git diff --cached --check
git diff --cached
git commit -m "Prepara pacote e reproducao da entrega FinTrack"
```

**Somente após autorização explícita**, publicar a branch revisada:

```powershell
git push -u origin HEAD
```

O push pode iniciar a CI. Confirmar resultado e acesso do professor ao novo SHA. Não é necessário merge ou release para testar este pacote; nenhum deles foi criado. Para regenerar o pacote, use `python scripts/package_delivery.py --output entrega/FinTrack-nova-revisao` com um Python válido e destino ainda inexistente.
