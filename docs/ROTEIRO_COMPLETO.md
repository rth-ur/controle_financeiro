# Roteiro completo de apresentação do FinTrack

**Disciplina:** Engenharia de Software  
**Avaliação:** Segunda menção  
**Data:** 02/12/2026  
**Projeto:** FinTrack — Controle Financeiro  
**Integrantes:** Arthur Clemente, Wendel Cavalcante e Wadson Venancio  
**Repositório informado:** https://github.com/rth-ur/controle_financeiro

## Como utilizar este roteiro

Tempo sugerido: **18 minutos**, sem perguntas. Esse tempo é uma sugestão de ensaio, não uma duração informada pelo professor. As citações contêm falas sugeridas; as instruções de tela orientam a demonstração e não precisam ser lidas.

O roteiro cobre a contextualização, a evolução, os cenários e resultados de testes, o pipeline de CI, a proposta de observabilidade e o desafio extra de CD. Ao final há perguntas prováveis e uma versão de 10 minutos.

Para ensaiar individualmente, use os roteiros separados: [Wendel](FALA_WENDEL.md), [Arthur](FALA_ARTHUR.md) e [Wadson](FALA_WADSON.md).

**Estado comprovado na preparação:** 12 testes aprovados localmente e sintaxe validada. O pipeline remoto foi aprovado e publicou a aplicação no GitHub Pages. Os cenários manuais validados estão registrados em `CENARIOS_TESTES.md`. As ferramentas de observabilidade não foram instaladas; sua aplicação é uma proposta, conforme permitido no enunciado.

### Divisão para três pessoas

| Responsável | Seções | Conteúdo | Tempo |
|---|---|---|---|
| Wendel Cavalcante | 1 a 6 | Abertura, problema, aplicação, arquitetura, evolução e cenários de testes | 6 minutos e 30 segundos |
| Arthur Clemente | 7 a 10 | Execução dos testes, resultados, qualidade, pipeline de CI e desafio de CD | 6 minutos e 30 segundos |
| Wadson Venancio | 11 a 15 | Observabilidade, telemetria, métricas, logs, traces, ferramentas e conclusão | 5 minutos |

Substituir os campos pelos nomes completos. A terceira pessoa tem um bloco um pouco menor porque concentra os conceitos e as quatro ferramentas exigidas. As duas primeiras também utilizam parte do tempo nas demonstrações.

### O que cada pessoa deve preparar

- **Pessoa 1:** estudar a arquitetura e a documentação dos cenários; ensaiar a navegação e o exemplo de receita de R$ 100 e despesa de R$ 30; explicar a separação de `finance.js` e selecionar três cenários relevantes.
- **Pessoa 2:** ensaiar `npm.cmd run check` e `npm.cmd test`; estudar o workflow; deixar aberta a execução real do GitHub Actions; explicar a dependência do deploy em relação aos testes e demonstrar a hospedagem somente se estiver validada. A suíte pytest também faz parte do workflow remoto e deve ser mostrada nos logs.
- **Pessoa 3:** estudar `OBSERVABILIDADE.md`; ensaiar os exemplos de métricas, log e trace; explicar Prometheus, Grafana, ELK e OpenTelemetry; apresentar o ciclo de melhoria contínua e encerrar com os artefatos.

Durante as perguntas, a Pessoa 1 responde sobre a solução e os cenários, a Pessoa 2 sobre execução e CI/CD e a Pessoa 3 sobre observabilidade. Todos devem conhecer a visão geral do projeto.

## Preparação antes da apresentação

- [x] Preencher os nomes e definir quem fala e quem opera cada demonstração.
- [x] Confirmar o repositório: `rth-ur/controle_financeiro`.
- [x] Executar os testes na versão que será apresentada.
- [x] Validar e registrar os cenários manuais prioritários com dados fictícios.
- [x] Executar o pipeline no GitHub e guardar a URL da execução.
- [x] Validar a aplicação publicada no desafio extra e guardar a URL.
- [ ] Deixar abertos aplicativo, terminal na raiz do projeto, testes, workflow e documentação.
- [ ] Manter o relatório local disponível como alternativa em caso de falha de internet.

