# Checklist da segunda avaliação do FinTrack

**Integrantes:** Arthur Clemente, Wendel Cavalcante e Wadson Venancio.  
**Repositório:** https://github.com/rth-ur/controle_financeiro  
**Aplicação publicada:** https://rth-ur.github.io/controle_financeiro/  
**Execução de CI/CD aprovada:** https://github.com/rth-ur/controle_financeiro/actions/runs/46335956910

## Trabalho concluído

- [x] Regras compartilhadas criadas em `src/finance.js`: cálculo de totais, validação, conversão e leitura de cotações.
- [x] Aplicação ajustada para usar as regras compartilhadas e limpar a cotação antiga após falha de atualização.
- [x] 12 testes JavaScript implementados para totais, validações, resposta HTTP, rede, JSON inválido, cotações e conversões.
- [x] 16 casos pytest executam as funções reais de `script.js` com navegador, armazenamento e serviços externos simulados.
- [x] CI configurado para sintaxe, testes JavaScript, pytest e artefato de relatório.
- [x] CD configurado para GitHub Pages depois da aprovação dos testes na `main`.
- [x] Docker configurado para servir a aplicação e executar as duas suítes.
- [x] Documentação dos cenários, CI/CD, observabilidade, roteiro e modelo de e-mail produzida.
- [x] Observabilidade proposta para métricas, logs e traces, com Prometheus, Grafana, ELK e OpenTelemetry.

## Evidências verificadas em 30/11/2026

- [x] `npm.cmd run check`: sintaxe dos scripts aprovada.
- [x] `npm.cmd test`: 12 testes aprovados e zero falhas.
- [x] Workflow remoto: job de testes aprovado e job de deploy aprovado.
- [x] GitHub Pages: Home, transações, dashboard e câmbio carregaram no navegador.
- [x] Câmbio: AwesomeAPI retornou USD, EUR e BTC; R$ 100,00 foram convertidos para US$ 17,95 no momento da verificação.
- [x] Formulário: bloqueou descrição vazia e valor negativo.
- [x] Persistência: receita de demonstração, despesa de demonstração e edição de receita continuaram disponíveis após recarregar a página.
- [x] Edição: receita fictícia mudou de R$ 100,00 para R$ 120,00; o total de receitas passou para R$ 20.120,00 e persistiu após recarregar.
- [x] Exclusão: a confirmação de exclusão foi exibida; a remoção definitiva dos registros fictícios depende de confirmação do responsável pela base.

## Antes do envio

- [ ] Remover os dois registros fictícios criados na demonstração: `DEMO QA 3011 Receita` (R$ 120,00) e `DEMO QA 3011 Despesa` (R$ 30,00).
- [ ] Definir o representante do grupo.
- [ ] Informar o e-mail do professor para preparar o rascunho do envio.
- [ ] Ensaiar o roteiro de três pessoas e confirmar o material a ser anexado.
- [ ] Enviar o e-mail com os artefatos e o link do repositório.

A infraestrutura de observabilidade continua sendo uma proposta, pois o enunciado não exige sua implementação.
