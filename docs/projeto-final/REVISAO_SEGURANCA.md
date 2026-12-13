# Revisão de segurança

Referência de 13/12/2026. Versão e hashes em [manifesto](evidencias/manifest.json). Revisão de código e testes locais, sem pentest de produção.

| Área | Resultado e limite |
|---|---|
| Senhas | Argon2id com salt, 64 MiB, três iterações e paralelismo 1. Teste verifica hashes diferentes para mesma senha e validação do hash. Respostas omitem hash |
| JWT | HS256 fixo, emissor, público, expiração, sujeito e versão obrigatórios. Testes rejeitam alterações e usuário inativo. Logout revoga versões anteriores |
| Autorização | Repositórios filtram proprietário em leituras e escritas. Agregados filtram usuário. Acesso cruzado retorna 404. DTOs rejeitam owner enviado pelo cliente |
| SQL | ORM usa parâmetros. Payload SQL persistido como texto literal em teste. SQL manual de teste usa apenas UUID gerado internamente para nome de schema |
| Erros e logs | Validação omite entrada e contexto sensível. Exceções inesperadas são capturadas antes do log de traceback ASGI. Testes verificam respostas/log sem SQL e segredo sintético |
| CORS | Fechado por padrão, origens explícitas. Preflight autorizado e origem rejeitada testados |
| Entradas | Schemas restringem campos, tamanhos, datas, catálogos e valores decimais. Constraints e FKs reforçam integridade |
| Sessão frontend | Token em memória, mensagens de expiração, dados privados limpos ao sair. localStorage apenas para aparência. XSS em descrição testado no browser |
| Configuração | Secrets externos, validação de JWT_SECRET, .env ignorado. Papel DML separado de migração. API sem porta pública no Compose |
| Dependências | pip-audit 2.10.1 consultou dependências de execução fixadas e retornou zero vulnerabilidades conhecidas. [Resultado](evidencias/dependencies.json) |
| Segredos | Busca por padrões de chave privada, token GitHub/AWS e JWT literal não encontrou correspondências nem .env rastreado. [Resultado e escopo](evidencias/repository-review.json) |

Comando de auditoria executado com sucesso, código 0, em 13/12/2026, usando `.venv/Scripts/python.exe -m pip_audit -r backend/requirements.txt --no-deps --disable-pip --format json --output docs/projeto-final/evidencias/dependencies.json`. Saída informou `No known vulnerabilities found`, com avisos sobre recomendação de hashes. O arquivo de requirements inclui dependências transitivas fixadas. Não houve varredura CVE dos assets JavaScript, imagens Docker, SO ou histórico Git. Ausência de correspondência em padrões conhecidos não certifica ausência de segredos.

## Riscos remanescentes

- Publicação externa exige HTTPS e configuração operacional. A configuração atual expõe apenas loopback.
- Uvicorn confia em proxies de sua rede. O Nginx sobrescreve X-Forwarded-For. Expor diretamente a API quebraria essa premissa e permitiria manipulação do IP utilizado no rate limit.
- Frontend legado conserva handlers inline, sem CSP estrita. Os testes de XSS não cobrem todos os campos/contextos.
- Rate limit persistido exige teste de concorrência PostgreSQL. Não há limpeza automática de buckets antigos nem limite específico de cadastro, relevante para disponibilidade sob abuso.
- Não há recuperação de senha ou refresh token no escopo. O logout sem conexão encerra sessão local e informa revogação remota não confirmada.
- Fixtures locais usam SQLite, sem provar locks, privilégios ou precisão de agregação PostgreSQL.

Não foi identificada nova falha explorável nos cenários executados que exigisse alterar regras de autenticação. Foram ampliadas provas de CORS, redaction de configuração, SQL literal e liberação do rate limit após janela. Isso não representa certificação de segurança.
