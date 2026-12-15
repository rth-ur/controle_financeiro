# FinTrack — Especificação de Requisitos de Software (ERS/SRS)

> Atualização de 14/12/2026: as seções de proposta abaixo são históricas; a implementação existe e o PDF [02_ERS_SRS_FinTrack.pdf](02_ERS_SRS_FinTrack.pdf) está disponível. Consulte [AUDITORIA_FINAL.md](AUDITORIA_FINAL.md) para resultados locais e PostgreSQL/Compose remoto. Dinheiro agora é declarado como string no OpenAPI, conforme o validador. Isso não encerra os RNFs de carga, acessibilidade integral ou restauração. Integrantes confirmados em PLANEJAMENTO.md; atribuições e datas permanecem pendentes.

## Revisão de correspondência com o código em 13/12/2026

Os identificadores RF/RNF/RN/TA são preservados. O contrato efetivo é detalhado em [DOCUMENTACAO_API.md](DOCUMENTACAO_API.md), [OpenAPI](openapi.json), [dicionário](DICIONARIO_DADOS.md) e [diagramas](diagramas/README.md). RF01–RF16/RF18 possuem implementação no escopo descrito, com limites de validação registrados no relatório de testes. RF17 é importador local por CLI, sem integração automática com Supabase ou leitura de storage financeiro.

RF10 utiliza catálogo fixo. Não existe classe/tabela Category ou endpoints de mutação de categorias. RF03 encerra sessão local mesmo quando a revogação remota não pode ser confirmada, informando essa limitação. RF13 preserva formulário quando a gravação falha, mas exige nova entrada quando a gravação confirmou e a recarga de dados falhou. Perfil expõe somente consulta de identidade, sem edição de conta. Esses limites concretizam as decisões registradas e não criam novos requisitos.

O modelo inclui tabelas auxiliares LoginBucket e ImportBatch e a tabela técnica Alembic. Mês de resumo exige ano mínimo 0002 para histórico de seis meses. O schema automático de Decimal e filtros compartilhados tem limitações descritas no guia da API. Testes locais não encerram RNFs de disponibilidade, desempenho, acessibilidade completa ou execução PostgreSQL. Valores de RNF09 continuam metas, sem medição de SLA.

Versão 0.1. Estado: especificação proposta para revisão, sem aprovação formal registrada. Referência: 12/12/2026. Não descreve um backend já implementado. Nomes da equipe, prazo, ambiente de desempenho e responsáveis por aceite: a confirmar.

## 1. Introdução, propósito e fontes

Esta ERS transforma o [BRD](BRD.md) em requisitos verificáveis para a evolução do FinTrack. Fontes principais: [Requisito1](../requisitos_professor/Requisito1.txt), [Requisito2](../requisitos_professor/Requisito2.txt), solicitação do usuário, [auditoria](AUDITORIA_INICIAL.md) e [arquitetura proposta](ARQUITETURA_PROPOSTA.md). Os sete documentos iniciais foram relidos; suas classificações de base não significam conclusão dos requisitos aqui especificados.

RF descreve comportamento funcional; RNF descreve qualidade, restrição ou entrega; RN referencia [regras de negócio](REGRAS_NEGOCIO.md); TA identifica teste de aceitação a executar futuramente. P0 = obrigatório para segurança, integridade ou avaliação; P1 = preservação/qualidade. Todos os aceites desta versão estão **não executados**; a linha de base anterior não é prova desses novos cenários.

## 2. Escopo e visão geral

Preservar a SPA HTML/CSS/JavaScript e seu conjunto financeiro, acrescentando cadastro/login e API REST própria com persistência PostgreSQL. Backend deverá separar HTTP, casos de uso, domínio e infraestrutura. Dados financeiros deixam de depender do Supabase e localStorage; aparência pode continuar local. Toda consulta financeira é privada por usuário.

