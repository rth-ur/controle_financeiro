"""Export contracts from the application without connecting to a database."""

import json
from pathlib import Path

from fastapi.testclient import TestClient
from sqlalchemy.dialects import postgresql

from backend.app.config import Settings
from backend.app.infrastructure.models import Base
from backend.app.main import create_app

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs/projeto-final"
DIAGRAMS = DOCS / "diagramas"
DIAGRAMS.mkdir(exist_ok=True)
app = create_app(
    Settings(database_url="sqlite://", jwt_secret="documentation-only-synthetic-key-123456789", _env_file=None)
)
with TestClient(app) as client:
    spec = client.get("/openapi.json").json()
    assert client.get("/docs").status_code == 200
    assert client.get("/docs-assets/swagger-ui-bundle.js").status_code == 200
assert len(spec["paths"]) == 14
assert sum(len(methods) for methods in spec["paths"].values()) == 23
(DOCS / "openapi.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf8")


def label(schema):
    if "$ref" in schema:
        return schema["$ref"].split("/")[-1]
    if "anyOf" in schema:
        return " ou ".join(label(item) for item in schema["anyOf"])
    return schema.get("type", "objeto") + (" (" + schema["format"] + ")" if "format" in schema else "")


lines = [
    "# Documentação da API FinTrack",
    "",
    "Contrato exportado diretamente da fábrica FastAPI. São 23 operações em 14 caminhos. O gerador consulta OpenAPI e Swagger pelo TestClient sem conexão ao banco.",
    "",
    "## Endpoints",
    "",
    "| Método | Rota | Finalidade | Bearer | Entrada | Sucesso | Erros declarados |",
    "|---|---|---|---|---|---|---|",
]
for path, methods in spec["paths"].items():
    for method, operation in methods.items():
        assert operation.get("summary")
        inputs = [p["name"] + " (" + p["in"] + ")" for p in operation.get("parameters", [])]
        body = operation.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema")
        if body:
            inputs.append("JSON " + label(body))
        success = []
        for status, response in operation["responses"].items():
            if status.startswith("2"):
                schema = response.get("content", {}).get("application/json", {}).get("schema", {})
                success.append(status + " " + (label(schema) if schema else "sem corpo"))
        errors = ", ".join(k for k in operation["responses"] if not k.startswith("2"))
        lines.append(
            f"| {method.upper()} | `{path}` | {operation['summary']} | {'Sim' if operation.get('security') else 'Não'} | {'; '.join(inputs) or '—'} | {', '.join(success)} | {errors} |"
        )
lines += [
    "",
    "Os handlers globais declaram o mesmo conjunto de erros para todas as rotas. Isso não significa que cada rota produza todos esses códigos em operação normal. 401 indica autenticação inválida, 404 recurso ausente ou de terceiro, 409 conflito, 422 entrada inválida, 429 limite de login, 500 falha inesperada e 503 persistência/schema indisponível. Métodos não implementados recebem 405. Erros possuem `error.code`, `message`, `details` e `request_id`.",
    "",
    "## Schemas de entrada e saída",
    "",
    "Os nomes abaixo correspondem aos componentes do [OpenAPI JSON](openapi.json). Campos obrigatórios aparecem marcados. Restrições adicionais e propriedades calculadas são descritas no contrato e na seção seguinte.",
]
for name, schema in spec["components"]["schemas"].items():
    lines += ["", "### " + name, "", "| Campo | Tipo | Obrigatório | Restrições declaradas |", "|---|---|---|---|"]
    for field, value in schema.get("properties", {}).items():
        constraints = {
            k: v
            for k, v in value.items()
            if k in ["minLength", "maxLength", "minimum", "maximum", "exclusiveMinimum", "enum", "default"]
        }
        lines.append(
            f"| {field} | {label(value)} | {'Sim' if field in schema.get('required', []) else 'Não'} | `{json.dumps(constraints, ensure_ascii=False)}` |"
        )
