# Documentação técnica do FinTrack

> Atualização de 14/12/2026: resultados de execução e pendências mencionados no texto de 13/12 são históricos. PDFs/diagramas finais existem. O SHA-base 2647460 passou em PostgreSQL e Compose na execução 49200009047, consultada nesta auditoria; Docker continua indisponível nesta máquina local. [AUDITORIA_FINAL.md](AUDITORIA_FINAL.md) distingue essas evidências e registra as correções locais posteriores. A descrição da arquitetura abaixo permanece aplicável.

Versão documental de 13/12/2026. Descreve a implementação local na linha de trabalho baseada em `eaba0af8c782a1637353740333967657dc72b80a`, com alterações locais. O estado testado está identificado no [manifesto de evidências](evidencias/manifest.json). Diagramas representam código e configuração existentes. Execução PostgreSQL/Docker continua sem homologação neste ambiente.

## Visão geral e problema resolvido

O FinTrack centraliza movimentações financeiras pessoais, metas e eventos planejados. O usuário registra receitas/despesas, consulta saldo e distribuição mensal, acompanha objetivos e organiza compromissos no calendário. A aplicação reduz a dispersão entre registros e apresenta indicadores derivados das movimentações do próprio usuário.

O frontend existente foi preservado e integrado a uma API REST própria. Dados financeiros usam persistência do backend. Não há fallback financeiro em localStorage ou Supabase. O storage do navegador mantém apenas aparência. Câmbio continua consultando AwesomeAPI, sem alterar os lançamentos financeiros.

## Arquitetura e diretórios

![Arquitetura](diagramas/06-arquitetura.svg)

Monólito modular com composição em `backend/app/main.py`. Rotas e DTOs ficam em `api`, coordenação dos casos de uso em `application`, regras puras em `domain` e persistência/segurança em `infrastructure`. Não há microsserviços, fila ou aplicação frontend em framework adicional.

```text
src/                        SPA e cliente HTTP
backend/app/api/            rotas, schemas, dependências, erros
backend/app/application/    AuthService, FinanceService e importação
backend/app/domain/         dinheiro, catálogos, datas e AppError
backend/app/infrastructure/ ORM, sessões, OwnedRepository, JWT/Argon2id
backend/app/static/         assets locais do Swagger
backend/migrations/        Alembic e revisão 0001
backend/tests/             testes HTTP, integridade e segurança
deploy/                    Nginx e papel PostgreSQL da aplicação
scripts/                   configuração, exportação, testes e evidências
docs/projeto-final/         requisitos, documentação e diagramas
```

O domínio não depende de HTTP nem ORM. Serviços usam sessões SQLAlchemy e repositórios. A API valida DTOs e deriva a identidade das dependências. A fábrica `resource_routes` compartilha a mecânica dos três CRUDs. A função `summary` consulta agregados filtrados por proprietário. Importação é uma função de aplicação acionada por CLI, sem endpoint público.

A separação é proporcional ao projeto. O importador ainda usa schemas do módulo api e alguns helpers possuem tipagem parcial. Essas dependências estão registradas na [revisão de qualidade](REVISAO_QUALIDADE.md).

## Tecnologias e justificativas

| Tecnologia | Uso e justificativa |
|---|---|
| Python 3.13 e FastAPI | API tipada, validação integrada e geração OpenAPI, conforme linguagem livre permitida pelo professor |
| Pydantic | DTOs, configuração e limites de entrada |
| SQLAlchemy 2 | Mapeamento relacional e consultas parametrizadas |
| PostgreSQL 17 | Banco relacional configurado com integridade e volume Docker |
| Alembic | Evolução versionada do schema sem create_all no início da API |
| PyJWT e Argon2id | Sessão curta assinada e hashes de senha com salt |
| HTML/CSS/JavaScript e Chart.js | Preservação do frontend, temas, calendário e gráficos existentes |
| Nginx e Compose | Mesma origem para arquivos estáticos/API e inicialização coordenada |
| Pytest, Playwright, Ruff, pytest-cov | Testes de API, navegador, qualidade e cobertura |

Versões Python resolvidas estão em `backend/requirements*.txt`. Fontes, Chart.js e Swagger são assets locais com licenças. A geração dos diagramas usa Mermaid CLI 11.12.0 em cache de desenvolvimento, fora do runtime da aplicação.

