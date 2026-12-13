# Revisão de qualidade

Em 13/12/2026 foram revisados backend, adaptadores frontend, testes e configuração. Versão em [manifesto](evidencias/manifest.json), resultados em [relatório de testes](RELATORIO_TESTES.md).

| Aspecto | Avaliação |
|---|---|
| Responsabilidades | Domínio independente de HTTP/ORM, serviços coordenam transações, repositórios aplicam ownership e API valida DTOs |
| Nomenclatura e duplicação | Nomes explícitos no backend. Fábrica comum de CRUD reduz repetição. Frontend mantém nomes abreviados e estado global legado |
| Acoplamento | Importador de aplicação usa DTOs do módulo api. Refatoração possível para schemas compartilhados, sem necessidade de mudar comportamento nesta etapa |
| Validação e exceções | Pydantic, Decimal, CHECK/FK, rollback e handlers centrais testados. Helpers de consultas possuem tipagem parcial, com modelos e DTOs tipados |
| Dependências | Execução e desenvolvimento fixados. Adicionado requirements-quality.in/txt separado para pytest-cov e pip-audit, sem levar ferramentas de auditoria para runtime |
| Lint e formato | Ruff check e format --check passaram, sem suprimir regras para obter aprovação |
| Configuração e documentação | README e especificações registram limites. Documentos anteriores com resultados SQLite não são prova PostgreSQL |

## Melhorias realizadas

Adicionados cinco testes com objetivos distintos, coleta reproduzível de evidências, JUnit, cobertura XML/JSON, manifesto de hashes e revisão estrutural com achados de segredos redigidos. Git ignore ampliado para arquivos locais de cobertura. As suítes anteriores permanecem intactas.

GitHub Actions mantém jobs legados e acrescenta cobertura, verificação de formatação e pip-audit ao job backend existente. Artefatos de reports são preservados em caso de falha. PostgreSQL, browser e Compose continuam previstos no pipeline. Não há evidência de execução remota nesta etapa. Pages permanece opt-in e incapaz de hospedar o backend.

## Pendências de qualidade

Persistem depreciação do transporte httpx no TestClient, tipagem incompleta dos serviços/helpers, estado global/handlers inline no frontend e importador acoplado aos DTOs da API. Essas limitações foram registradas sem reescrita extensa do projeto. A suíte não mede desempenho, acessibilidade integral ou cobertura JavaScript. Não foi adicionado limiar de cobertura arbitrário.
