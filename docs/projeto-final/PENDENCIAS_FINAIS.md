# Pendências finais — FinTrack

> Atualização de 15/12/2026: ZIP e documentos preparados; instalação e testes de cópia limpa registrados em [VALIDACAO_ENTREGA.md](VALIDACAO_ENTREGA.md). O atalho Windows localiza Python válido e diagnostica Docker ausente. O ensaio completo em Docker na máquina de apresentação e as pendências acadêmicas continuam abertos. A CI atual do commit-base 67d8c6d é 49438487951, aprovada; as referências anteriores abaixo são históricas.

Estado em 14/12/2026: **18/23 critérios comprovados, 4 parciais, 1 não atendido. Projeto ainda não declarado pronto.** [Auditoria](AUDITORIA_FINAL.md) contém evidência e limites por requisito. Nenhum achado crítico confirmado; isso não é certificação de segurança.

## Obrigatórias ou necessárias à entrega

| Gravidade | Pendência | Evidência / ação necessária para fechar |
|---|---|---|
| Alto | Divisão individual de tarefas | Integrantes confirmados: Arthur Clemente, Wendel Cavalcante e Wadson Venancio. Falta associar atividades e períodos a cada um em PLANEJAMENTO.md, com confirmação e registros disponíveis. PDF 04 §5 declara ausência. Não inventar contribuições ou datas. |
| Alto | Cronograma incompleto | Cinco ciclos e esforço existem, mas faltam prazo, duração das janelas e agenda confirmada. Registrar o que for factual; cronologia de commits é reconstrução, não planejamento original. |
| Alto | Preparação e apresentação | Docker não está instalado/localizável nesta máquina e `python` global falha. Preparar o equipamento definitivo, ensaiar login, três CRUDs, isolamento, Swagger, testes e reinício com volume. Registrar ensaio e apresentação real à turma. PDFs/roteiro não comprovam sua realização. |
| Médio | Arquitetura limpa parcial | application depende diretamente de SQLAlchemy/modelos/repositório concreto; importação usa DTOs da API. Apresentar ao grupo a opção de extrair contratos e injetar persistência/transação; aprovar escopo antes de refatoração relevante. Exigência é boa arquitetura, sem imposição de framework ou número de camadas. Nenhuma refatoração desse porte foi feita. |
| Médio | Clean Code parcial | Reduzir responsabilidades e estado global de src/script.js, handlers inline e abreviações; completar tipagem dos serviços onde útil. Fazer mudanças graduais com regressão, sem reescrita às cegas. |
| Médio | Revisão final acessível | Código-base está comprovado no GitHub e CI passou. Alterações desta auditoria permanecem locais por instrução expressa. Grupo deve revisar e disponibilizar o pacote final; não apresentar o SHA-base como contendo estas correções. |
| Médio | Coerência do pacote | PDFs de 13/12 registram contagens antigas (35 backend/63 total), CI falha e matriz anterior. São evidências históricas válidas. Entregar junto o complemento de 14/12 ou publicar nova edição identificada, sem adulterar capturas antigas. Confirmar nomes completos/identificação acadêmica na versão selecionada. |

## Correções concluídas nesta rodada

- Swagger monetário agora declara string conforme o comportamento; OpenAPI/guia regenerados. Quatro casos novos exercitam contrato e rejeição de PATCH numérico sem mutação.
- Teste OpenAPI compara caminhos e métodos exatos, superando a contagem isolada.
- Datas civis rejeitam formato semanal ISO: `2026-W01-1` era interpretado como `2025-12-29`. O contrato YYYY-MM-DD agora é validado explicitamente, com regressão em criação/edição.
- Botões de exclusão de conta/histórico não sugerem mais email inexistente: indisponíveis e desabilitados. Aviso de prévia está visível em todas as abas de configurações.
- Estimativas somadas corretamente: 94–154 horas-pessoa; reserva de 20% aproximadamente 113–185. Isso não representa esforço medido.
- BRD PDF e relatório profissional reconhecidos após inspeção. Os 53 artefatos do índice tiveram hashes conferidos.
- GitHub/CI do SHA-base confirmados; falha antiga não é descrita como estado atual. README e matrizes atualizados.

## Melhorias opcionais e metas próprias não comprovadas

| Gravidade | Item | Limite e próxima ação |
|---|---|---|
| Médio | Backup/restauração | README fornece procedimento, mas não há prova de restauração completa. Meta RNF11/TA22 do projeto; não é mínimo textual independente do professor. Usar banco descartável e comparar contagens/somas. |
| Médio | Carga e acessibilidade integral | RNF08/09 e TA19/24 continuam sem comprovação completa. Smoke mobile/desktop e testes funcionais não medem p95 nem contraste/teclado em todas as larguras. |
| Médio | Concorrência e timeout real | Testar locks/rate limit sob concorrência PostgreSQL, importações simultâneas e disparo efetivo do AbortController. CT08 só simula erro chamado timeout. |
| Médio | Dependências da demonstração | Primeiro build exige rede; AwesomeAPI exige rede em execução. Smoke offline comprovou núcleo local; falta ensaio equivalente na máquina da sala. Preparar imagens/assets antecipadamente. |
| Baixo | Precisão adicional do OpenAPI | Filtros não aplicáveis são exibidos pela fábrica compartilhada e recusados com 422; descrição explica. PATCH mostra null em campos obrigatórios embora o validador recuse. Melhorar schemas sem alterar regras. |
| Baixo | Reprodutibilidade futura | Aviso Starlette/httpx e tags Docker/actions mutáveis. Avaliar versões/digests em rodada separada. CI verde não é mínimo textual nem prova de invulnerabilidade. |
| Baixo | Licença | package.json declara MIT, mas falta LICENSE do projeto. Confirmar com os autores; licenças dos assets estão separadas. |

2FA, recuperação de senha, edição completa de perfil, exportação financeira, assinatura/cobrança, categorias personalizadas e recorrência automática são **fora do escopo atual**, não requisitos faltantes a implementar silenciosamente. HTTPS é condição para eventual publicação externa; a demonstração prevista é local.
