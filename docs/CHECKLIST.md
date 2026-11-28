# Checklist da segunda avaliação do FinTrack

## Alterações realizadas e como foram feitas

- [x] Regras financeiras compartilhadas: criado `src/finance.js`, carregado antes de `script.js`, com cálculo de totais, validação, conversão e adaptador de câmbio.
- [x] Testes do código da aplicação: substituída a suíte que só verificava mocks por 12 cenários com `node:test` e `node:assert`.
- [x] Precisão dos totais: soma em centavos e teste de regressão para 0,1 + 0,2 − 0,3.
- [x] Validação: rejeição de valores não finitos, descrição vazia e tipo inválido.
- [x] Resiliência do câmbio: timeout de 10 segundos, validação das três moedas e limpeza do estado antigo quando a atualização falha.
- [x] CI atualizado: sintaxe, testes, relatório persistido como artefato e execução manual.
- [x] CD preparado: configuração do Pages, publicação condicionada aos testes e deploys serializados.
- [x] Cenários documentados: entradas, resultados esperados e roteiro manual em `CENARIOS_TESTES.md`.
- [x] Observabilidade documentada: conceitos, exemplos do FinTrack, ferramentas, arquitetura proposta e melhoria contínua em `OBSERVABILIDADE.md`.
- [x] Material de apoio preparado: roteiro de fala e demonstração em `APRESENTACAO.md`. Não é um arquivo de slides.
- [x] Modelo de e-mail preparado: campos de integrantes, repositório e anexos em `ENTREGA_EMAIL.md`; nenhum envio realizado.
- [x] README preservado e complementado com links e descrição correta dos testes.

## Validação local

- [x] Sintaxe dos dois scripts verificada com `node --check`.
- [x] Suíte executada com Node.js 24.16.0: 12 testes aprovados, zero falhas.
- [x] Relatório bruto salvo em `evidencias/testes.txt`.

## Pendências antes da apresentação e do envio

- [ ] Confirmar repositório: link informado `rth-ur/controle_financeiro`; origin local `wadsonsamuelov/controle_financeiro`.
- [ ] Enviar as alterações para o GitHub e executar o workflow remoto.
- [ ] Configurar Pages com origem GitHub Actions e validar a URL publicada.
- [ ] Guardar link da execução: ____________________.
- [ ] Guardar link da aplicação: ____________________.
- [ ] Executar e registrar CM01–CM08 com dados fictícios.
- [ ] Preencher nomes completos de todos os integrantes e do representante.
- [ ] Ensaiar o roteiro, preparar slides se desejado e anexar o material efetivamente utilizado.
- [ ] Enviar os artefatos por e-mail ao professor.

A infraestrutura de observabilidade não foi instalada porque o enunciado permite apenas a proposta. CI/CD remoto e aplicação hospedada não foram demonstrados nesta execução local.
