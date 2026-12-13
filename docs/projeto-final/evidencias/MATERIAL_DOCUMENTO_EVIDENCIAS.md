# FinTrack | Material para o relatório acadêmico

**Questão de validação** — A aplicação preserva os valores após alterações e restringe a consulta financeira a uma sessão autorizada? A coleta de 13/12/2026 examina a revisão 00dab67301115d0e332da331f1e6502fe902c6d1. Use os identificadores do [índice](INDICE_EVIDENCIAS.md) nas legendas. Para figuras locais, indique como fonte a execução do FinTrack em Chrome e Docker Compose, com a data da coleta. Para extratos, cite também o comando ou serviço de origem.

## 1. Planejamento e limites históricos

O primeiro registro funcional encontrado, b42cfe5 de 12/04/2026, já descreve persistência local. O histórico registra a integração cambial em bf8392e, a persistência via Supabase em 2397918 e configuração Docker em 52bf5d6 (E30–31). Os títulos documentam a intenção registrada no Git. Não permitem atribuir esforço individual.

O [planejamento](../PLANEJAMENTO.md) de 12/12/2026 descreve uma etapa posterior à primeira versão. A auditoria e a especificação precedem a proposta de contratos, modelo e ambiente modular. O intervalo de 104 a 174 horas é estimado. E32 identifica os arquivos em cc71641 e eaba0af. O recorte da revisão (E33–34) registra o avanço de A01 para minuta e a pendência dos diagramas naquela etapa. Compare com o [registro de execução](../REGISTRO_EXECUCAO.md) e a [matriz](../MATRIZ_REQUISITOS.md) antes de declarar aceite.

## 2. Execução e problemas encontrados

O histórico registra correções do carregamento do módulo financeiro no pytest (4f27df9) e dos artefatos de publicação (075c4d6). Na coleta atual, o Docker Desktop foi iniciado e o projeto isolado ftprova1312 recebeu segredos temporários. A porta 8080 ocupada impediu iniciar a web padrão. E16 mostra o estado intermediário. O serviço web avulso do mesmo Compose passou a responder em 127.0.0.1:18080 (E14–15). O primeiro ensaio escolheu Moradia por posição para Transporte. A coleta final usou seleção pelo valor e outra conta sintética (E02, E35).

A estrutura versionada aparece em E04–05. O PostgreSQL 17.12 registra a revisão Alembic 0001. As tabelas transactions, goals, events e import_batches referenciam users por user_id com ON DELETE RESTRICT (E08–10). São evidências do esquema e da revisão aplicada. O serviço migrate terminou com código zero, sem log textual adicional capturado.

## 3. Roteiro de figuras e interpretação

1. Apresente E17–19 e E29 junto a E06. O cadastro retornou 201 e o login válido retornou 200. O envio vazio exibiu validação e a tentativa com conta inexistente retornou 401.
2. Coloque E20–21 lado a lado. A receita de design foi de R$ 4.200 e a despesa inicial de mercado foi de R$ 385. Inclua E22–24 para mostrar a alteração para R$ 410 e a confirmação da exclusão do item de R$ 35. E06 confirma PATCH 200 e DELETE 204. A nova leitura E01–02 contém três itens. Descontando mercado e transporte de R$ 120, o saldo calculado é R$ 3.670.
3. Compare o resumo E27 à distribuição E28. E25 mostra 35% da reserva pretendida. E26 apresenta o calendário após cadastrar Internet por R$ 99. O vencimento e a meta não entram no cálculo das três transações. As categorias são predefinidas. Não se demonstrou cadastro de categorias.
4. Apresente E07 e E03 como documentação e estado de autorização do Swagger. A máscara rosa protege o campo de autorização. As consultas E36–37 e E01–02 foram feitas diretamente no Chrome, separadamente do Swagger. A mesma rota recusou acesso anônimo e retornou dados com autorização. Esse contraste verifica o caso observado e não constitui auditoria completa.

## 4. Validação final e integração contínua

E38–44 registram 35 testes de backend com PostgreSQL, 12 testes Node e 16 testes Python aprovados. Os conjuntos podem exercitar regras comuns. O backend emitiu aviso sobre a depreciação de httpx no TestClient. Ruff aprovou backend e scripts. O relatório Node mede 97,83% das linhas de finance.js e indica a linha 45 sem execução. O agregado inclui testes e não representa cobertura global.

A [execução 49029069195](https://github.com/rth-ur/controle_financeiro/actions/runs/49029069195) do push de 12/12/2026 terminou em falha (E11–13). A validação geral e a etapa PostgreSQL passaram. A integração em navegador falhou e os jobs Compose e deploy foram pulados. A coleta local com Chrome usa outro roteiro. A causa remota continua indeterminada.

## 5. Reprodução

Use uma cópia separada do repositório para preservar os hashes. Com Chrome, Docker Desktop e Python disponíveis, execute na raiz em PowerShell. Escolha um nome de projeto novo a cada execução e deixe a porta 18080 livre. O seed grava novamente as figuras e o tráfego, gera uma conta a cada execução e não guarda a senha. Datas, UUIDs e hashes mudarão.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install playwright pytest ruff
foreach ($key in "JWT_SECRET","APP_DB_PASSWORD","POSTGRES_PASSWORD") {
  Set-Item "env:$key" ([guid]::NewGuid().ToString("N")+[guid]::NewGuid().ToString("N"))
}
$env:COMPOSE_PROJECT_NAME="demo"+[guid]::NewGuid().ToString("N").Substring(0,8)
docker compose up -d --build --wait api
docker compose build web
docker compose run -d --no-deps -p 127.0.0.1:18080:8080 web
docker compose ps -a
Invoke-RestMethod http://127.0.0.1:18080/api/v1/health/ready
.venv\Scripts\python docs/projeto-final/evidencias/seed.py
npm.cmd run check
node --experimental-test-coverage --test tests/*.tests.js
.venv\Scripts\python -m pytest tests -q
.venv\Scripts\python -m ruff check backend scripts
docker compose run --build --rm backend-tests python -m pytest backend/tests -q -p no:cacheprovider
docker compose exec -T db psql -U fintrack_admin -d fintrack -c "select * from alembic_version"
git log --no-merges --format="%h %as %s"
```

## 6. Complementos que exigem outra fonte

- Para documentar a causa da falha, abra a execução vinculada, expanda a etapa de navegador e copie o primeiro erro com a versão do navegador, removendo identificadores pessoais. Para comprovar sucesso, registre outra execução concluída com SHA e resultado de cada job. O deploy depende também das condições do workflow.
- Para cobertura Python, instale pytest-cov em uma imagem de testes separada e execute a suíte com --cov=backend.app --cov-report=html no banco temporário. Registre o resumo e a revisão testada.
- Para um diagrama visual, importe E08 em um banco vazio de demonstração e abra o diagrama do esquema public no DBeaver. Exiba somente tabelas e chaves.
- As imagens auxiliares de comandos são capturas no Chrome dos extratos locais em UTF-8. Para imagens nativas, abra o job no Actions ou filtre os containers por ftprova1312 no Docker Desktop. Oculte avatar, usuário e projetos alheios.
- Não foram comprovados cronograma anterior à primeira versão, atas, quadro Kanban, horas efetivas ou distribuição formal de tarefas. Solicite aos responsáveis exportações originais datadas, se existirem, e retire nomes e contatos antes de anexar.