**Commit apresentado:** `52bf5d6a974cc6d4579002993f5c76a2564d42eb`  
**Execução remota:** https://github.com/rth-ur/controle_financeiro/actions/runs/46335956910  
**Aplicação hospedada:** https://rth-ur.github.io/controle_financeiro/  
**Cenários manuais executados:** CM01, CM02, CM04, CM06 e CM08; CM03 teve a confirmação de exclusão validada e aguarda a remoção dos dados fictícios.

## 1 Abertura — 30 segundos

**Na tela:** nome do projeto e integrantes.

> Bom dia! Nós somos [nomes] e vamos apresentar o FinTrack, uma aplicação web de controle financeiro pessoal.
>
> Vamos começar retomando brevemente o problema e a solução. Em seguida, vamos mostrar a evolução do projeto, com foco nos testes, na integração contínua e nos conceitos de observabilidade aplicados à nossa aplicação.
>
> Também vamos explicar a esteira preparada para publicação automática e o estado atual do desafio de CI/CD.

## 2 Problema e proposta da solução — 45 segundos

**Na tela:** página inicial ou dashboard.

> O problema que buscamos atender é a dificuldade de organizar receitas, despesas e compromissos financeiros em um único lugar.
>
> Quando essas informações ficam espalhadas, fica mais difícil entender o saldo disponível, identificar gastos e acompanhar metas.
>
> O FinTrack reúne essas informações em uma interface web. O usuário pode registrar movimentações, visualizar indicadores, organizar metas e eventos financeiros e consultar cotações.
>
> O público pensado para a solução é quem quer acompanhar as próprias finanças de forma visual e acessível pelo navegador.

Não apresentar redução de gastos ou ganho de produtividade como resultados medidos: não há estudo com usuários que comprove esses efeitos.

## 3 Funcionalidades e demonstração inicial — 1 minuto e 15 segundos

**Na tela:** transações, dashboard, metas, calendário e câmbio. Percorrer rapidamente, sem explicar todos os botões.

> A funcionalidade central é o gerenciamento de transações: cadastrar, editar e excluir receitas e despesas. Esses registros alimentam os totais exibidos no sistema.
>
> O dashboard apresenta indicadores e gráficos. As metas ajudam a organizar objetivos financeiros, enquanto o calendário reúne eventos e vencimentos.
>
> A consulta de câmbio utiliza uma API externa para buscar cotações e permitir conversões entre as moedas disponíveis.

### Demonstração

Usar ambiente de demonstração com Supabase previamente validado. Anotar o saldo inicial **S**, pois podem existir registros anteriores.

| Passo | Ação | Resultado esperado |
|---|---|---|
| 1 | Cadastrar receita fictícia de R$ 100,00 | Saldo S + 100 |
| 2 | Cadastrar despesa fictícia de R$ 30,00 | Saldo S + 70 |
| 3 | Mostrar registros e saldo | Valores refletem as movimentações |
| 4 | Se houver tempo, recarregar | Registros são recuperados do banco |

> Neste exemplo, a receita de cem reais e a despesa de trinta aumentam o saldo em setenta reais. Esse comportamento precisa ser protegido por testes para que futuras mudanças não alterem o cálculo sem percebermos.

**Transição:**

> Para entender como esses dados circulam, vamos mostrar a arquitetura.

## 4 Arquitetura e tecnologias — 1 minuto e 30 segundos

**Na tela:** estrutura do projeto e este fluxo.

```text
Navegador
  ├── HTML e CSS: estrutura e apresentação
  ├── script.js: interface, estado e operações
  ├── finance.js: regras financeiras e adaptador de câmbio
  ├── Supabase: persistência das transações
  ├── localStorage: metas, eventos e preferências
  └── AwesomeAPI: consulta de cotações

GitHub Actions: validação e testes → publicação de src/ no Pages
```

> O FinTrack é uma aplicação de página única construída com HTML, CSS e JavaScript, sem framework de interface. A navegação alterna as seções da aplicação.
>
> As transações são armazenadas no Supabase. Metas, eventos e algumas preferências ficam no localStorage, que é um armazenamento do próprio navegador. Por isso, esses dados locais não são automaticamente compartilhados entre dispositivos.
>
> Para os gráficos usamos Chart.js, e as cotações vêm da AwesomeAPI.
>
> Na evolução voltada aos testes, separamos as regras financeiras em finance.js. Esse arquivo é carregado pelo navegador e pelos testes executados no Node.js. Assim, os testes verificam o mesmo código que a aplicação utiliza.
>
> O GitHub Pages recebe os arquivos estáticos da interface. O banco continua no Supabase e o câmbio continua dependendo da API externa.