Existente: CRUD de transações via Supabase; metas/eventos locais com falhas de persistência; cálculos, gráficos e câmbio; testes de regras. Ausente: backend próprio, usuários/sessão, isolamento próprio, ORM, migrações e banco no Compose. Catálogo fixo existe como select; seu endpoint é previsto. Perfil ampliado, 2FA, exportação financeira, notificações, cobranças, recorrência automática e categorias personalizadas ficam fora do escopo inicial. Preservar telas não implica afirmar esses recursos operacionais.

A nova especificação refina a proposta anterior em limites, períodos e critérios. Ela não representa aprovação da stack pelo professor nem autorização de implementação nesta etapa. Se houver divergência técnica, registrar decisão e atualizar contratos antes de codificar.

## 3. Atores

| Ator | Ações previstas | Limite |
|---|---|---|
| Visitante | Cadastro e login | Sem acesso a dados financeiros |
| Usuário autenticado | CRUDs, consultas, calendário, catálogo, câmbio e logout | Somente seus registros |
| Operador de ambiente | Subir serviços, migrar schema, preparar seed/importação autorizada e backups | Papel operacional; não implica painel administrativo ou permissão financeira irrestrita |
| Avaliador/equipe de testes | Executar cenários e inspecionar evidências em dados sintéticos | Sem atribuir identidade real ou acesso a dados pessoais |
| Serviço de câmbio | Fornecer cotações | Não grava dados financeiros |

## 4. Requisitos funcionais

Cada linha é uma obrigação testável do software futuro. Para CRUD, listar e detalhar são as formas de leitura; edição deve permitir alterar todos os campos de negócio, exceto ID/proprietário/timestamps.

| ID | Requisito e critério de aceitação | RB / RN | Teste | Prioridade |
|---|---|---|---|---|
| RF01 | Cadastrar usuário com nome/email/senha válidos; recusar email duplicado e não devolver hash; conta começa sem registros financeiros | RB01; RN01, RN02 | TA01, TA16 | P0 |
| RF02 | Exibir login, autenticar credenciais e obter perfil mínimo; falha mantém tela de login com mensagem genérica | RB01; RN03 | TA02 | P0 |
| RF03 | Encerrar sessão e tratar expiração/recarga; limpar estado privado da UI, invalidar tokens anteriores e solicitar login sem reenviar mutação pendente | RB01, RB02; RN03, RN04 | TA03 | P0 |
| RF04 | Aplicar propriedade em toda operação financeira e agregado; não aceitar user_id do cliente como autorização | RB02; RN04 | TA04 | P0 |
| RF05 | Criar, listar, detalhar, editar e excluir receitas/despesas; sucesso somente após banco; confirmação antes de excluir | RB03; RN05, RN06, RN14, RN15, RN16, RN17 | TA05, TA11 | P0 |
| RF06 | Filtrar transações por tipo, método e datas, paginar e ordenar de forma estável sem alterar totais globais do período | RB03, RB07; RN07, RN08 | TA09 | P0 |
| RF07 | Criar, listar, detalhar, editar e excluir metas, exibindo alvo, atual, progresso e restante | RB05; RN10, RN12, RN16 | TA06 | P0 |
| RF08 | Criar, listar, detalhar, editar e excluir eventos com tipo, título, data, valor opcional e observação | RB06; RN08, RN11, RN12, RN16 | TA07 | P0 |
| RF09 | Consultar calendário mensal com navegação/Hoje, eventos nas datas corretas e totais planejados; clique em mês adjacente usa a data real da célula | RB06; RN08, RN11 | TA07 | P0 |
| RF10 | Consultar catálogo fixo de categorias/métodos e selecionar/trocar classificação da transação; rejeitar código não listado. Não oferecer mutação do catálogo nesta versão | RB04; RN13 | TA10 | P0 |
| RF11 | Apresentar dashboard de mês selecionado, saldo, receitas/despesas, poupança, seis meses de histórico e comparação; obter valores reais do usuário, inclusive após mutações | RB07; RN07, RN09, RN15, RN20 | TA08, TA09 | P0 |
| RF12 | Apresentar distribuição de despesas por categoria e movimentações por método no mesmo mês, com rótulos e totais coerentes | RB04, RB07; RN09, RN13 | TA08, TA10 | P0 |
| RF13 | Validar entradas e informar erros por campo; conservar dados do formulário quando envio falhar; ausência de alteração parcial em banco | RB08, RB09; RN05, RN14, RN15 | TA11, TA13 | P0 |
| RF14 | Carregar dados financeiros exclusivamente da API própria após login; gravar e recuperar após reload/reinício, sem fallback financeiro silencioso em storage | RB08; RN04, RN15, RN17 | TA14 | P0 |
| RF15 | Manter conversor BRL/USD/EUR/BTC, swap, atualização e estado de indisponibilidade; nunca alterar lançamentos pela cotação | RB09; RN19 | TA20 | P1 |
| RF16 | Preservar navegação, tema, sidebar, modais e confirmações; exibir identidade real mínima e identificar controles demonstrativos sem sucesso fictício | RB09; RN16, RN20 | TA19 | P1 |
| RF17 | Fornecer importação local controlada com prévia, origem/proprietário, mapa de IDs e idempotência por lote; nenhuma carga real sem autorização | RB08; RN04, RN17, RN18 | TA18 | P1 |
| RF18 | Expor Swagger/OpenAPI navegável e endpoints de saúde; documentação descreve autenticação, schemas, filtros, exemplos e erros reais | RB10; RN03, RN14, RN15 | TA17, TA14 | P0 |

