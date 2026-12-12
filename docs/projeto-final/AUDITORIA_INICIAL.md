# FinTrack — auditoria inicial

Data: 12/12/2026 (America/Sao_Paulo). Base local: `ba699c6998604fde8a913900f8ba1caf532dc5e0`. Estado inicial do Git: sem alterações. Escopo: auditoria e documentação; nenhuma implementação autorizada nesta etapa.

## Diagnóstico

O frontend pode ser preservado. Há CRUD de transações integrado ao SDK Supabase e CRUD em memória de metas e eventos, além de gráficos, calendário e conversor. Porém, o projeto não contém API própria, autenticação real, ORM, migrações ou banco em Docker. A infraestrutura atual serve arquivos estáticos e executa testes de JavaScript. Acrescentar um backend modular é mais adequado que reescrever a interface.

Os requisitos foram lidos integralmente em [Requisito1.txt](../requisitos_professor/Requisito1.txt) e [Requisito2.txt](../requisitos_professor/Requisito2.txt). Os caminhos sugeridos `docs/requisitos_professor/` não existem nesta cópia. Requisito1 exige BRD em PDF; Requisito2 prefere C#/.NET, mas permite outra linguagem. Os exemplos de pedidos/clientes e a lista de temas são exemplos, não funcionalidades obrigatórias do FinTrack.

## Método e limites

- **Fato verificado:** demonstrado por arquivo local, comando ou execução isolada. As referências abaixo apontam para a base auditada.
- **Hipótese/risco:** consequência possível, sem comprovação em ambiente real.
- **Proposta:** comportamento futuro, condicionado à autorização de implementação.
- Foram inspecionados os arquivos rastreados de aplicação, testes, infraestrutura e documentação. Não foram acessados registros do Supabase, nem alteradas políticas ou bancos remotos. A chave não foi reproduzida.
- Não houve validação visual em navegador, teste ponta a ponta, auditoria de dependências por CVE, build de imagem ou execução remota de CI. Não se afirma ausência de vulnerabilidades.
- A skill `unslop`, já instalada, foi consultada por constar nas instruções recebidas. Seu fluxo de redesign não foi aplicado: não faz parte desta etapa. Não foi reinstalada.

## 1. Estrutura e arquitetura existente

| Local | Responsabilidade verificada |
|---|---|
| `index.html` | Redireciona para `src/index.html` |
| `src/index.html` | Shell da SPA, sete páginas, modais e configurações; eventos inline |
| `src/style.css` | Estilos, temas, layout e breakpoints 1100/860/640 px |
| `src/script.js` | Cerca de 1.025 linhas: estado global, DOM, CRUD, Supabase, armazenamento, gráficos, WebGL e câmbio |
| `src/finance.js` | Funções compartilhadas de totalização, validação e conversão; adaptador AwesomeAPI |
| `tests/` | Suíte Node, suíte pytest e executor JavaScript com DOM/storage simulados |
| `Dockerfile`, `compose.yaml` | Servidor estático e execução isolada dos testes |
| `.github/workflows/ci.yml` | Validação/testes e publicação do diretório `src/` no Pages |
| `docs/` | Dois requisitos do professor e dependência de geração de PDF; sem BRD/SRS existentes |
| `APRESENTACAO.md`, arquivos `.cmd` e `.txt` | Roteiros da avaliação anterior |

Não há diretório backend, controladores HTTP próprios, modelo ORM ou scripts SQL versionados. O SQL do README é apenas uma descrição de schema. `finance.js` já oferece uma separação útil, mas `script.js` mistura apresentação, regras, transporte e persistência. Não caracteriza arquitetura limpa completa.

## 2. Tecnologias e dependências

| Componente | Situação |
|---|---|
| HTML/CSS/JavaScript | Vanilla, sem framework ou bundler |
| Node | Scripts de sintaxe e testes nativos; sem dependências npm declaradas ou lockfile |
| Chart.js | CDN jsDelivr com versão 4.4.1 no HTML |
| Supabase JS | CDN com faixa `@2`, sem patch fixado |
| Fontes | Google Fonts: Plus Jakarta Sans e JetBrains Mono |
| AwesomeAPI | HTTP externo via `fetch`, timeout de 10 segundos em `finance.js` |
| Python | Servidor estático; pytest `>=8,<9`; Docker baseado em `python:3.12-slim` |
| PDF | `docs/requirements.txt` declara reportlab `>=4,<6`; não prova existência de PDF ou gerador |

