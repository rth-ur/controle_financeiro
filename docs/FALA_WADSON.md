# Fala de Wadson Venancio

**Parte:** observabilidade, telemetria e encerramento.  
**Tempo sugerido:** 5 minutos.  
**Próximo integrante:** encerramento do grupo e perguntas.

## 1. Conceito de observabilidade

> Observabilidade é a capacidade de compreender o estado interno de um sistema por meio dos sinais que ele produz.
>
> No FinTrack, se uma transação não for salva ou se a consulta de câmbio estiver lenta, precisamos identificar se a causa está na validação, na rede ou em uma dependência externa. A telemetria é a coleta desses sinais para análise.

> Nesta entrega, apresentamos uma proposta de observabilidade aplicada ao projeto. As ferramentas não foram instaladas, como o enunciado permite.

## 2. Métricas, logs e traces

> Métricas são valores numéricos acompanhados ao longo do tempo. No FinTrack, seriam relevantes a quantidade de tentativas de salvar transações, a taxa de falhas e o tempo de resposta da consulta de câmbio.
>
> Logs registram eventos com contexto. Em um erro, poderíamos registrar horário, operação, resultado, duração e versão da aplicação, sem expor descrições, saldos, tokens ou outros dados financeiros pessoais.
>
> Traces relacionam as etapas de uma operação. Ao salvar uma transação, um trace poderia mostrar a validação, a requisição ao Supabase e a atualização da interface.

```text
Salvar transação
  ├─ Validar dados
  ├─ Enviar requisição ao Supabase
  └─ Atualizar interface
```

> Se a maior parte do tempo estiver na requisição, isso orienta a investigação. Ainda seria necessário verificar se a causa é banco, rede ou serviço externo.

## 3. Ferramentas propostas

> O OpenTelemetry poderia instrumentar a aplicação e exportar métricas, logs e traces. Ele não é o painel nem o armazenamento: ele fornece a padronização para coletar e enviar os sinais.
>
> O Prometheus poderia coletar e consultar métricas, como taxa de erro e latência. O Grafana poderia exibir essas métricas em painéis e gerar alertas.
>
> Para logs, o Elastic Stack — Elasticsearch, Logstash e Kibana — permitiria processar, armazenar, pesquisar e visualizar eventos de erro.

```text
FinTrack no navegador
        ↓
OpenTelemetry Collector
  ├─ Métricas → Prometheus → Grafana
  ├─ Logs → Elastic Stack → Kibana
  └─ Traces → backend compatível, como Tempo ou Jaeger
```

> Como o GitHub Pages hospeda arquivos estáticos, essa infraestrutura de telemetria precisaria estar em serviços separados e receber os sinais por HTTPS.

## 4. Antecipação de falhas e melhoria contínua

> A telemetria ajuda a identificar degradação antes de uma falha completa. Por exemplo, um aumento persistente da latência de câmbio pode indicar a necessidade de investigar a dependência antes que os usuários encontrem timeouts.
>
> O ciclo de melhoria contínua seria: observar um problema, investigar métricas, logs e traces, corrigir a causa, criar um teste de regressão, publicar e medir novamente. Assim, testes e observabilidade se complementam.

## 5. Conclusão

> Como resultado, entregamos uma aplicação com regras testáveis, cenários de testes documentados, pipeline de CI/CD aprovado com publicação no GitHub Pages e uma proposta de observabilidade adequada ao contexto de uma aplicação financeira.
>
> Também reconhecemos os limites atuais: ainda podemos ampliar testes de operações completas e implementar a infraestrutura de telemetria em uma evolução futura.
>
> Obrigado! Agora ficamos à disposição para perguntas.

## Próximo passo

**Não há outro apresentador. O grupo inteiro responde às perguntas:** Wendel sobre solução e cenários, Arthur sobre testes e CI/CD, e Wadson sobre observabilidade.