## 5. Requisitos não funcionais

Métricas numéricas abaixo são metas propostas de engenharia, não requisitos textuais do professor nem medições já obtidas. Quando necessário, confirmar ambiente antes de aferir.

| ID | Requisito verificável | RB / RN | Validação | Prioridade |
|---|---|---|---|---|
| RNF01 | Hash Argon2id com salt individual; nenhum segredo/senha/hash em resposta/log; JWT validado com assinatura, algoritmo fixo, expiração, emissor, audiência, versão e usuário ativo; transporte HTTPS em publicação pública | RB01, RB02; RN02, RN03 | TA03, TA16 | P0 |
| RNF02 | Prevenir injeção de HTML e acesso cruzado; texto do usuário não executa script; queries parametrizadas/ORM; limite de tentativas de login verificável | RB02, RB08; RN04, RN14 | TA04, TA12, TA16 | P0 |
| RNF03 | PostgreSQL em container, tipos decimais/DATE, constraints/FKs, migrações versionadas e operações atômicas; volume preserva dados após restart | RB08; RN05, RN08, RN15, RN17 | TA13, TA14 | P0 |
| RNF04 | Erros padronizados, sem stack/SQL/credenciais; mensagens em português na UI; correlação por request_id; 401/404/409/422/429/500/503 com semântica documentada | RB08, RB09; RN03, RN14, RN15 | TA13, TA17 | P0 |
| RNF05 | Preservar suites legadas e acrescentar no mínimo cinco testes backend distintos, cobrindo autenticação, isolamento, validação, CRUD e banco; todos os TA obrigatórios devem ter resultado registrado antes do aceite final | RB10; RN01 a RN20 | TA15 | P0 |
| RNF06 | Domínio não importa HTTP/ORM; casos de uso coordenam operações; persistência usa SQLAlchemy; novos módulos passam lint e revisão de responsabilidades/nomenclatura | RB10; RN15 | TA21 | P1 |
| RNF07 | Compose reproduz web/API/banco/migrações e perfil de testes, com healthchecks; iniciar banco vazio e reiniciar sem passos ocultos; banco não publicado externamente por padrão | RB08, RB10; RN15 | TA14, TA22 | P0 |
| RNF08 | Fluxos centrais operáveis por teclado, foco visível, labels/erros associados, contraste de texto verificado em ambos os temas; sem controles inacessíveis em 360, 768 e 1366 px de largura | RB09; RN14, RN20 | TA19 | P1 |
| RNF09 | Meta: p95 <= 500 ms para leitura/listagem/resumo e <= 1000 ms para mutação, excluindo login/hash/câmbio, em 200 requisições após aquecimento, cinco clientes concorrentes e 10 mil transações por usuário | RB07, RB09; RN07 | TA24; máquina, versões e recursos Docker a confirmar e registrar | P1 |
| RNF10 | Sem internet após preparo, login, CRUD, dashboard e calendário continuam operacionais; falha de câmbio não bloqueia essas telas. Assets essenciais disponíveis localmente | RB08, RB09; RN19 | TA20, TA22 | P1 |
| RNF11 | Dependências/versões reproduzíveis, CI preservada e ampliada para PostgreSQL, logs de testes anexados; backup/restauração conferidos em ambiente descartável | RB08, RB10; RN18 | TA15, TA22 | P1 |
| RNF12 | Entrega inclui BRD PDF, ERS, quatro diagramas, planejamento/divisão confirmados, README reproduzível, código GitHub e evidências profissionais reais com cabeçalho/rodapé/prints; demonstração funcional | RB10; RN20 | TA23 | P0 |

