# Fala de Arthur Clemente

**Parte:** execução dos testes, qualidade, CI e CD.  
**Tempo sugerido:** 6 minutos e 30 segundos.  
**Próximo integrante:** Wadson Venancio.

## Antes de começar

Deixe abertos o terminal na raiz do projeto, `.github/workflows/ci.yml`, a execução aprovada no GitHub Actions e a aplicação publicada.

**Links para demonstrar:**

- [Execução aprovada do CI/CD](https://github.com/rth-ur/controle_financeiro/actions/runs/46335956910)
- [Aplicação publicada](https://rth-ur.github.io/controle_financeiro/)

## 1. Execução dos testes

> A suíte automatizada possui doze testes JavaScript. Primeiro, verificamos a sintaxe dos arquivos; depois, executamos os testes de comportamento.

**Ação no terminal:**

```powershell
npm.cmd run check
npm.cmd test
```

> A validação de sintaxe encontra erros de escrita no código. Os testes verificam resultados esperados, como totais, validações, conversões e falhas controladas da API de câmbio.
>
> Na execução registrada, os doze testes foram aprovados sem falhas. Os testes usam dados simulados apenas para a dependência externa de rede; as regras e o adaptador executados são os mesmos usados pela aplicação.

## 2. Contribuição para a qualidade

> Os testes ajudam a detectar regressões antes da publicação. Se uma regra mudar e produzir um resultado diferente do esperado, a asserção falha e o pipeline é interrompido.
>
> Eles não garantem ausência total de defeitos. A suíte não substitui testes completos de interface, Supabase real ou disponibilidade da AwesomeAPI. Por isso, combinamos testes automatizados e cenários manuais.

## 3. Integração contínua

> Integração contínua é a prática de integrar alterações e validá-las automaticamente. No FinTrack, o workflow é acionado em push e pull request para a branch `main`, além de permitir execução manual.
>
> O primeiro job obtém o código, prepara o Node.js 24, verifica a sintaxe, executa os testes e salva o relatório como artefato. O job de publicação depende do sucesso dos testes.

**Ação na tela:** abrir `.github/workflows/ci.yml`.

```text
Checkout → Node.js → Sintaxe → Testes → Artefato de resultados
                                      ↓
                              Deploy no GitHub Pages
```

> O ponto importante é a dependência `needs: test`: se os testes falharem, o deploy não continua. Assim, a publicação depende de uma verificação automática de qualidade.

## 4. Demonstração do pipeline e do deploy

**Ação na tela:** abrir a execução aprovada no GitHub Actions, mostrar os jobs de testes e deploy como concluídos e, se houver tempo, abrir o artefato de resultados.

> Esta é uma execução real aprovada do pipeline. Ela mostra a validação e os testes concluídos, seguidos do deploy.
>
> A etapa de CD publica os arquivos estáticos da pasta `src` no GitHub Pages. Pull requests executam as verificações, mas não publicam a aplicação. A publicação acontece a partir da `main`, após a aprovação dos testes.

**Ação na tela:** abrir a aplicação hospedada e mostrar a página inicial ou uma funcionalidade simples.

> Esta é a aplicação hospedada pela esteira. Portanto, temos a evidência da integração contínua, do deploy automatizado e da aplicação disponível para acesso.

## Transição para Wadson

> Depois de testar e publicar, também precisamos entender o comportamento da aplicação durante o uso. O Wadson Venancio vai apresentar os conceitos de observabilidade, telemetria e as ferramentas que poderiam ser aplicadas ao FinTrack.

**Próximo a falar: Wadson Venancio.**
