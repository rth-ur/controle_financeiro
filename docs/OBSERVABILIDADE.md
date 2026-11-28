# Observabilidade no FinTrack

## Conceito e importância

Observabilidade permite compreender o estado interno de um sistema a partir dos sinais que ele produz. No FinTrack, ajuda a distinguir falha de conexão, erro do serviço de câmbio e problema ao salvar uma transação. Testes verificam comportamentos em condições controladas; telemetria mostra o que acontece durante o uso. [Referência conceitual do OpenTelemetry](https://opentelemetry.io/docs/concepts/observability-primer/).

O estado atual inclui mensagens de erro no console e na interface. A arquitetura abaixo é uma **proposta**, sem instalação de Prometheus, Grafana, ELK ou OpenTelemetry nesta entrega, conforme a implementação opcional no enunciado.

## Métricas, logs e traces propostos

| Sinal | Exemplo no FinTrack | Pergunta respondida |
|---|---|---|
| Métrica | Contador de tentativas e falhas de salvar transação | Qual proporção de operações falha? |
| Métrica | Histograma da duração de atualização do câmbio | A latência p95 está aumentando? |
| Métrica | Contador de respostas inválidas e timeouts | A dependência externa está degradando? |
| Log | Evento estruturado com horário, operação, resultado, duração e versão | O que ocorreu e em qual versão? |
| Trace | Operação salvar → validação → chamada Supabase → atualização da tela | Em qual etapa o usuário esperou mais? |

Exemplo ilustrativo de log, não coletado de produção:

```json
{"timestamp":"2026-11-28T12:00:00Z","level":"error","operation":"exchange.refresh","status":503,"duration_ms":1200,"release":"demo","trace_id":"exemplo"}
```

Não registrar descrições de despesas, saldos, valores pessoais, tokens ou respostas completas do banco. Usar rótulos de baixa cardinalidade, como operação e resultado, sem IDs de usuários nas métricas.

Exemplo ilustrativo de trace: `transaction.save` (850 ms), com spans `validate` (2 ms), `supabase.request` (800 ms) e `render` (48 ms). Isso sugere investigar a espera da requisição. Instrumentar o navegador não dá visibilidade automática aos detalhes internos do Supabase ou da AwesomeAPI; spans do servidor exigem suporte e propagação de contexto nessas dependências.

## Ferramentas e arquitetura proposta

- **OpenTelemetry:** instrumentar operações e exportar sinais por meio de um Collector. É um conjunto de padrões e componentes de instrumentação, não um banco de armazenamento. [Documentação](https://opentelemetry.io/docs/concepts/observability-primer/).
- **Prometheus:** coletar e consultar séries temporais de métricas expostas por um serviço/Collector, incluindo taxa de erros e latência. [Visão geral](https://prometheus.io/docs/introduction/overview/).
- **Grafana:** construir painéis e alertas sobre as fontes de dados; comparar latência e falhas antes e depois de uma versão. [Documentação](https://grafana.com/docs/grafana/latest/introduction/).
- **Elastic Stack (ELK):** Logstash para processar logs, Elasticsearch para armazenar e pesquisar e Kibana para exploração visual. Exemplo: filtrar erros de atualização de câmbio por versão. [Visão geral](https://www.elastic.co/elastic-stack).

Fluxo proposto: navegador → endpoint HTTPS de coleta → OpenTelemetry Collector → armazenamento de métricas/logs/traces → painéis. Para traces, seria necessário um backend compatível, como Tempo ou Jaeger. O GitHub Pages hospeda arquivos estáticos: não executa o Collector nem um endpoint `/metrics`. Esses componentes precisariam de hospedagem separada. Não se deve tentar fazer o Prometheus coletar diretamente métricas de cada navegador.

## Telemetria e melhoria contínua

Proposta inicial de alerta: taxa de falhas acima de 5% por 5 minutos, com no mínimo 20 tentativas; p95 de latência acima de 2 segundos por 10 minutos. São valores para experimentar e calibrar com uma linha de base, não resultados medidos.

O crescimento gradual da latência pode indicar degradação antes de uma indisponibilidade completa. Após um alerta, correlacionar métricas, logs e traces, identificar a etapa problemática, corrigir e criar um teste de regressão. Comparar a telemetria após o deploy para verificar se a mudança melhorou a experiência. Os sinais apoiam a antecipação de falhas, sem garanti-la.