## Modelagem, ORM e migrações

![Modelo de dados](diagramas/03-entidade-relacionamento.svg)

`users` armazena nome, email único normalizado, hash, estado ativo e versão de token. `transactions`, `goals` e `events` possuem proprietário obrigatório. `import_batches` registra origem e digest único por usuário. `login_buckets` armazena identificador HMAC e contadores de janela, sem FK para usuário, permitindo limitar tentativas de emails inexistentes. `alembic_version` é tabela técnica administrada pelo Alembic.

Todos os atributos, tipos e índices constam no [dicionário de dados](DICIONARIO_DADOS.md). UUIDs e timestamps são gerados no ORM. Datas financeiras são DATE. Valores por registro usam NUMERIC(14,2). Índices combinam proprietário, data/criação e ID para listagem estável. FKs de propriedade usam RESTRICT. Excluir movimentação não exclui metas/eventos. Não existe endpoint de exclusão de conta.

Categorias e métodos são strings de catálogo fixo validadas em DTO e CHECK. Não há tabela Category. Meta permite valor atual acima do alvo. Evento pode ter valor nulo. Não existe relacionamento financeiro automático entre meta, evento e transação.

Alembic possui revisão explícita `0001`. O serviço `migrate` executa `alembic -c backend/alembic.ini upgrade head`. A aplicação exige readiness com revisão esperada. Alterar modelos futuros exige nova revisão e teste em banco descartável. Downgrade não é procedimento de backup. O DER representa metadata atual, conferida anteriormente por `alembic check` em SQLite, sem alegar inspeção de um PostgreSQL em execução.

## Fluxo completo de uma requisição

![Criação de transação](diagramas/05-sequencia-transacao.svg)

O formulário valida descrição/tipo/valor e bloqueia o botão durante envio. `FinTrackApi.request` envia JSON e Bearer para `/api/v1/transactions`, com timeout de 15 segundos. No Compose, Nginx encaminha a requisição para Uvicorn/FastAPI. Pydantic valida campos e `current_user` verifica JWT, usuário ativo e versão. O ID do proprietário vem do usuário autenticado.

A rota chama `FinanceService`, que delega a inclusão a `OwnedRepository`. Session prepara INSERT parametrizado. O commit aplica constraints e confirma persistência. Refresh obtém o estado persistido e o DTO de saída serializa dinheiro como string. A API retorna 201. O frontend recarrega listas e resumo para atualizar a interface.

Se a persistência falha, a dependência de sessão faz rollback e handlers retornam erro redigido. Se o commit já confirmou e somente a leitura posterior falha, o frontend encerra a sessão local e orienta nova entrada, sem repetir POST automaticamente. Timeout também não implica certeza de que a gravação não ocorreu.

Trecho real de `backend/app/application/finance.py` que delimita a gravação

```python
def create(self, values):
    item = self.repository.add(values)
    self.session.commit()
    self.session.refresh(item)
    return item
```

Trecho real de `backend/app/infrastructure/repositories.py` que restringe consultas

```python
def query(self):
    return select(self.model).where(self.model.user_id == self.user_id)
```

## Autenticação, autorização e segurança

![Login](diagramas/04-sequencia-login.svg)

Cadastro exige senha de 15 a 128 caracteres. Login responde genericamente a senha incorreta, email inexistente e conta inativa. Argon2id usa 64 MiB, três iterações e paralelismo 1. JWT HS256 valida algoritmo, assinatura, emissor, público, sujeito, expiração e versão. Duração padrão de 15 minutos, configurável de 1 a 60. Não há refresh token.

O token fica na memória do navegador. Recarga pede login. Logout incrementa a versão e invalida todos os tokens anteriores do usuário. Sem conexão, a sessão local é limpa e a UI informa revogação remota não confirmada. A UI privada só é exibida após carregar os dados.

Limites persistentes de login consideram cinco falhas por par IP/email e cinquenta tentativas por IP em quinze minutos. Contadores usam HMAC e locks no caminho PostgreSQL. Concorrência nesse banco ainda não foi testada. CORS é fechado por padrão. Segredos são externos ao Git. Hashes não aparecem nos DTOs de saída. Propriedade é aplicada também em agregados e importação, sem confiar em owner recebido do frontend.

