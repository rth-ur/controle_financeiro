# Pendências finais • FinTrack

Em 13/12/2026, a entrega ainda depende dos itens abaixo. Os números correspondem à [auditoria](AUDITORIA_FINAL.md). Gravidade considera risco de entrega e impacto funcional. Nenhuma falha crítica foi observada nos fluxos exercitados.

## Obrigações acadêmicas

| Gravidade | Item | Evidência de conclusão necessária |
|---|---|---|
| Alto | 01 • BRD | Exportar BRD.md em PDF com tabelas e FP01 legíveis. Identificar o diagnóstico inicial como histórico. Conferir que o PDF abre fora do editor. |
| Alto | 04–05 • Cronograma e equipe | Completar PLANEJAMENTO.md com janelas de execução e distribuição efetiva confirmada pelo grupo. Relacionar entregas a commits ou registros verificáveis. Distinguir reconstrução posterior de planejamento original. Se o trabalho foi individual, registrar isso somente com confirmação. |
| Alto | 22 • Evidências | Montar o documento com cabeçalho, rodapé, página, legendas, contexto, resultados, planejamento e execução. Incorporar imagens do índice com tamanho legível. Atualizar figuras da interface alterada se usadas. |
| Alto | 21 • GitHub | Confirmar titularidade e acesso do professor à revisão selecionada. Comparar SHA e arquivos publicados com a versão final. O pacote local ainda não integra o commit remoto. |
| Alto | 23 • Demonstração | Ensaiar com dados sintéticos e realizar a apresentação em sala. Verificar portas, imagens e credenciais locais antes. |
| Médio | 17 • Arquitetura | Explicar a dependência direta entre FinanceService e infraestrutura. Para inverter a dependência seria necessário definir contratos de repositório e transação e alterar a composição da aplicação. Avaliar essa mudança antes de implementar. O professor não exige uma interface específica. |
| Médio | 19 • Clean Code | Priorizar separação gradual da lógica de calendário, dashboard e persistência em src/script.js, com testes de regressão visual. O professor não fixa limite de linhas. |

## Riscos e melhorias opcionais

- **Alto para a confiança na demonstração** — investigar a falha do navegador em E12. Obter o primeiro erro do job e reproduzir com as dependências do workflow. A limpeza antecipada durante esta auditoria é um evento local separado. CI verde e deploy público não constam dos mínimos.
- **Médio** — ensaiar com internet indisponível. AwesomeAPI alimenta o câmbio. O build inicial depende do acesso às imagens e pacotes. Cotações simuladas nos testes não garantem disponibilidade externa.
- **Médio** — completar teste visual de edição e exclusão de metas e eventos, conferir nomes e verbos esperados no OpenAPI e medir RNFs de desempenho. O percentual de finance.js não representa o backend. Restauração de backup não foi exercitada.
- **Baixo** — acompanhar o aviso de depreciação do TestClient em ambiente separado. Não atualizar bibliotecas às vésperas da apresentação sem repetir as suítes.
- **Baixo** — manter documentação histórica identificada como tal. A proposta antiga de classes inclui CreateTransaction e UnitOfWork, ausentes na implementação. Usar os desenhos da auditoria. Não prometer edição de perfil, autenticação em dois fatores, alertas ou CRUD de categorias.