RNF08 não afirma conformidade integral com norma de acessibilidade. RNF09 não é SLA de produção: será revisado se a máquina de apresentação não suportar o cenário, com decisão explícita e sem alterar resultado medido.

## 6. Dados e regras relacionadas

As vinte regras são definidas em [REGRAS_NEGOCIO.md](REGRAS_NEGOCIO.md). No dicionário abaixo, tamanhos são limites propostos em caracteres Unicode; strings financeiras seguem RN05. Não criar relações de contribuição de meta ou pagamento de evento que não estejam especificadas.

| Objeto | Campos de entrada | Campos controlados pelo servidor |
|---|---|---|
| Usuário | nome 1–100 após trim; email válido até 254; senha 15–128 caracteres, espaços permitidos, sem trim ou truncamento | UUID, hash, ativo, versão de token e timestamps |
| Transação | descrição 1–200; valor > 0; tipo válido; método e categoria obrigatórios do catálogo; data obrigatória | UUID, proprietário, timestamps |
| Meta | nome 1–100; alvo > 0; atual >= 0, padrão 0 somente se omitido na criação; emoji opcional até 32, apresentação padrão se ausente | UUID, proprietário, timestamps; progresso calculado |
| Evento | título 1–150; tipo; data; valor opcional null ou >= 0; observação opcional até 1000 | UUID, proprietário, timestamps |

Atualização PATCH omite campos inalterados e valida o estado final; null só em campos opcionais. Rejeitar corpo vazio de PATCH, propriedades desconhecidas e tentativa de alterar campos controlados. IDs inválidos/entrada malformada geram 422; ID válido inexistente ou alheio gera 404. Catálogo é constante versionada, não tabela CRUD independente nesta versão.

## 7. Restrições técnicas e contratos de interface

Stack proposta mantida: Python/FastAPI, Pydantic, SQLAlchemy 2, Alembic, PostgreSQL, JWT, Argon2id, pytest e Compose. Requisito2 permite outra linguagem apesar da preferência por C#/.NET. Versões exatas serão fixadas e testadas na implementação. Sem reescrita de frontend, microsserviços, acesso direto do navegador ao banco novo ou alteração de banco remoto nesta etapa.

### IF01 — Navegador e API

API JSON UTF-8 sob `/api/v1`, mesma origem via proxy. `Authorization: Bearer` nas rotas privadas. Dinheiro é string decimal; datas são ISO civis; timestamps UTC. Erro: `{error: {code, message, details, request_id}}`, sem reproduzir valores de senhas nos detalhes. Requisições sem token são 401; conflitos 409; validação 422; excesso 429 com indicação de retry; falha inesperada 500; dependência essencial indisponível 503. Operações HTTP desconhecidas seguem 404/405.

Rotas previstas: `POST /auth/register`, `POST /auth/login`, `GET /auth/me`, `POST /auth/logout`; GET/POST em `/transactions`, `/goals`, `/events`; GET/PATCH/DELETE em cada `/{id}`. Listas retornam `{items,total,limit,offset}`, limit padrão 20 e máximo 100. Transações/eventos ordenam por data decrescente e ID ascendente em empate; metas por criação decrescente e ID ascendente. Transações aceitam tipo, método, date_from/date_to inclusivos; eventos aceitam intervalo. Intervalo invertido é 422.

