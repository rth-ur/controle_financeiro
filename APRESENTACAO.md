# FinTrack • Apresentação no Windows

Abra o Docker Desktop com containers Linux. Na raiz de uma cópia limpa, use PowerShell e Python 3.12 ou 3.13 instalado; fintrack.cmd procura o executável válido ou usa FINTRACK_PYTHON. A primeira montagem precisa de internet. Use a mesma janela para manter as variáveis.

```powershell
$env:COMPOSE_PROJECT_NAME = "fintrackaula"
$env:FINTRACK_PORT = "8080"
.\fintrack.cmd diagnostico
.\fintrack.cmd iniciar
.\fintrack.cmd saude
.\fintrack.cmd app
.\fintrack.cmd swagger
```

Se necessário, escolha uma porta livre antes de iniciar. Use um nome de projeto exclusivo para cada cópia e preserve o nome, o volume e o .env ao retomar. O gerador cria .env somente se estiver ausente. Os atalhos mostram a porta publicada pelo Docker. A aplicação fica em http://127.0.0.1:8080/ e o Swagger em http://127.0.0.1:8080/docs na configuração padrão.

## Duas formas de demonstrar

1. Para uma conta preenchida, rode `.\fintrack.cmd dados` sem compartilhar o terminal de entrada. Escolha uma senha fictícia exclusiva de 15 a 128 caracteres e use o endereço @example.com exibido. Cada execução cria outra conta sem apagar registros. O script confere três movimentações, uma meta e um vencimento no mês atual. Se uma requisição falhar, a conta pode ficar parcialmente preenchida.
2. Para o roteiro 07, cadastre uma conta fictícia vazia, saia e entre novamente. Lance Serviços de design 4200, Mercado 385, Transporte 120 e Temporário 35 no mesmo mês. Edite Mercado para 410 e exclua somente Temporário. Não replique os lançamentos na conta preenchida. Nos dois cenários o saldo esperado é R$ 3.670,00.

No Swagger, execute GET /api/v1/health/ready (200) e GET /api/v1/transactions sem autorização (401). Não projete credenciais. O JWT dura 15 minutos por padrão. Recarregar a aplicação pede novo login.

## Testes e encerramento

```powershell
.\fintrack.cmd testes
.\fintrack.cmd parar
```

O comando testes usa o banco temporário db-test e inclui as suítes legadas. O atalho apresentar-docker.cmd faz o mesmo. Para ensaiar sem novo build após preparar as imagens, use `docker compose run --rm backend-tests` e `docker compose run --rm tests`. O arquivo apresentar-testes.cmd executa apenas testes legados locais com Node e .venv já preparados. O comando parar interrompe os serviços do projeto selecionado e preserva o volume da aplicação.

Se o Docker ou navegador falhar, use os PDFs 05 e 06, identificando os resultados como anteriores. A consulta de câmbio depende da rede. O script evidencias/seed.py é da coleta original e sobrescreve imagens. Use apenas o comando dados para a apresentação.

## Conferência da cópia limpa

O diagnóstico não cria arquivos. Sem Docker disponível, não prossiga como se a stack tivesse sido validada. Consulte [VALIDACAO_ENTREGA.md](docs/projeto-final/VALIDACAO_ENTREGA.md) para separar testes locais e CI. FINTRACK_PYTHON pode apontar para o caminho absoluto de um Python 3.12/3.13 já instalado. O comando parar executa somente Compose stop; não apaga containers, volumes ou registros. Os testes usam db-test separado. Antes da aula, registre equipamento, data, divisão das falas e resultado do ensaio em CHECKLIST_FINAL.md.
