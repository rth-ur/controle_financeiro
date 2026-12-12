# Plano de implementação — FinTrack

Status: proposta; execução depende de autorização do usuário. Nenhum passo de código deste plano foi realizado. Consulte [planejamento](PLANEJAMENTO.md) para esforço/dependências e [matriz](MATRIZ_REQUISITOS.md) para aceites.

## Etapas e critérios de saída

| Etapa | Trabalho | Critério de saída |
|---|---|---|
| 1. Contratos e documentação | BRD, ERS, regras pendentes, quatro diagramas e escopo de configurações | Documentos revisados; BRD exportável em PDF; entidades e comportamento aprovados |
| 2. Ambiente reproduzível | Python/Docker utilizáveis, dependências fixadas, backend modular, configuração, logs e Compose PostgreSQL | Ambiente sobe; healthcheck; suites legadas executadas com resultados registrados |
| 3. Persistência | Modelos SQLAlchemy, Alembic, constraints, índices e banco isolado de testes | Migração do zero e restart sem perda; unidade de trabalho com rollback |
| 4. Segurança | Usuário, hash, login/logout, JWT, isolamento, rate limit, proteção de segredos e renderização segura | Autenticação negativa/positiva e acesso cruzado testados; nada sensível no cliente/logs |
| 5. API financeira | CRUD de transações, metas e eventos; agregados; contrato de erros | Todos os CRUDs e ownership validados em PostgreSQL; OpenAPI completo |
| 6. Integração frontend | Cliente HTTP, login, troca dos adaptadores, estados assíncronos; preservar páginas/modais/tema | Ciclo completo pela UI, reload, sessão expirada e falha de rede funcionando |
| 7. Migração e regressão | Importação explícita, correções conhecidas, offline de assets e câmbio degradável | Sem perda/duplicação; gráficos coerentes; testes legados e novos aprovados |
| 8. CI e entrega | Jobs backend/PostgreSQL, build, logs, README, evidências e ensaio | Reprodução do zero; pacote/link, BRD PDF e evidências revisados |

Cada etapa deve terminar com uma mudança pequena e revisável. Não introduzir deploy público ou operações remotas como consequência automática do plano. Manter alterações futuras em branch local; push/merge dependem de autorização específica.

## Migração dos dados e corte de dependências

1. Inventariar origem, quantidade, campos, duplicações e proprietário dos dados. O código atual não oferece identidade confiável para atribuir transações remotas. Não associar tudo automaticamente ao primeiro usuário cadastrado.
2. Demonstrar inicialmente com dados fictícios locais. Exportação real do Supabase só ocorrerá em etapa explicitamente autorizada e sem mutação remota. Alternativa: arquivo exportado pelo responsável. Não usar chave de serviço no navegador.
3. Exportar metas/eventos na origem onde o localStorage existe, antes de trocar domínio/porta. Preservar arquivo original fora do versionamento público; indicar que conteúdo pode ser pessoal. Não apagar as chaves antigas automaticamente.
4. Criar importador para ambiente local com prévia/dry-run, schema de versão, validação de valores/datas e relatório de rejeições. Importação inválida não causa carga parcial silenciosa. IDs legados não são únicos o suficiente: gerar UUIDs e registrar procedência/mapa por registro.
5. Garantir idempotência por lote e identificador de origem/fingerprint; registros iguais legítimos precisam continuar distintos. Reexecução do mesmo lote deve ser detectada, sem deduplicação heurística destrutiva. Mostrar contagem e somatórios antes/depois por tipo.
6. Associar lote a usuário confirmado pelo operador. Registrar responsável real, data real e resultado quando ocorrer. Transações, metas e eventos permanecem independentes, como hoje.
7. Trocar leitura/escrita para API própria por entidade, evitando dual-write e fallback silencioso para storage. Após falha HTTP, não mostrar sucesso nem limpar formulário. Atualizar estado apenas com resposta confirmada; impedir cliques duplicados durante envio.
8. Validar reload e duas contas distintas; somente então retirar o SDK Supabase do fluxo financeiro. Preferências de tema/sidebar podem continuar locais. Dados originais/exportações são preservados até aceite.

Rollback: retornar o cliente à versão anterior não significa copiar dados novos para o Supabase. Preservar backup do banco local e exportar alterações novas antes de qualquer retorno; preferir restauração de snapshot ou correção progressiva. Nunca executar downgrade destrutivo ou apagar volume sem plano específico. Ensaiar recuperação em banco descartável.

## Compatibilidade e correções deliberadas

Preservar navegação, filtros, modal de confirmação, formatação pt-BR, conversor com swap, tema, sidebar, gráficos e calendário. Não trocar framework. Extrair transporte em `api.js` e adaptar nomes de campos em um único lugar.

Corrigir, com testes explícitos: persistência de metas/eventos, colisão de IDs, injeção HTML, sinal do saldo, ordem de recentes, período/histórico fictício, datas de células adjacentes e validação de valores. Esses são defeitos existentes, não comportamentos a congelar. A alteração do teste de `R(-25)` precisa ser justificada como mudança de contrato; não simplesmente removê-lo.

