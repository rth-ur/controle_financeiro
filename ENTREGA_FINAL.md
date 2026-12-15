# FinTrack • Entrega do projeto de Backend

CEUB • Engenharia de Software • Professor Daniel Lim-Apo
Grupo informado • Wendel Cavalcante, Arthur Clemente e Wadson Venancio

**Versão candidata local de 14/12/2026** com base em 67d8c6d e revisões posteriores ainda sem commit. O SHA identifica a base. O arquivo SHA256SUMS.txt da entrega identifica os artefatos distribuídos.

[Repositório GitHub](https://github.com/rth-ur/controle_financeiro) • [Checklist de conformidade](CHECKLIST_FINAL.md)

## Conteúdo da pasta de entrega

| Arquivo ou pasta | Finalidade |
|---|---|
| FinTrack_Fonte.zip | Código, instruções, manifestos, licenças, migrações, testes, fontes Markdown, enunciados e evidências originais em docs/projeto-final/evidencias/ |
| PDF/01 a 05 | BRD, ERS/SRS, documentação técnica com diagramas, planejamento e relatório ilustrado de evidências |
| PDF/06 e 07 | Apresentação e roteiro de demonstração |
| Editaveis/ | Seis DOCX e um PPTX com notas do apresentador |
| CHECKLIST_FINAL.md | Situação por exigência e limites de comprovação |
| VALIDACAO.txt | Resumo da reprodução em cópia extraída |
| SHA256SUMS.txt | Hashes dos arquivos de entrega, exceto o próprio manifesto |

No repositório, os originais da série 01–07 ficam em docs/projeto-final/. O ZIP de código mantém esses originais para preservar os links do README. A pasta PDF facilita a leitura direta. Os recursos de interface e Swagger em src/vendor/ e backend/app/static/ são necessários para a execução local.

## Execução no Windows

Extraia o pacote e depois FinTrack_Fonte.zip em uma pasta nova. Instale Python 3.12 ou 3.13 e Docker Desktop com containers Linux. Abra PowerShell na pasta FinTrack que contém compose.yaml. Escolha um nome de projeto exclusivo e uma porta livre. Execute uma linha por vez e preserve as variáveis ao trocar de terminal.

```powershell
$env:COMPOSE_PROJECT_NAME = "fintrackaula"
$env:FINTRACK_PORT = "8080"
.\fintrack.cmd iniciar
.\fintrack.cmd saude
.\fintrack.cmd dados
.\fintrack.cmd app
.\fintrack.cmd swagger
.\fintrack.cmd testes
.\fintrack.cmd parar
```

O primeiro build exige internet. O .env real fica fora do pacote. Os exemplos e valores sintéticos em testes isolados e na configuração do banco de teste não são credenciais de usuário. Não os reutilize em serviços reais. O comando iniciar cria .env se ausente. O comando dados cria uma conta de demonstração com senha fictícia digitada localmente e e-mail exibido no terminal. Entre na aplicação e verifique três transações, saldo de R$ 3.670,00, uma meta e um evento. Para demonstrar a criação manual desde o início, pule dados e siga APRESENTACAO.md. Não misture os cenários.

Por padrão, abra http://127.0.0.1:8080/ e http://127.0.0.1:8080/docs. Confira GET /api/v1/health/ready e GET /api/v1/transactions sem autorização, com resultados esperados 200 e 401. Se a porta mudar, use os endereços exibidos por saude. Não exiba senha ou token. Parar conserva os dados da aplicação.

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

## Publicação sugerida, somente sob autorização

Na cópia de trabalho original, revise o ramo e a lista de arquivos. Não publique .env, bancos, logs, caches ou a pasta entrega. Confira o conteúdo de cada adição antes do commit.

```powershell
git status --short
git branch --show-current
git diff --check
git add -- .gitignore README.md fintrack.cmd scripts/apresentacao.py ENTREGA_FINAL.md CHECKLIST_FINAL.md docs/projeto-final/PLANEJAMENTO.md docs/projeto-final/CHECKLIST_ENTREGA.md
git diff --cached --stat
git diff --cached --check
git commit -m "Prepara FinTrack para demonstracao e entrega academica"
git push -u origin HEAD
```

O push publica o ramo atual e pode iniciar o workflow. Confirme o destino e a autorização antes de executá-lo. Após a publicação, registre o novo SHA e confira a versão com acesso equivalente ao do professor.
