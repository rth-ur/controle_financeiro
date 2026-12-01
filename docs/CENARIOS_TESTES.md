# Cenários de testes do FinTrack

Avaliação de Engenharia de Software de 02/12/2026. A suíte executa as funções de `src/finance.js`, também utilizadas por `src/script.js` no navegador. Usa `node:test` e `node:assert`, sem instalação de dependências.

## Execução e evidências

Execute `npm test` e `npm run check`. No PowerShell com bloqueio de scripts, use `npm.cmd test` e `npm.cmd run check`. Alternativa direta: `node --test tests/api.tests.js`.

A evidência local está em `docs/evidencias/testes.txt`. O CI gera o artefato `resultados-testes`. A suíte contém testes unitários e testes do adaptador de câmbio com transporte simulado; não faz requisições reais à AwesomeAPI nem ao Supabase. O caso de timeout simula a rejeição do transporte, sem esperar dez segundos.

## Cenários automatizados

Pré-condição comum: Node.js 24, checkout do projeto e execução da suíte. Cada CT corresponde ao teste de mesmo identificador em `tests/api.tests.js`.

| ID | Entrada e ação | Resultado esperado |
|---|---|---|
| CT01 | Calcular lista vazia; depois receita 100 e despesa 150 | Totais zerados; depois saldo −50 |
| CT02 | Somar receitas `"0.1"` e 0,2 e despesa 0,3 | Receita 0,30, despesa 0,30 e saldo zero |
| CT03 | Validar receita de 100 com descrição Salário | Nenhum erro de validação |
| CT04 | Validar descrição em branco e tipo desconhecido | Erros nos dois campos |
| CT05 | Validar zero, negativo, NaN e infinitos | Rejeição de todos os valores |
| CT06 | Executar adaptador com resposta simulada válida | URL correta, sinal de timeout e cotações numéricas de três moedas |
| CT07 | Retornar HTTP 503 | Erro HTTP propagado |
| CT08 | Simular rejeições por rede e timeout | Erros propagados para tratamento pela interface |
| CT09 | Simular falha ao interpretar JSON | Erro de sintaxe propagado |
| CT10 | Omitir moedas; retornar valores vazios, nulos, texto, infinitos, zero ou negativos | Cotação rejeitada |
| CT11 | Converter USD→BRL, BRL→USD, USD→EUR e USD→USD | Respectivamente 50, 10, 10 e 10 para os dados da suíte |
| CT12 | Converter valor inválido ou moeda ausente | Erro, sem resultado numérico enganoso |

## Cenários manuais para demonstração

Validação realizada em **30/11/2026** na aplicação publicada em `https://rth-ur.github.io/controle_financeiro/`, após o deploy do commit `52bf5d6a974cc6d4579002993f5c76a2564d42eb`. Foram usados os registros fictícios identificados por `DEMO QA 3011`; removê-los antes da apresentação.

| ID | Pré-condição | Passos | Resultado esperado |
|---|---|---|---|
| CM01 | Supabase acessível | Cadastrar receita 100 e despesa 30; recarregar | Registros persistem; saldo aumenta 70 em relação ao inicial |
| CM02 | Receita CM01 disponível | Editar receita de 100 para 120; recarregar | Valor atualizado; saldo aumenta 20 |
| CM03 | Despesa CM01 disponível | Cancelar exclusão; depois confirmar; recarregar | Cancelamento preserva; confirmação remove e aumenta saldo 30 |
| CM04 | Formulário aberto | Enviar campos vazios; depois valor zero e negativo | Mensagens de validação; nenhum registro criado |
| CM05 | Transações carregadas | Bloquear requisições ao Supabase no DevTools e tentar salvar | Mensagem de erro; não anunciar sucesso nem acrescentar transação local |
| CM06 | Página Câmbio aberta | Atualizar com rede; bloquear AwesomeAPI e atualizar novamente | Falha visível, botão reabilitado, tabela e conversão antigas indisponíveis |
| CM07 | Aplicação aberta | Criar meta/evento, mudar tema, recarregar | Persistência local dessas preferências e registros |
| CM08 | Deploy concluído | Abrir URL do job deploy; navegar e acessar câmbio | HTML, CSS, scripts e funcionalidades carregam |

| ID | Resultado | Evidência |
|---|---|---|
| CM01 | Aprovado | Receita de R$ 100,00 e despesa de R$ 30,00 foram cadastradas e continuaram disponíveis após recarregar. |
| CM02 | Aprovado | Receita fictícia editada de R$ 100,00 para R$ 120,00; total de receitas passou a R$ 20.120,00 e persistiu após recarregar. |
| CM03 | Parcial | Confirmação de exclusão exibida para a despesa fictícia; a exclusão definitiva está pendente para evitar apagar dados sem autorização final. |
| CM04 | Aprovado | Descrição vazia e valor negativo foram rejeitados com mensagens na interface. |
| CM05 | Pendente | Falha do Supabase não foi simulada no ambiente publicado. |
| CM06 | Parcial | Cotações e conversão carregaram corretamente; falha da AwesomeAPI não foi simulada no ambiente publicado. |
| CM07 | Pendente | Metas, eventos e preferências ainda precisam de uma execução manual registrada. |
| CM08 | Aprovado | Site publicado acessado; navegação, transações e câmbio carregaram. Captura: `evidencias/site-cambio.png`. |

## Contribuição para a qualidade

Os testes tornam reproduzíveis as verificações de saldo e conversão, detectam regressões e bloqueiam o deploy quando falham. O uso de centavos evita o resíduo de ponto flutuante no cenário 0,1 + 0,2 − 0,3. A validação de respostas evita exibir NaN ou aceitar cotações inexistentes. Transporte simulado permite testar falhas de forma determinística.

Limites: os testes não comprovam disponibilidade dos serviços externos, permissões do banco, layout ou jornada completa no navegador. Os cenários manuais complementam essas verificações. Não há percentual de cobertura declarado.