`GET /catalogs` retorna categorias e métodos, autenticado, somente leitura. `GET /dashboard/summary?month=YYYY-MM` retorna o período, totais, histórico de seis meses e distribuições, sem limitação pela página da lista. Contratos detalhados de schemas/respostas serão refletidos no OpenAPI. Healthchecks `/health/live` e `/health/ready` são públicos e mínimos; `/docs` e `/openapi.json` não expõem dados de usuário nem contornam autenticação das operações.

Token em memória, validade proposta de 15 minutos, sem refresh; logout incrementa versão e invalida tokens anteriores em todas as abas. Nova autenticação necessária após recarga. Resposta de login inválido não distingue email ausente de senha errada. Limite proposto: cinco falhas por combinação de IP/email normalizado em janela de 15 minutos; sexta tentativa no período retorna 429; controle adicional de 50 tentativas por IP/15 minutos. Contadores no banco local, sem registrar senha; produção distribuída requer revisão. Parâmetros devem constar em configuração e testes determinísticos.

### IF02 — Persistência e implantação

Banco acessível apenas por API/migrações na rede interna Compose; credenciais externas ao código, exemplo sem segredos. Commit da unidade de trabalho confirma operação; erro causa rollback. Alembic reproduz schema em banco vazio; banco de testes separado do banco demo. Arquivos de backup/importação com dados pessoais não são versionados. Sem usar `down -v` como instrução normal de desligamento.

### IF03 — Câmbio e assets

Preservar adaptador AwesomeAPI para USD/EUR/BTC contra BRL e timeout existente de dez segundos. Falha exibe indisponibilidade e retry; não se exige cache nesta versão. Valores fictícios, se usados em demo, têm rótulo claro. Chart.js/fontes devem estar preparados localmente para demonstração offline; o SDK Supabase deixa o fluxo financeiro após migração validada.

### IF04 — Importação operacional

Ferramenta local, não upload público obrigatório. Recebe exportação versionada, ID de lote/origem e usuário confirmado. Formato exato do arquivo e fluxo de correção serão definidos em A08 antes da implementação, com preservação de todos os campos legados. Esse contrato pendente bloqueia importação de dados reais, não o CRUD com dados sintéticos.

## 8. Fluxos e condições de operação

Cadastro válido retorna 201; login retorna 200; criação financeira retorna 201; leitura/edição retorna 200; exclusão e logout retornam 204. A UI mantém formulário ao falhar, desabilita envio enquanto pendente e só mostra sucesso com confirmação. Em timeout de escrita, consultar estado antes de reenviar; a especificação não promete idempotência de todo POST, somente do lote de importação.

Sessão expirada limpa arrays privados e bloqueia navegação financeira até login; não apaga dados no banco. Confirmação de exclusão é uma interação da UI, não um segundo fator de API. Falha ao carregar dados aparece como erro, não como saldo zero confirmado. Os fluxos de negócio FP01–FP04 estão no BRD.

## 9. Catálogo de testes de aceitação

Todos são **planejados, não executados**. “A/B” são contas sintéticas, não stakeholders reais. Registrar commit, ambiente, entrada, saída observada, resultado e evidência. As verificações de documento/processo também são aceites, embora não sejam testes automatizados de aplicação.