A revisão local verificou erros, hashes, tokens, CORS e acesso cruzado. Não equivale a pentest completo. Publicação externa exige HTTPS e proxy confiável. [Revisão de segurança](REVISAO_SEGURANCA.md) detalha as limitações e o alcance do scanner de dependências.

## Regras financeiras

Valores de entrada são strings decimais sem expoente/sinal, com máximo por registro de 999999999999.99. Frações de centavo são recusadas. Receita e despesa usam valor positivo, e saldo resulta de receitas menos despesas. Cálculos backend usam Decimal. A apresentação no frontend utiliza Number para formatação.

Resumo usa mês selecionado e seis meses reais, com padrão no fuso America/Sao_Paulo. Percentuais sem denominador retornam null. Distribuição por categoria considera despesas, enquanto por método considera movimentações de ambos os tipos. Metas e eventos são planejamento e não alteram saldo. Não há lançamento recorrente automático.

## API e exceções

São 23 operações sob `/api/v1`, com paginação, DTOs e autenticação documentados em [DOCUMENTACAO_API.md](DOCUMENTACAO_API.md). Swagger está em `/docs` e o contrato em `/openapi.json`. [Exportação versionada](openapi.json) permite inclusão em ferramentas externas.

Respostas de erro usam envelope `error` com código, mensagem, detalhes de campos e request_id. Validação 422 não devolve valores sensíveis. Recursos de terceiros recebem 404. Conflitos retornam 409, bloqueio de login 429, indisponibilidade 503 e falhas inesperadas 500. SQL e stack trace não são devolvidos. Logging central inclui classificação e correlação, sem representação bruta da exceção.

## Docker e implantação

![Implantação configurada](diagramas/08-implantacao.svg)

Compose define web, api, db e migrate, além de tests, backend-tests e db-test em perfis. Banco possui volume persistente. Init cria papel DML separado do papel administrativo usado por migrações. Somente web publica porta em loopback 8080. API e web rodam sem root, com filesystem somente leitura e tmpfs. Healthchecks e depends_on coordenam a inicialização.

Docker não estava disponível nas verificações registradas. Build, privilégios reais, comunicação entre containers e reinício de volume ainda precisam ser homologados. Não há diagrama de uma infraestrutura remota inexistente. Operação, backup e restauração estão descritos no README.

## Testes e CI/CD

O [relatório de testes](RELATORIO_TESTES.md) registra 40 testes backend, 16 pytest legados, 12 Node e um roteiro Chromium aprovados. Cobertura medida de 97,40% das instruções e 80,68% das ramificações de backend/app. Dados são sintéticos e isolados. Testes SQLite não substituem os específicos de PostgreSQL.

GitHub Actions mantém jobs de testes legados, backend com serviço PostgreSQL, browser e Compose. Cobertura e auditoria foram acrescentadas ao backend. Deploy Pages é opt-in e só publica frontend estático. Nenhuma execução remota é declarada aprovada nesta documentação.

## Limitações e evolução

Perfil ampliado, foto, troca/recuperação de senha, notificações, 2FA, planos e recorrência permanecem demonstrativos ou ausentes. Categorias personalizadas exigem nova modelagem. CLI de importação usa JSON preparado explicitamente e não extrai Supabase/storage automaticamente. Documentos acadêmicos finais em PDF/DOCX, apresentação, responsáveis e cronograma confirmado continuam pendentes.

Evoluções possíveis incluem acessibilidade completa, tipagem dos helpers, desacoplamento de DTOs compartilhados, CSP estrita com remoção de handlers inline, testes de concorrência e recuperação PostgreSQL, medições de desempenho e operação HTTPS. Essas propostas não são funcionalidades entregues.

## Diagramas e fontes

O [índice dos diagramas](diagramas/README.md) reúne oito fontes Mermaid e exportações SVG/PNG. Casos de uso representam ações reais e atores. Classes mostram modelos e serviços principais. O fluxograma cobre registro e consulta de movimentações. Diagramas estão fechados para esta versão de código e devem acompanhar revisões futuras.