**Continuação da Pessoa 1:**

> Com essa arquitetura em mente, vou explicar a evolução dos testes e os cenários que definimos para verificar os comportamentos mais importantes.

## 5 Evolução do projeto — 1 minuto

**Na tela:** `src/finance.js` e `tests/api.tests.js`.

> Um ponto importante foi melhorar o que os testes realmente verificam. A suíte anterior substituía a chamada de rede por dados fixos e verificava esses próprios dados. Ela não executava as regras usadas pela aplicação.
>
> Agora, os testes chamam as funções reais de cálculo de totais, validação de transações, conversão e carregamento de cotações. Quando precisamos controlar a rede, simulamos apenas o transporte externo.
>
> Também ajustamos o cálculo dos totais para somar em centavos, rejeitamos valores não finitos e validamos as respostas de câmbio. A consulta tem um limite de dez segundos e, quando a atualização falha, o estado antigo de câmbio é limpo para não apresentar uma conversão como atualizada.

**Exemplo de precisão:**

> Números decimais em JavaScript podem produzir pequenos resíduos de representação. Nosso teste usa receitas de dez e vinte centavos e uma despesa de trinta centavos. O resultado esperado é exatamente zero. A soma em centavos protege esse comportamento nos totais.

Essa explicação se refere ao cálculo de totais; não afirmar que toda a aplicação utiliza aritmética decimal exata.

## 6 Cenários de testes — 1 minuto e 30 segundos

**Na tela:** [documentação dos cenários](CENARIOS_TESTES.md).

> Um cenário de teste descreve uma situação, a ação executada e o resultado esperado. Incluímos caminhos de sucesso, valores de limite e situações de falha.
>
> A suíte possui doze cenários automatizados. Os primeiros verificam saldo e transações. Depois, verificamos o adaptador de câmbio em respostas válidas e inválidas. Por último, verificamos as conversões.

| Grupo | Cenários | Cobertura |
|---|---|---|
| Totais | CT01–CT02 | Lista vazia, saldo negativo e soma em centavos |
| Validação | CT03–CT05 | Dados válidos, campos obrigatórios e valores inválidos |
| Câmbio | CT06–CT10 | Resposta válida, HTTP 503, rede/timeout, JSON inválido e campos inconsistentes |
| Conversão | CT11–CT12 | Conversão direta, inversa, cruzada, mesma moeda e entradas inválidas |

> Um exemplo é o saldo negativo: receita de cem e despesa de cento e cinquenta devem produzir menos cinquenta. Outro é a resposta HTTP 503, que deve gerar um erro no adaptador. Também verificamos que uma cotação ausente ou inválida não seja aceita para conversão.
>
> Documentamos ainda cenários manuais para cadastrar, editar, excluir, recarregar os dados, simular falhas e acessar a aplicação publicada. Esses cenários complementam os testes automatizados porque verificam a experiência completa da interface.

Informar os cenários manuais efetivamente executados conforme `CENARIOS_TESTES.md`; os cenários que exigem simulação de indisponibilidade permanecem pendentes e devem ser apresentados como tal.

## 7 Demonstração dos testes e contribuição para a qualidade — 2 minutos e 30 segundos

**Passagem da Pessoa 1 para a Pessoa 2:**

> Agora que apresentamos os cenários, [nome da Pessoa 2] vai executar os testes, explicar os resultados e mostrar como essas verificações fazem parte do pipeline.

**Na tela:** terminal na raiz do projeto.

```powershell
npm.cmd run check
npm.cmd test
```

Em outros terminais, utilizar `npm run check` e `npm test`. No Windows, `npm.cmd` evita o bloqueio do arquivo `npm.ps1` por políticas do PowerShell.

> Primeiro verificamos a sintaxe dos scripts. Essa etapa identifica erros de sintaxe, mas não verifica sozinha se o comportamento está correto.
>
> Em seguida, executamos os testes com o executor nativo do Node.js e suas asserções. Não precisamos instalar um framework adicional para essa suíte.