lines += [
    "",
    "## Contratos complementares",
    "",
    'Dinheiro de entrada exige string decimal sem sinal ou expoente, por exemplo `"125.50"`. O validador personalizado rejeita números JSON mesmo quando a representação Decimal automática do OpenAPI os inclui. Esse é um limite conhecido do schema gerado. Frações de centavo são rejeitadas, zeros excedentes são normalizados e o máximo por registro é 999999999999.99. Datas civis exigem YYYY-MM-DD. Campos desconhecidos são proibidos.',
    "",
    "PATCH deve conter ao menos um campo. null só é aceito em emoji, notes e value de evento. IDs, proprietário e timestamps não podem ser enviados. Categorias e métodos são obtidos por GET /api/v1/catalogs, sem operações de alteração. O perfil permite consulta, sem atualização de conta.",
    "",
    "Listagem usa limit padrão 20, máximo 100, offset mínimo zero. Ordenação por data decrescente e ID ascendente, ou criação para metas. Transações aceitam type, method e datas inclusivas. Eventos recusam method. Metas recusam filtros de tipo, método e data, embora os parâmetros sejam exibidos pela fábrica compartilhada no Swagger.",
    "",
    "Resumo mensal usa YYYY-MM, ano mínimo 0002, padrão America/Sao_Paulo. Agregados não dependem da paginação. Categorias somam despesas e métodos somam receitas e despesas. Ausência de base percentual resulta em null.",
    "",
    "## Uso pelo Swagger",
    "",
    "Abra /docs, cadastre usuário sintético e execute POST /api/v1/auth/login. Copie apenas access_token em Authorize. Execute um POST de transação usando o exemplo do schema e consulte GET /api/v1/transactions. DELETE exige o UUID retornado. Logout revoga todos os tokens anteriores do usuário. A documentação usa assets locais.",
    "",
    "## Reprodução e limites",
    "",
    "Execute `python -m scripts.export_documentation` na raiz com as dependências de desenvolvimento instaladas. A exportação valida /openapi.json, /docs e o bundle local. Não substitui os testes de endpoints com banco. Resultados funcionais e pendências PostgreSQL estão em [RELATORIO_TESTES.md](RELATORIO_TESTES.md).",
]
(DOCS / "DOCUMENTACAO_API.md").write_text("\n".join(lines) + "\n", encoding="utf8")
er = ["erDiagram"]
dictionary = [
    "# Dicionário físico do banco",
    "",
    "Gerado da metadata SQLAlchemy com tipos PostgreSQL. A tabela alembic_version é administrada pelo Alembic e aparece separadamente no DER.",
    "",
]
for table in Base.metadata.sorted_tables:
    er.append("    " + table.name + " {")
    dictionary += ["## " + table.name, "", "| Coluna | Tipo PostgreSQL | Nulo | Chave |", "|---|---|---|---|"]
    for column in table.columns:
        typ = str(column.type.compile(dialect=postgresql.dialect()))
        key = "PK" if column.primary_key else "FK" if column.foreign_keys else "UK" if column.unique else ""
        simple = typ.replace(" ", "_").replace(",", "_")
        er.append(f'        {simple} {column.name} {key} "' + ("opcional" if column.nullable else "obrigatorio") + '"')
        dictionary.append(f"| {column.name} | {typ} | {column.nullable} | {key or '—'} |")
    er.append("    }")
    for fk in table.foreign_keys:
        er.append(f"    {fk.column.table.name} ||--o{{ {table.name} : possui")
    dictionary += [
        "",
        "Índices adicionais "
        + ", ".join(
            i.name + " (" + ", ".join(c.name for c in i.columns) + ")" + (" UNIQUE" if i.unique else "")
            for i in table.indexes
        ),
        "",
    ]
er += ["    alembic_version {", '        VARCHAR_32 version_num PK "revisao aplicada"', "    }"]
(DIAGRAMS / "03-entidade-relacionamento.mmd").write_text("\n".join(er) + "\n", encoding="utf8")
(DOCS / "DICIONARIO_DADOS.md").write_text("\n".join(dictionary), encoding="utf8")
print("Exported 23 operations, 14 paths, ORM dictionary and ER diagram; Swagger assets available.")