As versões exatas de pytest, pacote Supabase resolvido por CDN, pacotes apt e imagens não estão travadas. O título “sem dependências” do README não descreve a execução completa da interface. Não foi executado `npm audit`: não há árvore npm que represente as bibliotecas carregadas por CDN. Uma futura análise precisa inventariar também imagens e bibliotecas externas.

## 3. Frontend e comportamento

| Funcionalidade | Evidência de implementação | Limitação observada |
|---|---|---|
| Navegação SPA | `goto`, `PM`, elementos `pg-*` | Manual, sem roteador; não verificada em navegador |
| Home/dashboard | `renderHome`, `renderDash`, `rebuildMonthlyChart` | Totais reais misturados com percentuais, período e histórico simulados |
| Transações | `submitTx`, `deleteTx`, `renderTxList`, `setFilter` | CRUD remoto não exercitado; filtros locais por tipo ou método |
| Metas | `submitGoal`, `deleteGoal`, `renderGoals` | Operações não chamam `saveData`; persistência depende de outra ação |
| Calendário | `submitCal`, `deleteCal`, `renderCal`, `calMove`, `calToday` | Mesmo problema de persistência; “recorrente” é tipo, sem motor de recorrência |
| Distribuição | `renderDist` | Categorias somam despesas; métodos somam todas as transações, inclusive receitas |
| Câmbio | `cambioLoad`, `calcConv`, `swapConv` | Depende de internet; falha limpa cotações e mostra opção de tentar novamente |
| Aparência | `toggleDark`, `toggleSlim`, `applySavedUIState` | Tema e barra lateral persistidos; outros toggles são predominantemente visuais |
| Configurações | HTML `sp-perfil` até `sp-plano` | Perfil, exportações, preferências financeiras e exclusões exibem mensagens sem efetivar operações; 2FA é apenas toggle |
| Sair | `src/index.html:103` | Apenas fecha menu e exibe toast; não há sessão para invalidar |

Perfil Bruce Wayne, plano Pro, cobrança e contatos são conteúdo de demonstração, não entidades persistidas. Preservar os elementos visuais não significa declarar essas funções implementadas. O escopo futuro precisa tornar explícito o que é demonstrativo, sem excluir funcionalidades reais.

Há CSS responsivo, textos alternativos em alguns gráficos e fechamento de modais por Escape. Isso não comprova acessibilidade completa: vários controles são `div` com clique, e foco/teclado, contraste, mobile e animação não foram validados visualmente. A animação WebGL possui retorno quando não há contexto e usa observador de visibilidade.

## 4. Supabase e APIs

`src/script.js:7–9` configura cliente público diretamente no frontend. Foi confirmado apenas o tipo da chave (`publishable`), sem imprimir seu valor. `loadTransacoes` usa `select('*').order('data', {ascending:false})`; criação usa `insert/select/single`; edição e exclusão filtram somente por `id`.