**Ação:** esperar a saída e mostrar o resumo. Se o resultado atual divergir do relatório salvo, explicar o resultado atual.

> Na execução registrada para esta entrega, tivemos doze testes aprovados e nenhuma falha. A saída detalhada está salva no repositório.

**Ação:** abrir CT07 ou CT11 no arquivo de testes.

> Neste teste, definimos a entrada e verificamos o resultado esperado. Se uma alteração produzir outro resultado, a asserção falha e o processo retorna um código de erro.
>
> No teste de câmbio, a resposta do serviço externo é simulada. Isso permite repetir a verificação sem depender da internet e provocar situações como HTTP 503 de forma controlada. O código do adaptador continua sendo o mesmo usado na aplicação.
>
> A contribuição para a qualidade é detectar regressões cedo e bloquear a publicação quando esses testes falham. Isso não significa que todos os defeitos foram eliminados. A suíte não acessa o Supabase real, não verifica o layout e não comprova a disponibilidade da AwesomeAPI.

**Nota sobre timeout:** a suíte verifica a presença do sinal de cancelamento e a propagação de uma rejeição simulada. Ela não espera dez segundos para medir o cancelamento real.

**Alternativa:** se não for possível executar, abrir [o relatório salvo](evidencias/testes.txt) e identificá-lo como uma execução local anterior.

**Continuação da Pessoa 2:**

> Para que essa verificação não dependa apenas de alguém lembrar de executá-la, integramos os comandos ao pipeline. Vou mostrar agora esse fluxo.

## 8 Integração contínua e etapas do pipeline — 1 minuto e 45 segundos

**Na tela:** `.github/workflows/ci.yml`.

> Integração contínua é a prática de integrar mudanças com frequência e verificá-las automaticamente. No FinTrack, o workflow foi configurado para executar em pushes e pull requests destinados à main, além de permitir execução manual.
>
> O primeiro job prepara o ambiente, obtém o código, verifica a sintaxe e executa os testes. A saída é gravada em um arquivo e disponibilizada como artefato, inclusive quando os testes falham.

| Etapa | Configuração | Finalidade |
|---|---|---|
| Checkout | `actions/checkout` | Obter o código do commit |
| Ambiente | `actions/setup-node` | Preparar Node.js 24 |
| Sintaxe | `npm run check` | Identificar erros de sintaxe |
| Testes | `npm test` | Verificar comportamentos automatizados |
| Evidência | `resultados-testes` | Guardar a saída para inspeção |
| Deploy | `needs: test` | Exigir aprovação do job de testes |

> Não temos etapa de build porque a aplicação é composta de arquivos estáticos. Também não precisamos instalar pacotes para executar a suíte, que usa bibliotecas nativas do Node.js.
>
> Ao salvar o relatório, preservamos o código de erro dos testes com pipefail. Assim, gerar o arquivo de saída não transforma um teste reprovado em uma execução bem-sucedida.

## 9 Demonstração do pipeline — 1 minuto e 15 segundos

### Se houver execução remota disponível

1. Abrir o repositório correto e a aba **Actions**.
2. Selecionar **CI / CD** e uma execução do commit apresentado.
3. Mostrar o evento que iniciou a execução e o status dos jobs.
4. Abrir a etapa de testes e seu resumo.
5. Mostrar o artefato `resultados-testes`.
6. Para demonstrar o acionamento manual, utilizar **Run workflow**. Iniciar antes da explicação para reduzir a espera.

> Aqui temos uma execução real para este commit. Podemos identificar o que iniciou o workflow, acompanhar cada etapa e consultar os resultados. O relatório fica associado à execução para facilitar a investigação de falhas.

Se houver uma execução de falha proposital já preparada em uma branch de demonstração:

> Nesta execução, uma expectativa de teste foi alterada para provocar uma reprovação. O pipeline detectou a divergência. Após a correção, a execução voltou a passar.

Não afirmar que esse experimento aconteceu sem a evidência correspondente. Não modificar a `main` ao vivo para provocar uma falha.

### Contingência: se a execução remota não abrir durante a apresentação

> O workflow foi executado e aprovado no repositório. Se a página do GitHub estiver indisponível no momento, mostraremos a URL registrada, o YAML e a evidência local, deixando claro que a demonstração ao vivo foi impedida pela conexão.

