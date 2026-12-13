# Diagramas da implementação

Referência de 13/12/2026. O conjunto descreve o código atual, incluindo infraestrutura configurada cuja execução Docker ainda não foi homologada. Os desenhos preliminares da auditoria são históricos. Fontes Mermaid são editáveis e exportações usam fundo branco, tema neutral, viewport de 1800 pixels e escala 2 para PNG. Prefira SVG para impressão com ampliação.

| Diagrama | Fonte | SVG | PNG |
|---|---|---|---|
| Casos de uso | [Mermaid](01-casos-de-uso.mmd) | [SVG](01-casos-de-uso.svg) | [PNG](01-casos-de-uso.png) |
| Classes | [Mermaid](02-classes.mmd) | [SVG](02-classes.svg) | [PNG](02-classes.png) |
| Entidade-relacionamento | [Mermaid](03-entidade-relacionamento.mmd) | [SVG](03-entidade-relacionamento.svg) | [PNG](03-entidade-relacionamento.png) |
| Login | [Mermaid](04-sequencia-login.mmd) | [SVG](04-sequencia-login.svg) | [PNG](04-sequencia-login.png) |
| Criação de transação | [Mermaid](05-sequencia-transacao.mmd) | [SVG](05-sequencia-transacao.svg) | [PNG](05-sequencia-transacao.png) |
| Arquitetura | [Mermaid](06-arquitetura.mmd) | [SVG](06-arquitetura.svg) | [PNG](06-arquitetura.png) |
| Processo financeiro | [Mermaid](07-processo-financeiro.mmd) | [SVG](07-processo-financeiro.svg) | [PNG](07-processo-financeiro.png) |
| Implantação configurada | [Mermaid](08-implantacao.mmd) | [SVG](08-implantacao.svg) | [PNG](08-implantacao.png) |

## Convenções e fidelidade

Casos de uso são representados com atores, elipses e fronteira em flowchart Mermaid. Associações não são sequência temporal. Operador local representa o usuário da CLI, sem papel administrativo implementado na autenticação. Visitante pode cadastrar/entrar. Câmbio é integração externa. Casos financeiros pressupõem autenticação. A associação de classificação ao catálogo não representa alteração de categorias.

Classes representam tipos Python reais, omitindo Base declarativa e DTOs para legibilidade. Identity e Owned são mixins, não tabelas. Métodos pertencem aos serviços/repositório que os implementam. Campo opcional no banco é detalhado no DER e no dicionário. Relação de ImportBatch para User é FK, sem relationship ORM dedicado. Funções summary e import_document são descritas no texto técnico e não foram inventadas como classes.

No DER, PK é chave primária, FK estrangeira e UK única. Cardinalidade um para zero ou muitos indica que cada registro financeiro tem exatamente um usuário. Tipos com underscores representam espaços/vírgulas do tipo SQL, cuja escrita exata está no [dicionário](../DICIONARIO_DADOS.md). A unicidade composta de import_batches está no índice `(user_id, digest)` do dicionário. Alembic administra alembic_version.

Sequências condensam o proxy Nginx para destacar aplicação e persistência. Dependências de autenticação e validação são apresentadas como uma etapa, sem prometer ordem estrita entre todos os mecanismos internos do FastAPI. Rollback não desfaz commit já confirmado. O gráfico de implantação representa serviços do compose.yaml, não prova de containers em execução.

## Reprodução

Na raiz, com dependências de desenvolvimento instaladas e Node disponível

```text
npm install --prefix .cache/diagrams --no-audit --no-fund @mermaid-js/mermaid-cli@11.12.0
python -m scripts.export_documentation
python -m scripts.render_diagrams
```

No Windows, use `.venv/Scripts/python.exe`. No Linux, `.venv/bin/python`. O renderer espera Chromium Playwright em `.cache/browsers`, conforme os comandos do README. O script usa o executável já instalado e não necessita baixar o navegador do Puppeteer. A instalação do Mermaid CLI apresentou aviso de depreciação de Puppeteer 23.11.1, mas as oito exportações SVG e PNG concluíram. A ferramenta é usada somente para documentação.
