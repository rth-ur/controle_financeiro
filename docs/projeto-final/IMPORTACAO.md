# Importação local controlada

Ferramenta implementada em `backend/import_data.py`. Nenhuma exportação ou importação de dados reais foi feita nesta sessão. Antes de usar dados pessoais, confirmar autorização, origem e proprietário, guardar cópia local e reconciliar contagens/somas.

Formato de entrada (exemplo inteiramente sintético):

```json
{
  "version": 1,
  "source": "exemplo-sintetico",
  "transactions": [
    {"legacy_id": "42", "data": {"description": "Exemplo", "value": "10.00", "type": "receita", "method": "pix", "category": "geral", "date": "2026-12-12"}}
  ],
  "goals": [],
  "events": []
}
```

Mapeamento legado: transação `desc/val/tipo/met/cat/data` → `description/value/type/method/category/date`; meta `nome/alvo/atual/emoji` → `name/target/current/emoji`; evento `titulo/tipo/data/val/obs` → `title/type/date/value/notes`. Converter valores a strings decimais sem arredondar dados inválidos silenciosamente. Categoria fora do catálogo exige decisão explícita. A ferramenta não conecta no Supabase nem lê o storage do navegador.

Com DATABASE_URL local e JWT_SECRET configurados, execute na raiz:

```text
python -m backend.import_data imports/lote.json --user-id UUID_DO_PROPRIETARIO
python -m backend.import_data imports/lote.json --user-id UUID_DO_PROPRIETARIO --apply --confirm-owner UUID_DO_PROPRIETARIO
```

No Compose, monte o diretório explicitamente: `docker compose run --rm -v ./imports:/imports:ro api python -m backend.import_data /imports/lote.json --user-id UUID_DO_PROPRIETARIO`. Adicione `--apply --confirm-owner UUID_DO_PROPRIETARIO` apenas depois de revisar a prévia. O usuário já deve existir.

Dry-run é padrão. Retorna contagens, somas de receitas/despesas e indicação de lote já aplicado. Limite de arquivo 10 MiB; até 10.000 entradas por entidade. Todo o documento é validado antes de escrever. Aplicação usa uma transação; falha desfaz os registros e o marcador. IDs novos são UUIDs; resposta mapeia entidade, índice e ID legado, inclusive IDs legados repetidos.

Digest do documento normalizado e usuário formam chave idempotente. Repetição idêntica não insere; lote alterado/reordenado pode ter digest diferente e não é deduplicado registro a registro. Guardar resultado/mapeamento fora do Git. A origem nunca é apagada. Hosts remotos são recusados pelo CLI; isso não substitui a conferência humana do destino. Testes cobrem prévia, repetição, IDs duplicados, validação e rollback com dados sintéticos. Execução CLI em container ainda depende de Docker.