Essa alternativa não substitui a demonstração; por isso, manter a URL da execução aprovada aberta antes da apresentação.

## 10 Desafio extra de CI/CD — 1 minuto

**Na tela:** job `deploy` e URL publicada, se validada.

> A parte de CI verifica a mudança. A parte de CD preparada neste projeto publica os arquivos no GitHub Pages após a aprovação dos testes.
>
> O job de deploy depende do job de testes por meio de needs: test. Ele só publica a partir da main, em push ou execução manual. Pull requests executam as verificações, mas não publicam a aplicação.
>
> A publicação empacota o diretório src e utiliza as ações de deploy do Pages. As permissões de publicação ficam concentradas no job de deploy, e as publicações são serializadas para evitar concorrência.

**Se concluído:** abrir o endereço retornado pelo job e demonstrar a navegação e uma funcionalidade ensaiada.

> Esta é a aplicação hospedada a partir da execução que mostramos. A demonstração da esteira e o acesso à aplicação são as evidências do desafio extra.

**Se pendente:**

> A esteira está preparada, mas ainda não temos a publicação validada. Não consideramos o desafio extra concluído apenas pela existência da configuração.

**Passagem da Pessoa 2 para a Pessoa 3:**

> Depois de testar e publicar, precisamos entender como a aplicação se comporta durante o uso. Esse é o papel da observabilidade, que [nome da Pessoa 3] vai explicar.

## 11 Observabilidade e telemetria — 45 segundos

**Na tela:** “Como entender o que acontece durante o uso?”.

> Observabilidade é a capacidade de compreender o estado interno de um sistema a partir dos sinais que ele produz.
>
> No FinTrack, se uma transação não for salva, precisamos investigar se houve uma entrada inválida, falha de rede ou erro do serviço. Se a aplicação estiver lenta, precisamos identificar em qual etapa está a demora.
>
> Telemetria é a coleta e o envio desses sinais para análise. Vamos apresentar uma proposta aplicada ao FinTrack. As ferramentas não foram instaladas nesta entrega, conforme a possibilidade prevista no enunciado.

## 12 Métricas, logs e traces — 1 minuto e 30 segundos

### Métricas

> Métricas são medidas numéricas acompanhadas ao longo do tempo. Seriam relevantes a quantidade de tentativas de salvar transações, a proporção de falhas e a duração das consultas de câmbio.
>
> Se cem consultas forem feitas e dez falharem, teremos uma taxa de falha de dez por cento. Esse é um exemplo didático, não um dado medido na aplicação.

### Logs

> Logs registram eventos com contexto. Em uma falha, poderíamos registrar horário, operação, resultado, duração e versão da aplicação. Isso ajuda a identificar o ocorrido e se o problema começou após uma atualização.

**Exemplo ilustrativo, não coletado de produção:**

```json
{
  "timestamp": "2026-11-28T12:00:00Z",
  "level": "error",
  "operation": "exchange.refresh",
  "status": 503,
  "duration_ms": 1200,
  "release": "demo",
  "trace_id": "exemplo"
}
```

> Como trabalhamos com finanças pessoais, não precisamos enviar descrições de despesas, saldos ou tokens para diagnosticar esse evento. O objetivo é observar a operação com o mínimo de dados necessário.

### Traces

> Um trace relaciona as etapas de uma operação. Cada etapa pode ser representada por um span, com início, fim e contexto. Ao salvar uma transação, poderíamos acompanhar validação, requisição ao Supabase e atualização da interface.

**Exemplo ilustrativo:**

```text
Salvar transação — 850 ms
  ├── Validar dados — 2 ms
  ├── Aguardar requisição ao Supabase — 800 ms
  └── Atualizar interface — 48 ms
```

> Aqui, a espera da requisição concentra o tempo. Isso orienta a investigação, mas não prova sozinho que o banco está lento: a rede também faz parte dessa espera. Para enxergar detalhes internos do serviço, seria necessária instrumentação adicional nesse ambiente.

## 13 Ferramentas aplicadas ao FinTrack — 1 minuto e 30 segundos

