# Checklist de entrega • FinTrack

Atualização de 13/12/2026. Caixas marcadas correspondem às provas da [auditoria](AUDITORIA_FINAL.md). Conferir também [pendências](PENDENCIAS_FINAIS.md).

## Documentos e autoria

- [x] Ler os dois enunciados e confrontar os 23 critérios.
- [x] Conferir ERS, matriz, quatro desenhos técnicos e 44 hashes.
- [ ] Validar datas, tarefas e responsáveis reais com o grupo.
- [ ] Revisar decisões de arquitetura e organização do código.
- [ ] Exportar BRD em PDF. Conferir o fluxo e a paginação.
- [ ] Renderizar os quatro desenhos da auditoria e revisar as legendas.
- [ ] Finalizar o relatório ilustrado com cabeçalho e rodapé.
- [ ] Conferir link GitHub e SHA da versão que o professor poderá consultar. Excluir .env, dependências, volumes e dados privados de qualquer arquivo de entrega.

## Ensaio técnico

- [x] Verificar migração 0001 e saúde de banco, API e web.
- [x] Cadastrar, entrar, recriar containers conservando o volume e recuperar a meta.
- [x] Confirmar três CRUDs e isolamento por HTTP nos testes PostgreSQL.
- [x] Abrir Swagger no navegador e conferir 23 operações.
- [x] Executar suítes, lint e sintaxe.
- [ ] Repetir na máquina da apresentação em uma cópia exclusiva para demonstração. Preparar imagens com internet. Abrir Docker Desktop antes dos comandos.

Na raiz dessa cópia, em PowerShell, use um projeto novo e mantenha o mesmo nome e arquivo de ambiente nos reinícios. Se .env já existir, confirme que pertence à demonstração. Não reutilize dados pessoais.

```powershell
$env:COMPOSE_PROJECT_NAME = "fintrackensaio"
if (-not (Test-Path .env)) { python scripts/configure_env.py }
docker compose config --quiet
docker compose up -d --build --wait web
docker compose ps -a
Invoke-RestMethod http://127.0.0.1:8080/api/v1/health/ready
docker compose run --build --rm backend-tests
docker compose run --build --rm tests
```

Se 8080 estiver ocupada, altere apenas o mapeamento web na cópia de ensaio para `127.0.0.1:18139:8080` após verificar que 18139 está livre. Repita os comandos usando 18139 nas URLs. Não interrompa serviços desconhecidos. O seed de evidências usa 18080 e sobrescreve capturas, portanto reserve-o para uma cópia separada.

## Roteiro em sala

- [ ] Abrir a raiz da aplicação pelo Nginx. Criar conta fictícia e mostrar login. Evitar projetar a senha. O token padrão dura 15 minutos e recarregar pede novo login.
- [ ] Cadastrar receita de R$ 4.200 e despesas de R$ 385 e R$ 120 no mesmo mês. Editar a primeira despesa para R$ 410. Criar e excluir um item temporário. Conferir saldo de R$ 3.670 e distribuição.
- [ ] Criar, editar e excluir uma meta e um evento. Mostrar calendário, validação de valor vazio e persistência após entrar novamente.
- [ ] Abrir /docs, explicar schemas, filtros e respostas. Demonstrar 401 sem autorização. Usar E01–03 para mostrar o resultado autorizado sem projetar tokens.
- [ ] Mostrar os testes, distinguir banco de teste do persistente e explicar as limitações do CI. Se o câmbio estiver indisponível, seguir com as funções locais.
- [ ] Realizar a apresentação e registrar somente o que ocorreu. Ao terminar, usar `docker compose --profile backend-tests stop` no projeto de ensaio para preservar o volume.