| ID | Preparação e ação | Resultado esperado verificável |
|---|---|---|
| TA01 | Cadastrar email válido com caixa mista/espaços externos; repetir normalizado; tentar campos inválidos | Primeiro 201, duplicado 409, inválido 422; uma conta, sem finanças fictícias e sem hash na resposta |
| TA02 | Login com senha correta, incorreta e email ausente; abrir perfil mínimo | Correto 200 e identidade certa; demais 401 com mesma mensagem; sem dados financeiros antes do login |
| TA03 | Usar token ausente, adulterado, expirado, de usuário inativo, emissor/audiência incorretos; logout e reutilização; recarregar UI | Rejeição 401 em todos os casos inválidos; logout 204, token antigo 401; estado privado limpo e login requerido após reload |
| TA04 | A cria uma instância de cada entidade; B tenta listar, detalhar, editar, excluir, agregar e importar atribuindo owner A | Listas/agregados de B não contêm A; detalhes/mutações 404; campo owner indevido rejeitado; registros A intactos |
| TA05 | A cria receita 100 e despesa 30, lista/detalha, altera despesa para 40, cancela e confirma exclusão | CRUD retorna status contratados, saldo 70→60→100; cancelamento mantém 60; excluído não reaparece após login/reload |
| TA06 | Criar meta alvo 100, atual 25; editar atual 125; consultar e excluir | Progresso 25,0%→125,0%, barra limitada, restante zero ao concluir; saldo financeiro inalterado; remoção persistida |
| TA07 | Criar evento salario 100, fixo 30 e outro sem valor no mesmo mês; editar data por célula adjacente e excluir | Contagem inicial 3, entrada planejada 100, saída 30; datas corretas; CRUD persistido; nenhum lançamento/recorrência criado |
| TA08 | Dados 0,10+0,20 receita/0,30 despesa; depois receita 100/despesa 150 em mês distinto; alterar/excluir | Saldo 0,00 e −50,00; mês, distribuições e seis meses coerentes; valores fixos do legado ausentes; mês sem receita tem poupança não aplicável |
| TA09 | Mais de 100 transações, dois meses, datas iguais e tipos/métodos diversos; navegar páginas/filtros | Ordenação estável no conjunto sem mutações concorrentes, sem repetição/omissão; total correto; resumo independe de limit/offset |
| TA10 | Consultar catálogo e tentar código inválido; mudar despesa de categoria; tentar modificar catálogo | Catálogo corresponde à lista especificada; inválido 422; distribuição muda sem mudar saldo; nenhuma rota de mutação disponível |
| TA11 | Enviar zero/negativo/fração de centavo/NaN/excesso, datas inválidas, texto vazio/longo, campo desconhecido, ID/owner em PATCH e corpo vazio | 422 sem escrita; limite monetário máximo aceito quando permitido; 1.230 normaliza e 1.231 rejeita; null só nos opcionais |
| TA12 | Salvar textos com tags/aspas/payload de script em cada campo textual e renderizar listagens/modais/calendário | Conteúdo aparece como texto, sem execução/alteração do DOM fora do conteúdo esperado; validação servidor não é contornada |
| TA13 | Induzir falha de banco e timeout, enviar duas vezes por clique, receber 401/409/422/500/503 | Rollback, erro padronizado sem dados sensíveis; formulário preservado; sem sucesso falso ou retry automático de POST; envio pendente bloqueado |
| TA14 | Criar banco vazio via migração, cadastrar dados, reiniciar serviços/volume preservado e fazer novo login; indisponibilizar banco | Schema e constraints corretos; dados idênticos; readiness acusa indisponibilidade e recupera; sem fallback em localStorage |
| TA15 | Executar suites legadas e novos testes backend em CI/local; conferir cenários cobertos | Resultados reais registrados; mínimo cinco backend distintos e cobertura dos grupos essenciais; nenhuma falha ocultada por remoção de teste |
| TA16 | Inspecionar cadastro/login com dados sintéticos, hash validável e logs; repetir senha em duas contas; exceder limites de login | Hashes diferentes e verificáveis; ausência de senha/hash/token em logs/respostas indevidas; 429 na sexta falha e no limite por IP; HTTPS/configuração pública verificados se houver deploy |
| TA17 | Abrir Swagger e comparar rotas implementadas/schemas/status, executar login e um CRUD de cada entidade | 100% das rotas de aplicação documentadas; exemplos executam; erros/autorização descritos; `/docs` não libera operação privada sem token |
| TA18 | Dry-run de lote válido/inválido, aplicar válido e repetir; incluir IDs legados duplicados | Prévia fiel, lote inválido sem escrita, válido com contagens/somas corretas, repetição sem duplicar; origem preservada e owner correto |
| TA19 | Percorrer sete páginas e CRUDs via teclado em 360/768/1366 px, ambos os temas; testar reload de preferências e controles simulados | Foco/labels/erros legíveis, operações alcançáveis, contraste verificado, tema/sidebar persistidos; identidade real e controles simulados identificados |
| TA20 | Câmbio com resposta válida, HTTP inválido e timeout; converter e fazer swap; desligar internet | Conversão prevista; indisponibilidade clara em falha, sem cotação falsa; dados financeiros não mudam e CRUD local continua |
| TA21 | Revisar dependências dos módulos, implementação ORM e executar lint | Domínio sem imports de HTTP/ORM; regras testáveis; CRUD usa ORM; revisão e lint sem pendências impeditivas |
| TA22 | Preparar imagens/assets, seguir README em ambiente limpo, executar sem internet e restaurar backup em banco descartável | Serviços saudáveis, operações centrais funcionais, contagens/somas do backup preservadas; versões e comandos registrados |
| TA23 | Revisar pacote acadêmico, links, rastreabilidade, PDF e diagramas; ensaiar demonstração | BRD PDF legível; ERS/diagramas correspondem ao código; cronograma/responsáveis confirmados; evidências reais; GitHub acessível e demo completa |
| TA24 | Executar carga definida em RNF09 com dados sintéticos e registrar hardware/versões/cenário | p95 dentro das metas propostas, sem erro de integridade; resultados não substituídos por estimativas |