Configurações demonstrativas devem ser inventariadas na ERS: tornar login/logout/perfil mínimo reais e identificar controles ainda não implementados sem prometer 2FA, exportação, cobrança ou notificações. Não apagar telas existentes para reduzir escopo. Ampliação dessas capacidades depende do escopo acordado.

## Estratégia de validação

| Grupo | Cenários mínimos futuros | Evidência esperada |
|---|---|---|
| Legado | 12 Node + 16 pytest existentes | Logs reais antes/depois; ambiente e commit |
| Login/credenciais | Cadastro, email duplicado, hash diferente de senha, login correto/incorreto | Testes HTTP e inspeção segura, sem imprimir senha/hash |
| Sessão | Ausente, assinatura adulterada, expirado, logout e usuário inativo | 401 e nenhuma alteração em dados |
| Ownership | Listar, detalhar, editar e excluir objeto de outro usuário | Ausência na listagem; 404 nos objetos; banco intacto |
| CRUD | Criar, listar, detalhar, atualizar e excluir cada uma das três entidades | Testes de integração com PostgreSQL real de testes |
| Validação | Valor zero/negativo/não finito/precisão, data inválida, campos desconhecidos | 422 e ausência de escrita parcial |
| Dinheiro e resumos | 0,10 + 0,20; saldo negativo; meses vazios; filtros; várias páginas | Agregados precisos e período consistente |
| Persistência/migração | Upgrade do zero, constraints, restart, rollback de falha, importação repetida | Logs e contagens/somas conferidas |
| UI e segurança | Login e três CRUDs completos, reload, XSS como texto, dupla submissão e sessão expirada | E2E com dados fictícios e prints reais |
| Falhas externas | API indisponível, 500, timeout e câmbio offline | Mensagens úteis, estado preservado, retry explícito |
| Visual | Sete páginas, modais, tema claro/escuro e mobile | Comparação visual com base capturada antes da integração |

Pelo menos cinco testes de backend serão adicionados, mas o aceite é guiado pelos cenários acima, não apenas pela contagem. SQLite não substitui PostgreSQL na prova de constraints/tipos/migrações. Mocks continuam úteis para domínio e falhas externas; não devem simular a própria persistência em todos os testes.

## Documentação e demonstração final

Produzir BRD em PDF conforme R1, ERS com RF/RNF/regras numerados, diagramas finais, cronograma e divisão confirmados. README deve explicar requisitos de máquina, configuração sem segredos, subir serviços, migrar/seed, URLs, login, testes, troubleshooting, backups e limitações de deploy.

Documento de evidências: capa, versão/commit, cabeçalho e rodapé com paginação, sumário, requisitos ligados aos prints, arquitetura, planejamento versus execução real, endpoints/Swagger, banco em container/ORM, testes e resultados, erros controlados, conclusão e limitações. Capturar telas apenas após executar os fluxos; não fabricar prints, reuniões ou contribuições. Revisar o PDF/exportação visualmente.

Ensaio: subir ambiente preparado; login com conta fictícia; criar/ler/editar/excluir transação, meta e evento; recarregar; demonstrar isolamento com segunda conta; conferir dashboard e calendário; mostrar Swagger, tabelas/ORM/migrações e testes. Simular ausência de internet sem perder funções financeiras locais. Preparar imagens/dependências antes da aula e apresentar o câmbio como indisponível ou demonstrativo quando aplicável.

## Contratos documentais disponíveis após a especificação

Registro histórico da etapa documental: minutas [BRD](BRD.md), [ERS](ERS_SRS.md), [regras](REGRAS_NEGOCIO.md) e [rastreabilidade](RASTREABILIDADE.md) produzidas para orientar a implementação posterior. IDs RF01–RF18, RNF01–RNF12, RN01–RN20 e TA01–TA24 devem acompanhar evidências reais.

A etapa documental ainda requeria aceite, confirmação de responsáveis/prazo e diagramas formais. Categorias foram propostas como catálogo fixo consultável, sem CRUD próprio. Frações de centavo são rejeitadas; saldo mantém sinal; dashboard usa mês selecionado e seis meses reais; eventos contam inclusive sem valor. Revisões do legado devem seguir esses contratos e justificar alterações nos testes.

## Resultado da etapa de implementação

Autorização de código recebida na solicitação posterior. Foram implementados backend, migração, autenticação, três CRUDs, resumo, catálogos, erros, Swagger, importador e integração HTTP preservando o frontend. Compose/CI e README foram atualizados. Provas executadas e limites estão em [REGISTRO_EXECUCAO](REGISTRO_EXECUCAO.md); estados atuais em [MATRIZ_REQUISITOS](MATRIZ_REQUISITOS.md).

O plano permanece aberto para homologação PostgreSQL/Docker, reinício de volume, backup/restauração, revisão de acessibilidade, carga, diagramas finais, PDF/DOCX/evidências profissionais e apresentação. Não houve acesso a banco remoto nem importação de dados pessoais. Nenhum push ou merge foi executado. Ajustes futuros devem manter os contratos e justificar mudanças de teste, sem usar SQLite como prova de compatibilidade PostgreSQL.
