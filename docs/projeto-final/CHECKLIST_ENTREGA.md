# Checklist de entrega — FinTrack

> Complemento de 15/12/2026: pacote organizado em Para_o_professor, instalação em cópia limpa e 78 execuções automatizadas aprovadas (66 Python + 12 Node), além do smoke. Veja [VALIDACAO_ENTREGA.md](VALIDACAO_ENTREGA.md) para escopo e evidências. As pendências acadêmicas abaixo continuam abertas; o Docker local não foi validado. O novo atalho aceita FINTRACK_PYTHON/.venv/py/python e inclui diagnostico, dispensando dependência exclusiva do comando global python.

Revisão de 14/12/2026. **Entrega não concluída: 18/23 critérios comprovados.** Consulte [auditoria](AUDITORIA_FINAL.md), [matriz](MATRIZ_REQUISITOS.md) e [pendências](PENDENCIAS_FINAIS.md). Marcação significa prova registrada, não aprovação acadêmica.

## Documentação e equipe

- [x] Ler integralmente os dois enunciados do professor.
- [x] Conferir BRD em PDF, ERS, regras e critérios de sucesso.
- [x] Conferir planejamento com dependências e corrigir soma das estimativas: 94–154 h, reserva 113–185 h.
- [x] Registrar integrantes informados: Arthur Clemente, Wendel Cavalcante e Wadson Venancio.
- [ ] Confirmar atividade e período de cada integrante, com fonte verificável; não inferir pelo autor de commit.
- [ ] Registrar prazo, duração dos ciclos e datas reais disponíveis, distinguindo planejamento de reconstrução histórica.
- [x] Comparar casos de uso, classes, DER e sequências com código e migração.
- [x] Conferir PDF de evidências com imagens, cabeçalho/rodapé e índice; 53 hashes conferem.
- [x] Atualizar auditoria, matriz e pendências; preservar auditoria anterior para referências dos PDFs.
- [x] Conferir arquivos e hashes do pacote de 14/12. Revisão do grupo pendente.

## Aplicação e provas técnicas

- [x] Executar testes locais: 44 backend + 16 pytest legados + 12 Node = 72 aprovações.
- [x] Executar lint/formato Python e sintaxe JavaScript.
- [x] Aplicar migração em SQLite temporário e conferir modelos.
- [x] Executar Uvicorn/Chromium com login, três CRUDs, isolamento, erros e Swagger offline.
- [x] Comparar OpenAPI atual/exportado e corrigir tipo monetário; verificar rotas/métodos exatos.
- [x] Recriar aplicação/engine contra arquivo SQLite e recuperar três recursos idênticos.
- [x] Consultar CI do SHA-base: PostgreSQL, migrações, browser e Compose aprovados em 49200009047.
- [x] Em cópia limpa local, iniciar Docker e executar 44 testes de backend, 16 pytest legados e 12 Node. Repetir na sala se o equipamento mudar.
- [x] Comparar respostas completas de transações, metas, eventos e resumo após parar, iniciar e autenticar novamente no PostgreSQL local.
- [ ] Avaliar e resolver/justificar as limitações obrigatórias de arquitetura limpa e Clean Code com o grupo. Refatoração relevante não realizada nesta rodada.

## Ensaio e entrega

1. Preparar Python 3.12/3.13 funcionando como `python`, Docker Desktop Linux, Compose v2 e porta livre. A reprodução posterior à auditoria usou Python 3.12.10 global e Docker Desktop em cópia limpa.
2. Na raiz, definir `$env:COMPOSE_PROJECT_NAME = "fintrackaula"` e `$env:FINTRACK_PORT = "8080"` na mesma janela. Usar nome exclusivo e manter .env/volume ao retomar.
3. Executar `.\fintrack.cmd iniciar`, `saude`, `app` e `swagger`, um comando por vez. Registrar `docker compose ps -a`: db/api/web saudáveis; migrate com saída zero. Preparar imagens com internet antes da aula.
4. Usar conta sintética vazia para o roteiro manual ou `.\fintrack.cmd dados` para cenário preenchido; não somar os dois cenários. Não projetar senha/token.
5. Demonstrar cadastro/login, receita 4200, Mercado 385→410, Transporte 120 e item temporário 35 removido: saldo final 3670. Demonstrar meta e evento sem alterar saldo; editar e excluir ambos.
6. Entrar com segunda conta e mostrar listas vazias/404 para item alheio. No Swagger mostrar saúde 200, consulta anônima 401 e operação autorizada sem expor token. Reload pede login: comportamento esperado.
7. Executar `.\fintrack.cmd testes`; encerrar com `.\fintrack.cmd parar`, preservando volume. Não usar down -v.
8. Ensaiar os PDFs 06/07 e dividir falas. Câmbio pode ficar indisponível sem impedir o CRUD. Usar PDFs como contingência, identificando-os como evidência anterior.

- [ ] Registrar data, equipamento, responsáveis, duração e resultado do ensaio integral.
- [ ] Realizar a apresentação à turma (ainda não verificada).
- [x] Confirmar código-base e main remoto no SHA 26474603ed5081384693ca01f6251ac4c103c375.
- [ ] Disponibilizar a revisão final ao professor após revisão humana. **Nenhum push ou merge foi executado ou deve ser inferido desta auditoria.**

## Fora dos mínimos textuais do professor

- [ ] Validar restauração de backup, carga/p95 e acessibilidade completa prometidas como metas da ERS; não declarar esses RNFs cumpridos sem prova.
- [ ] Ampliar testes de concorrência, timeout real e filtros; fixar imagens por digest se necessário.
- [ ] Preparar HTTPS e operação somente se houver publicação externa. Pages não hospeda a API.