## 10. Matriz de rastreabilidade da ERS

| Necessidade de negócio | Requisitos de software | Regras | Aceites principais |
|---|---|---|---|
| RB01 | RF01, RF02, RF03, RNF01 | RN01, RN02, RN03 | TA01, TA02, TA03, TA16 |
| RB02 | RF03, RF04, RNF01, RNF02 | RN03, RN04, RN14 | TA03, TA04, TA12 |
| RB03 | RF05, RF06 | RN05, RN06, RN07, RN08, RN14, RN15, RN16, RN17 | TA05, TA09, TA11 |
| RB04 | RF10, RF12 | RN09, RN13 | TA10, TA08 |
| RB05 | RF07 | RN10, RN12, RN16 | TA06, TA11 |
| RB06 | RF08, RF09 | RN08, RN11, RN12, RN16 | TA07 |
| RB07 | RF06, RF11, RF12, RNF09 | RN07, RN09, RN13, RN15, RN20 | TA08, TA09, TA10, TA24 |
| RB08 | RF13, RF14, RF17, RNF02, RNF03, RNF04, RNF07, RNF10, RNF11 | RN04, RN05, RN08, RN14, RN15, RN17, RN18, RN19 | TA11, TA13, TA14, TA18, TA22 |
| RB09 | RF13, RF15, RF16, RNF04, RNF08, RNF09, RNF10 | RN14, RN16, RN19, RN20 | TA13, TA19, TA20, TA24 |
| RB10 | RF18, RNF05, RNF06, RNF07, RNF11, RNF12 | RN15, RN18, RN20; demais conforme teste | TA15, TA17, TA21, TA22, TA23 |

A relação completa **professor → RB → RF/RNF → RN → implementação → teste** está em [RASTREABILIDADE.md](RASTREABILIDADE.md), evitando atribuir exigências tecnológicas a regras de negócio que não as justificam.

## 11. Pendências e controle de alterações

Confirmar equipe/prazo e responsáveis; revisar limites e políticas de senha, sessão e rate limit; validar catálogo fixo como escopo inicial; definir formato de importação e propriedade dos dados; confirmar ambiente de medição. As escolhas descritas são a proposta concreta de referência, não omissões a serem resolvidas silenciosamente no código. Toda alteração deve atualizar RF/RNF/RN, testes, estimativa e decisão correspondente. Documentos PDF/DOCX, diagramas formais finais e evidências de execução serão produzidos posteriormente.
