# FinTrack • Entrega do projeto de Backend

CEUB • Engenharia de Software • Professor Daniel Lim-Apo
Grupo informado • Wendel, Arthur e Wadson

**Versão candidata local de 13/12/2026** com base em 00dab67301115d0e332da331f1e6502fe902c6d1 e revisões posteriores ainda sem commit. O SHA identifica a base. O arquivo SHA256SUMS.txt da entrega identifica os artefatos distribuídos.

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

No repositório, os originais da série 01–07 ficam em docs/projeto-final/. No pacote, são distribuídos fora do ZIP de código. Os recursos de interface e Swagger em src/vendor/ e backend/app/static/ são necessários para a execução local.

## Execução no Windows

Extraia o ZIP em uma pasta nova. Instale Python 3.12 ou 3.13 e Docker Desktop com containers Linux. Abra PowerShell na pasta FinTrack que contém compose.yaml. Escolha um nome de projeto exclusivo e uma porta livre. Execute uma linha por vez e preserve as variáveis ao trocar de terminal.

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

## Pendências antes da entrega definitiva

- O grupo não possui registros confirmados de distribuição individual de tarefas ou datas por integrante. Os ciclos relativos e o Git não suprem essa exigência.
- A confirmação da versão final acessível ao professor no GitHub e a apresentação em sala continuam pendentes.
- O workflow remoto 49029069195 falhou no navegador. A reprodução local não corrige a CI. A análise da causa e os ensaios de restauração, desempenho e acessibilidade continuam abertos.
- A auditoria registra aderência parcial à arquitetura limpa e ao Clean Code. Consulte CHECKLIST_FINAL.md.

## Publicação sugerida, somente sob autorização

Na cópia de trabalho original, revise o ramo e a lista de arquivos. Não publique .env, bancos, logs, caches ou a pasta entrega. Confira o conteúdo de cada adição antes do commit.

```powershell
git status --short
git branch --show-current
git diff --check
git add -- .gitattributes .gitignore .dockerignore .env.example compose.yaml README.md APRESENTACAO.md COMANDOS_APRESENTACAO.txt apresentar-docker.cmd fintrack.cmd scripts/apresentacao.py ENTREGA_FINAL.md CHECKLIST_FINAL.md
git add -- backend/app/api/routes.py backend/tests/test_api.py src/index.html src/script.js docs/projeto-final
git diff --cached --stat
git diff --cached --check
git commit -m "Prepara FinTrack para demonstracao e entrega academica"
git push -u origin HEAD
```

O push publica o ramo atual e pode iniciar o workflow. Confirme o destino e a autorização antes de executá-lo. Após a publicação, registre o novo SHA e confira a versão com acesso equivalente ao do professor.