| Ferramenta | Papel | Aplicação proposta |
|---|---|---|
| Prometheus | Coletar e consultar métricas em séries temporais | Taxa de erros e latência das operações |
| Grafana | Consultar fontes, criar painéis e alertas | Visualização de falhas de câmbio e tempos de resposta |
| Elastic Stack — ELK | Processar, armazenar, pesquisar e visualizar logs | Investigar erros por operação e versão |
| OpenTelemetry | Instrumentar e exportar sinais | Relacionar etapas de operações e enviar telemetria a um Collector |

> O Prometheus seria utilizado para métricas, como taxas de falha e distribuição dos tempos de resposta.
>
> O Grafana permitiria visualizar essas informações e configurar alertas. Ele consulta fontes de dados; o painel e o armazenamento têm papéis distintos.
>
> No ELK, o Logstash pode processar os logs, o Elasticsearch permite armazenar e pesquisar e o Kibana oferece exploração visual. Poderíamos pesquisar falhas de câmbio que surgiram em uma versão específica.
>
> O OpenTelemetry oferece recursos para instrumentar a aplicação e exportar sinais. Ele não substitui o armazenamento ou o painel. Um Collector pode receber e encaminhar a telemetria para os destinos apropriados.

**Fluxo conceitual proposto:**

```text
FinTrack no navegador
        ↓
Endpoint HTTPS de coleta e OpenTelemetry Collector
        ├── Métricas → Prometheus → Grafana
        ├── Logs → pipeline ELK → Kibana
        └── Traces → backend compatível → visualização
```

> Essa arquitetura exige serviços separados. O GitHub Pages hospeda arquivos estáticos e não executa o Collector ou o Prometheus. O navegador enviaria os sinais a uma infraestrutura preparada para recebê-los; não faríamos scraping diretamente de cada navegador.

Formatos, exportadores, autenticação e compatibilidade dos destinos seriam definidos na implementação. Traces exigiriam um backend compatível, como Tempo ou Jaeger. Ver as [referências técnicas](OBSERVABILIDADE.md).

## 14 Antecipação de falhas e melhoria contínua — 45 segundos

> A telemetria pode mostrar sinais de degradação antes de uma falha completa. Por exemplo, o aumento persistente da latência pode indicar a necessidade de investigar uma dependência antes que ocorram mais timeouts.
>
> Poderíamos experimentar um alerta para taxa de falhas acima de cinco por cento por cinco minutos, com um volume mínimo de tentativas. Esses limites precisariam ser ajustados ao comportamento real da aplicação.
>
> O ciclo de melhoria seria observar um problema, investigar os sinais, corrigir a causa, criar um teste de regressão, publicar e comparar os resultados depois da mudança. Assim, testes e observabilidade se complementam.

Se mencionar p95: é o limite abaixo do qual ficam aproximadamente 95% das durações observadas, não o tempo médio. Alertas ajudam a antecipar problemas, mas não garantem prever todas as falhas.

## 15 Conclusão e artefatos — 30 segundos

**Na tela:** [checklist da entrega](CHECKLIST.md).

> A evolução do FinTrack concentrou-se em tornar as regras verificáveis, documentar cenários e automatizar as verificações antes da publicação.
>
> Entregamos os testes e seu relatório, a documentação dos cenários, uma execução aprovada de CI/CD com publicação no GitHub Pages e a proposta de observabilidade aplicada à solução.
>
> Como aprendizado, destacamos que qualidade envolve verificar o comportamento antes da entrega e compreender o funcionamento durante o uso. Obrigado! Estamos à disposição para perguntas.

## Perguntas prováveis e respostas sugeridas

### Por que usar dados simulados nos testes de câmbio?

> Para que os testes sejam repetíveis e não dependam da rede ou da variação das cotações. Também podemos provocar falhas específicas. A simulação fica no transporte; o adaptador é o código real. A integração completa ainda exige verificações com os serviços reais.

### Os testes são unitários ou de integração?

> Cálculos, validações e conversões são testados como unidades. Também exercitamos o adaptador de câmbio com transporte simulado. Não são testes ponta a ponta com a AwesomeAPI real nem testes completos de navegador.

### O que acontece quando um teste falha?

> O job de testes falha e o deploy dependente não prossegue. Impedir o merge de um pull request exige configurar proteção de branch e checks obrigatórios separadamente; isso não deve ser presumido pela existência do workflow.