Não há chamada a Supabase Auth, identificação de usuário ou filtro por proprietário no código. As políticas RLS, permissões, constraints efetivas, dados e disponibilidade do projeto remoto **não foram verificados**. Uma chave publicável é destinada ao cliente, mas não substitui autorização por usuário e políticas de banco. A documentação oficial distingue essas funções: [Supabase — API keys](https://supabase.com/docs/guides/getting-started/api-keys).

Há consumo de APIs de terceiros (Supabase e AwesomeAPI); não há API REST desenvolvida neste repositório. `python -m http.server` não implementa regras financeiras, autenticação ou CRUD HTTP próprio.

## 5. Persistência local

`STORAGE_KEYS` declara `fintrack_tx`, `fintrack_goals`, `fintrack_cevs`, `fintrack_dark` e `fintrack_slim`. A chave `tx` é declarada, mas não é lida/escrita pelos métodos de persistência. Transações não têm fallback local implementado.

`saveData` grava metas, eventos, tema e sidebar. `loadData` lê esses quatro valores em um único `try/catch`, sem validar estrutura ou versão. Uma falha de JSON pode interromper leituras posteriores; `saveData` não trata indisponibilidade/quota. As chaves não têm namespace de usuário.

As únicas chamadas a `saveData` encontradas são ao alternar tema, alternar sidebar e concluir salvamento de transação. Criar, editar e excluir metas/eventos não salva imediatamente. Dois experimentos isolados com o executor existente confirmaram criação em memória e storage `null`; detalhes e limitação do mock estão no registro de execução. Além disso, `nextId=400` reinicia a cada carga: foi reproduzida duplicação `[400,400]` com uma meta previamente carregada.

## 6. Entidades e regras existentes

| Entidade | Campos atuais | Regras verificadas |
|---|---|---|
| Transação | `id, desc, val, tipo, met, cat, data` | Descrição não vazia; valor finito positivo; tipo receita/despesa; soma arredonda cada valor em centavos |
| Meta | `id, emoji, nome, alvo, atual` | Nome obrigatório; alvo inválido/zero vira 10000; atual inválido/zero vira 0; progresso limitado apenas no máximo a 100% |
| Evento | `id, tipo, titulo, data, val, obs` | Tipo e título obrigatórios no formulário; valor tem fallback 0; salário/extra contam como entradas planejadas |
| Preferências locais | `dark, slim` | Booleanos esperados, sem validação de schema na leitura |
| Cotação | `code, name, flag, bid, ask, high, low, pct` | Preços positivos e finitos; variação pode ser negativa; conversão via BRL |

Categoria e método são atributos/listas do frontend, não tabelas independentes. “Projetos” representa metas; não existe uma segunda entidade Projeto. Evento não cria automaticamente transação; progresso de meta é informado manualmente. Não inventar vínculos ou automações durante a migração.

Regras a definir na ERS: limites monetários, arredondamento de entrada com mais de duas casas, meta acima do alvo, valor opcional de evento, tamanho de textos, categoria personalizada, ordenação estável e período do dashboard.

## 7. Autenticação, autorização e segurança

| Achado | Evidência | Impacto e grau de certeza |
|---|---|---|
| Ausência de login/autorização próprios | Não há formulário de login funcional nem backend; SDK sem Auth | Fato; requisito não atendido |
| Possível acesso compartilhado remoto | Consultas sem proprietário | Risco alto, dependente de RLS não inspecionada; não se afirma vazamento confirmado |
| Entrada de usuário em HTML | `renderTxList:355`, `renderGoals:520`, `renderCal:575`, recentes e distribuição | Fluxos de injeção HTML/XSS identificados estaticamente; sem exploração em browser/remoto |
| Credenciais futuras | Sem implementação de senhas | Não há hash seguro a avaliar; senha “alterada há 30 dias” é texto fictício |
| Scripts externos | CDN sem `integrity`; Supabase sem patch fixo | Risco de disponibilidade/reprodutibilidade/cadeia de fornecimento, não CVE comprovada |
| Tratamento incompleto | catch/toast para Supabase e câmbio; storage e metas menos protegidos | Não há contrato de erro, logs de servidor ou rollback de unidade de trabalho |
| Validação só no cliente | `Finance.validateTransaction` e formulários | Pode ser contornada; constraints remotas desconhecidas |
| Ambiente futuro | `.gitignore` não inclui `.env` | Precisa ser corrigido antes de criar segredos; nenhum segredo novo foi criado |

Medidas propostas: renderizar texto com APIs DOM seguras; validar entradas também no servidor; Argon2id, sessão curta, isolamento obrigatório por usuário, logs sem senha/token e segredos fora do repositório. Não basta adicionar JWT mantendo os pontos de XSS.

## 8. Inconsistências funcionais e regressões potenciais

- `R` usa `Math.abs`: saldos negativos perdem o sinal em campos que não acrescentam sinal separadamente. A suíte pytest codifica esse comportamento; uma correção exige atualização deliberada do contrato e do teste, sem mascarar regressão.
- Histórico “6 meses” contém quatro posições: três fixas e a última com total de todas as transações. Comparação usa saldo anterior fixo de 5200 e percentuais estáticos no HTML.
- Transações são carregadas por data decrescente e depois invertidas nos renders de recentes. Novas transações são anexadas ao array; ordem pode mudar após recarregar.
- `nextId` pode colidir após recarga; mudança para IDs gerados pelo banco exige adaptar comparação estrita e handlers, sem converter UUID para número por acidente.
- Ao paginar a API, não calcular o saldo sobre apenas uma página. Fornecer agregados coerentes e escopo de período explícito.
- Mudança de origem da aplicação altera acesso ao localStorage. Importação precisa ocorrer na origem antiga ou a partir de arquivo exportado.
- Datas financeiras devem ser datas civis; `toISOString` usa UTC e pode mudar o dia esperado. Calendário possui células de meses adjacentes cujo clique usa mês atual: comportamento a testar/corrigir.
- Inicialização depende do SDK Supabase; ausência do script externo interrompe o código antes de `init`. Chart.js indisponível também pode interromper renderização.

## 9. Testes e linha de base

| Verificação real | Resultado |
|---|---|
| `node --version` | v24.16.0 |
| `npm.cmd run check` | Aprovado, código 0 |
| `npm.cmd test` | 12 testes aprovados, 0 falhas, 0 ignorados |
| `python -m pytest -v -p no:cacheprovider` | Bloqueado antes de executar: Python inacessível |
| `py -m pytest -v -p no:cacheprovider` | Mesmo bloqueio no launcher |
| Docker/Compose | Comando indisponível; não houve build ou teste em container |

Há 16 cenários pytest por parametrização (4 totais, 3 formatação, 1 storage, 8 conversões), mas **não foram executados nesta auditoria**. Usam Node em subprocesso e `vm` com DOM/storage simulados; não testam backend Python. O runner remove `init()` e substitui Supabase; não usa rede. O teste de storage chama `saveData` explicitamente, portanto não detecta a ausência de persistência no fluxo de criação. Os 12 casos Node testam regras e adaptador HTTP simulado, não disponibilidade real da AwesomeAPI.

O mínimo literal de cinco casos automatizados está atendido pelos 12 executados; a cobertura da futura API, login, isolamento e PostgreSQL ainda não existe. Contagem de casos não é medida de cobertura de código.

## 10. Docker e CI/CD

Dockerfile possui base Python 3.12 slim e alvos `web` e `tests`. Web usa usuário numérico sem privilégios e servidor estático na porta 8080. Compose limita publicação a loopback, filesystem somente leitura, healthcheck e restart. Testes têm perfil, rede desabilitada, filesystem somente leitura e `/tmp` em memória. São medidas úteis a preservar.

Não há serviço de banco, volume de dados, ORM ou migração. A imagem de testes instala Node por apt sem fixar versão; build requer rede, execução dos testes não. Docker não está disponível nesta sessão; YAML e Dockerfile foram apenas inspecionados.

Workflow: push/PR para `main` e disparo manual; um job com Node 24, sintaxe e 12 testes, artifact do log Node, Python 3.12/pytest; deploy depende de testes e publica `src/` em push para main ou disparo manual na main. Não há segundo job Node 20, apesar do README. Log pytest não integra o artifact criado antes dessa etapa. Não há validação de imagens, migrações ou PostgreSQL na CI. Execuções reais do GitHub Actions e configuração do Pages não foram verificadas.

Pages continuará útil como hospedagem estática, mas a solução proposta precisará de processo backend e banco em outro ambiente ou Compose local. A publicação atual não pode, por si só, executar o backend proposto.

## 11. README, repositório e documentação

README contém apresentação, uso, stack, schema descritivo e instruções de testes/Docker. Há links locais quebrados para `docs/CHECKLIST.md`, `CENARIOS_TESTES.md`, `evidencias/testes.txt`, `CI_CD.md`, `OBSERVABILIDADE.md`, `APRESENTACAO.md`, `ROTEIRO_COMPLETO.md`, `ENTREGA_EMAIL.md` e `LICENSE`. Não há esses arquivos no inventário rastreado. `APRESENTACAO.md` existe na raiz, em outro caminho.

Roteiros divergem entre cinco e doze testes JS; README representa histórico de seis meses, backend Supabase e CI desatualizados. Autores/atribuições existentes devem ser preservados; disponibilidade de licença deve ser esclarecida, sem inventar autoria.

Git possui `origin` e `meu-repo` para o repositório informado. Sua página pública foi consultada somente para leitura: [repositório GitHub](https://github.com/rth-ur/controle_financeiro). Existência de repositório confirmada; não foram verificados direitos de administração, branch protection ou submissão acadêmica. BRD, ERS, quatro diagramas formais, cronograma/divisão real de tarefas e documento profissional final de evidências não estavam presentes na base.

## 12. Dependências externas e apresentação

| Dependência | Risco | Mitigação proposta |
|---|---|---|
| Supabase hospedado | Rede, permissões e dados compartilhados | CRUD próprio e dados locais de demonstração |
| CDN Chart.js/SDK e fontes | Interface pode falhar offline | Versionar/distribuir assets necessários, manter atribuições; retirar SDK financeiro após corte |
| AwesomeAPI | Serviço ou rede indisponível | Erro legível e cache/fixture explicitamente identificado; não chamar dado simulado de cotação ao vivo |
| Docker/Python ausentes | Não reproduzir execução | Preparar máquina, imagens e dependências antes do ensaio |
| GitHub Pages | Só hospeda estáticos | Demo principal pelo Compose completo; decidir deploy posteriormente |

Conclusão: há base funcional e testes úteis, mas os principais requisitos de backend e documentação permanecem pendentes. Consulte a [matriz](MATRIZ_REQUISITOS.md), a [arquitetura](ARQUITETURA_PROPOSTA.md), o [plano](PLANO_IMPLEMENTACAO.md) e os [riscos](RISCOS_E_DECISOES.md). Nenhum desses documentos equivale à implementação ou à aprovação final do professor.
