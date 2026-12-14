from pathlib import Path
p=Path("README.md")
s=p.read_text(encoding="utf8")
s=s.replace("## Executar com Docker Compose", """## Início rápido no Windows

Use Python 3.12 ou 3.13 e Docker Desktop com containers Linux. Abra o PowerShell na pasta que contém compose.yaml. Para uma cópia nova, escolha nome de projeto exclusivo e porta livre. Mantenha as variáveis na mesma janela. Repita as duas primeiras linhas ao retomar em outro terminal.

```powershell
$env:COMPOSE_PROJECT_NAME = "fintrackaula"
$env:FINTRACK_PORT = "8080"
.\\fintrack.cmd iniciar
.\\fintrack.cmd saude
.\\fintrack.cmd dados
.\\fintrack.cmd app
.\\fintrack.cmd swagger
.\\fintrack.cmd testes
.\\fintrack.cmd parar
```

Execute uma linha por vez. O comando iniciar gera .env se necessário e aguarda os serviços. Em dados, escolha uma senha fictícia de 15 a 128 caracteres para uma nova conta. Anote o e-mail exibido. Cada chamada cria outro cenário com saldo de R$ 3.670,00. Pule dados para começar com cadastro vazio. Testes usa banco separado. Parar preserva o volume. Veja [apresentação](APRESENTACAO.md) e [entrega](ENTREGA_FINAL.md).

## Alternativa com Docker Compose""")
s=s.replace("Python 3 para gerar","Python 3.12 ou 3.13 para gerar").replace("python scripts/configure_env.py","if (-not (Test-Path .env)) { python scripts/configure_env.py }").replace("http://localhost:8080","http://127.0.0.1:8080").replace("em `127.0.0.1:8080`","por padrão em `127.0.0.1:8080`").replace("Documentos antigos de apresentação representam versões anteriores.","Os PDFs e editáveis da série 01–07 ficam na entrega acadêmica.")
p.write_text(s,encoding="utf8")