### Qual a diferença entre CI e CD neste projeto?

> O CI executa as verificações do código. O CD preparado publica os arquivos no Pages depois da aprovação e quando as condições de branch e evento são atendidas.

### Doze testes garantem que não existem defeitos?

> Não. Eles verificam os cenários definidos. Não demonstram cobertura total, não verificam layout e não comprovam todas as integrações reais. Por isso documentamos cenários manuais e deixamos os limites explícitos.

### Por que separar finance.js de script.js?

> Para testar regras sem iniciar toda a interface e evitar duplicá-las nos testes. Aplicação e suíte usam a mesma implementação.

### As ferramentas de observabilidade já estão funcionando?

> Não. Apresentamos uma proposta contextualizada, como o enunciado permite. As mensagens de erro existentes ainda não equivalem a uma infraestrutura completa de observabilidade.

### Qual a diferença entre monitoramento e observabilidade?

> Monitoramento acompanha condições e indicadores definidos, como disponibilidade e taxa de falhas. Observabilidade amplia a capacidade de investigar o estado do sistema pelos sinais, inclusive quando a causa ainda não é conhecida. A qualidade e a correlação dos sinais são importantes para essa investigação.

### Um trace no navegador mostra a consulta interna ao banco?

> Não automaticamente. Ele pode medir a requisição vista pelo cliente. Para acompanhar etapas internas, precisamos de instrumentação e propagação de contexto no serviço correspondente.

### Hospedagem estática elimina as dependências externas?

> Não. O Pages entrega a interface, mas Supabase, AwesomeAPI e bibliotecas carregadas por CDN continuam sendo dependências. A página pode abrir e ainda apresentar falha em uma funcionalidade.

### Quais seriam os próximos passos?

> Ampliar os testes das operações de transações, concluir os cenários manuais de falha que ainda dependem de simulação e, em uma evolução futura, instrumentar operações importantes com telemetria e medir uma linha de base para alertas.

## Plano alternativo para falhas na demonstração

| Problema | Como continuar |
|---|---|
| Sem internet | Mostrar código e relatório local, identificando a origem da evidência |
| AwesomeAPI indisponível | Mostrar tratamento de falha e o cenário automatizado correspondente |
| Supabase indisponível | Interromper a demonstração de persistência e explicar a dependência |
| Actions ainda executando | Continuar a fala e voltar depois; usar execução anterior do commit correto, se disponível |
| Pages sem deploy validado | Mostrar configuração e declarar pendência do desafio extra |
| Teste falha ao vivo | Ler a divergência; não substituir o resultado atual por uma alegação de aprovação |

## Versão resumida para 10 minutos

Na divisão entre três pessoas, a Pessoa 1 apresenta contexto, arquitetura e cenários em 3 minutos; a Pessoa 2 demonstra testes e CI/CD em 3 minutos; a Pessoa 3 apresenta observabilidade e conclusão em 4 minutos. A tabela abaixo organiza os assuntos dentro desse tempo total.

| Bloco | Tempo | Conteúdo indispensável |
|---|---|---|
| Contexto e arquitetura | 1 minuto | Problema, solução, persistência e câmbio |
| Cenários e testes | 3 minutos | Evolução, três cenários relevantes e execução da suíte |
| CI/CD | 2 minutos | Etapas, execução remota e dependência do deploy |
| Observabilidade | 3 minutos | Métricas, logs, traces, quatro ferramentas e melhoria contínua |
| Conclusão | 1 minuto | Evidências, limites e artefatos |

Reduzir a navegação pela interface e não ler todos os cenários. Preservar os três pilares da observabilidade e as quatro ferramentas exigidas.

## Artefatos para entrega e consulta

- [Documentação da solução](../README.md)
- [Cenários de testes](CENARIOS_TESTES.md)
- [Evidência local](evidencias/testes.txt)
- [Pipeline de CI/CD](CI_CD.md)
- [Observabilidade e referências técnicas](OBSERVABILIDADE.md)
- [Checklist](CHECKLIST.md)
- [Modelo de e-mail](ENTREGA_EMAIL.md)

O e-mail deve incluir o nome do projeto, os nomes completos de todos os integrantes, o link do repositório e os artefatos solicitados. Anexar o material efetivamente utilizado na apresentação.
