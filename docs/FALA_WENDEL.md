# Fala de Wendel Cavalcante

**Parte:** abertura, solução, arquitetura e cenários de testes.  
**Tempo sugerido:** 6 minutos e 30 segundos.  
**Próximo integrante:** Arthur Clemente.

## Antes de começar

Deixe aberta a aplicação publicada e, se possível, a página de transações. Não crie novos dados durante a fala: use os registros de demonstração já preparados ou apenas apresente as telas.

## 1. Abertura

> Bom dia! Nós somos Arthur Clemente, Wendel Cavalcante e Wadson Venancio. Vamos apresentar o FinTrack, uma aplicação web de controle financeiro pessoal desenvolvida na disciplina de Engenharia de Software.
>
> Vamos contextualizar a solução e, em seguida, apresentar a evolução do trabalho com foco nos testes, na integração contínua, na publicação e nos conceitos de observabilidade.

## 2. Problema e solução

> O problema que buscamos atender é a dificuldade de acompanhar receitas, despesas e compromissos financeiros em um só lugar. Quando as informações ficam dispersas, torna-se mais difícil entender o saldo disponível e acompanhar objetivos.
>
> O FinTrack reúne essas informações em uma interface web. O usuário pode registrar movimentações, consultar indicadores no dashboard, organizar metas e eventos financeiros e acompanhar cotações de moedas.

## 3. Demonstração breve das funcionalidades

> A funcionalidade principal é o gerenciamento de transações. As receitas e despesas registradas atualizam os totais e o saldo mostrado no sistema.
>
> O dashboard exibe indicadores e gráficos. Também temos metas financeiras, calendário de eventos e consulta de câmbio usando uma API externa.

**Ação na tela:** mostrar rapidamente Transações, Dashboard, Metas, Calendário e Câmbio.

> Em uma demonstração simples, uma receita de cem reais e uma despesa de trinta reais alteram o saldo em setenta reais. Esse tipo de regra precisa ser protegido por testes para evitar regressões.

## 4. Arquitetura e tecnologias

> O FinTrack é uma aplicação de página única construída com HTML, CSS e JavaScript. A interface e as operações ficam em `script.js`, enquanto regras financeiras reutilizáveis, como cálculo de totais, validação e câmbio, foram separadas em `finance.js`.
>
> As transações são persistidas no Supabase. Metas, eventos e preferências ficam no localStorage do navegador. Para gráficos usamos Chart.js, e as cotações vêm da AwesomeAPI.
>
> O GitHub Pages hospeda os arquivos estáticos da interface. O banco de dados e a API de câmbio continuam sendo serviços externos.

```text
Navegador → HTML/CSS/JavaScript
           ├─ Supabase: transações
           ├─ localStorage: metas e eventos
           └─ AwesomeAPI: cotações

GitHub Actions → testes aprovados → GitHub Pages
```

## 5. Evolução voltada à qualidade

> Para tornar as regras verificáveis, separamos a lógica financeira em `finance.js`. Assim, a aplicação e os testes executam a mesma implementação.
>
> Também tratamos valores financeiros em centavos no cálculo dos totais, validamos entradas inválidas e validamos as respostas de câmbio. A consulta de cotações tem limite de tempo para evitar espera indefinida.

## 6. Cenários de testes

> Um cenário de teste descreve a situação, a ação e o resultado esperado. Criamos doze cenários automatizados que cobrem cálculo de totais, validação de transações, respostas de câmbio e conversões entre moedas.
>
> Por exemplo: uma receita de cem reais e uma despesa de cento e cinquenta devem produzir saldo negativo de cinquenta reais. Também verificamos falha HTTP 503, resposta inválida da API e conversão entre moedas.
>
> Além disso, documentamos cenários manuais para validar a interface completa. Os cenários CM01, CM02, CM04, CM06 e CM08 foram executados; os cenários de falha que exigem simulação permanecem identificados como pendentes.

**Ação na tela:** abrir [CENARIOS_TESTES.md](CENARIOS_TESTES.md) e mostrar a tabela de cenários.

## Transição para Arthur

> Agora que apresentamos os cenários definidos, o Arthur Clemente vai demonstrar a execução dos testes, explicar os resultados e mostrar como essas verificações foram integradas ao pipeline de CI/CD.

**Próximo a falar: Arthur Clemente.**
