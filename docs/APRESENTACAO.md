# FinTrack na segunda avaliação de Engenharia de Software

Para falas completas, divisão entre integrantes, demonstrações e perguntas prováveis, consulte o [roteiro completo de apresentação](ROTEIRO_COMPLETO.md). Este arquivo mantém a versão breve de apoio.

Apresentação de 02/12/2026. Material de apoio organizado para uma fala de aproximadamente 10 minutos, ajustável ao tempo permitido pelo professor. Integrantes: Arthur Clemente, Wendel Cavalcante e Wadson Venancio.

## 1 Contexto da solução — 1 minuto

O FinTrack centraliza receitas, despesas, metas e eventos financeiros. A interface usa HTML, CSS e JavaScript; transações ficam no Supabase, metas e eventos em localStorage, e cotações vêm da AwesomeAPI. Mostrar rapidamente a tela de transações e o dashboard.

## 2 Evolução dos testes — 2 minutos

Antes, a suíte verificava dados fixos sem chamar o código da aplicação. Agora, navegador e testes usam `src/finance.js`. Mostrar CT02, CT07 e CT10: precisão em centavos, HTTP 503 e resposta inválida. Explicar que mocks representam a dependência externa, enquanto o adaptador e as regras executados são os reais. Mostrar a tabela de cenários e executar `npm test`. Relacionar a qualidade à prevenção de regressões e à validação de falhas.

## 3 Pipeline de CI — 2 minutos

Abrir o YAML: checkout → Node 24 → sintaxe → testes → relatório. Explicar os gatilhos de push, PR e execução manual. Abrir a [execução aprovada do GitHub Actions](https://github.com/rth-ur/controle_financeiro/actions/runs/46335956910), mostrando o commit e o artefato. Explicar que código de saída diferente de zero reprova o job. Não apresentar o relatório local como execução remota.

## 4 Observabilidade — 3 minutos

Observabilidade ajuda a explicar o comportamento durante o uso. Métricas mostram volume, erros e latência; logs registram eventos com contexto; traces relacionam as etapas de uma operação. Usar o exemplo salvar transação: validação → Supabase → renderização. Um span lento na requisição direciona a investigação.

Apresentar os papéis: OpenTelemetry instrumenta e exporta, Prometheus trabalha com métricas, Grafana oferece painéis e alertas e ELK processa e pesquisa logs. Mostrar o exemplo de log de `OBSERVABILIDADE.md`. Explicar a necessidade de Collector separado do GitHub Pages e a exclusão de dados financeiros pessoais da telemetria.

Usar o exemplo de latência crescente para explicar antecipação de falhas. Encerrar o tópico com o ciclo medir → investigar → corrigir → testar → publicar → medir novamente. Dizer explicitamente que essa arquitetura é proposta, não instalada.

## 5 Desafio de CD — 1 minuto

Mostrar `needs: test` e a restrição à `main`. Abrir a [aplicação publicada](https://rth-ur.github.io/controle_financeiro/) produzida pelo job e demonstrar a aplicação. A configuração do YAML e essa publicação comprovam o desafio extra.

## 6 Fechamento — 1 minuto

Retomar as entregas: regras testáveis, cenários documentados, pipeline com evidências e proposta de observabilidade. Apontar limites: suíte sem serviços reais, cenários de navegador ainda exigem execução e publicação depende do repositório de destino.

## Preparação da demonstração

Deixar abertos o aplicativo, terminal, documentação de cenários, workflow e execução remota. Usar dados fictícios. Guardar o relatório local como alternativa caso haja falha de internet; ele comprova somente os testes locais. As URLs da execução aprovada e da aplicação hospedada já estão registradas neste material.
