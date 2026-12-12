# Planejamento proposto — FinTrack

Data: 12/12/2026. Calendário relativo, sem datas de início/fim contratadas. Estimativas de esforço, não trabalho realizado. Equipe, disponibilidade semanal, prazo acadêmico e nomes ainda precisam ser confirmados. Papéis podem ser acumulados pela mesma pessoa; não representam divisão já acordada.

## Atividades e dependências

| ID | Atividade / entrega | Dependências | Esforço estimado | Responsável proposto | Estado |
|---|---|---|---|---|---|
| A00 | Auditoria e sete documentos desta etapa | Requisitos locais | Não estimado retroativamente | Assistente nesta sessão; revisão pelo usuário | Produzidos; revisão pendente |
| A01 | Confirmar escopo, regras, equipe e prazo; BRD/ERS | A00 e autorização | 8–12 h | Análise/documentação, pessoa a confirmar | Proposto |
| A02 | Contratos, modelo e quatro diagramas | A01 | 6–10 h | Arquitetura/backend, pessoa a confirmar | Proposto |
| A03 | Ambiente, backend modular, Compose e baseline completo | A02 | 6–10 h | Infra/backend, pessoa a confirmar | Proposto |
| A04 | ORM, migrações, constraints, seed e isolamento de testes | A03 | 6–10 h | Backend/dados, pessoa a confirmar | Proposto |
| A05 | Usuários, autenticação, autorização e testes de segurança | A04 | 10–16 h | Backend/segurança, pessoa a confirmar | Proposto |
| A06 | Três CRUDs, agregados, erros e Swagger | A05 | 12–20 h | Backend, pessoa a confirmar | Proposto |
| A07 | Login/UI, cliente HTTP, migração de adaptadores e XSS | A06 | 12–20 h | Frontend, pessoa a confirmar | Proposto |
| A08 | Importação local, compatibilidade e correções financeiras | A07; dados autorizados se reais | 6–12 h | Dados/frontend, pessoa a confirmar | Proposto |
| A09 | Integração PostgreSQL, E2E, regressão e falhas | A08; testes incrementais desde A04 | 10–16 h | QA/backend/frontend, pessoas a confirmar | Proposto |
| A10 | CI, imagens, reprodução e contingência offline | A09 | 6–10 h | Infra/QA, pessoa a confirmar | Proposto |
| A11 | README, BRD PDF, documentos finais e evidências profissionais | A10; documentação mantida desde A01 | 8–12 h | Documentação/QA, pessoas a confirmar | Proposto |
| A12 | Ensaio, revisão de aceites e entrega | A11 | 4–6 h | Equipe/apresentação, pessoas a confirmar | Proposto |

Total estimado de A01–A12: **104–174 horas-pessoa**. Reserva sugerida de 20%: aproximadamente **125–209 horas-pessoa** no total. Reserva não é esforço já gasto. Estimativa inclui implementação incremental de testes; A09 consolida integração e regressão. Ajustar após confirmar experiência e escopo; não transformar horas-pessoa diretamente em dias corridos sem capacidade definida.

## Cronograma relativo por marcos

| Janela relativa | Atividades | Marco e condição de conclusão |
|---|---|---|
| Ciclo 1 | A01–A02 | M1: documentos e contratos revisados |
| Ciclo 2 | A03–A05 | M2: banco reproduzível e autenticação/isolamento testados |
| Ciclo 3 | A06–A07 | M3: três CRUDs operados no frontend preservado |
| Ciclo 4 | A08–A10 | M4: dados, regressão, CI e Compose validados |
| Ciclo 5 | A11–A12 | M5: documentação final e ensaio concluídos |

“Ciclo” não significa semana nem reunião realizada. A sequência é uma proposta de cronograma; durações de calendário serão definidas com a capacidade confirmada. Caminho principal: A01 → A02 → A03 → A04 → A05 → A06 → A07 → A08 → A09 → A10 → A11 → A12. A revisão documental pode acompanhar os demais trabalhos, mas evidências finais dependem de execução real.

## Divisão e acompanhamento a confirmar

- Análise/documentação: BRD, ERS, matriz, registros e exportações finais.
- Backend/dados: domínio, ORM, migrações, autenticação, CRUDs e importação.
- Frontend: integração HTTP, sessão, estados de erro, renderização segura e preservação visual.
- Infra/QA: ambiente, Compose, CI, testes integrados, regressão e ensaio.
- Revisão/aceite: usuário/equipe confirmada; avaliação acadêmica cabe ao professor.

Registrar para cada atividade: pessoa confirmada, início/fim reais, esforço real se medido, estado, impedimentos, IDs de requisitos e links para commit/teste/documento. Não preencher nomes com base apenas nos autores do README. Não inventar reuniões, contribuições, prints ou datas passadas.

## Critérios de controle

Não iniciar código sem autorização. Não encerrar M2 sem testes de acesso cruzado. Não encerrar M3 sem reload e persistência. Não encerrar M4 com suítes bloqueadas tratadas como aprovadas. Não encerrar M5 com links quebrados, screenshots fictícios ou funcionalidades simuladas apresentadas como reais.

Se o prazo confirmado for insuficiente, preservar P0: BRD/ERS, login seguro, CRUD das três entidades, ORM/PostgreSQL Docker, Swagger, erros, testes e evidências. Reduzir apenas melhorias opcionais e explicitar escopo, sem remover funções existentes para abreviar a entrega.

## Revis?o ap?s especifica??o de neg?cio e software

BRD.md, ERS_SRS.md, REGRAS_NEGOCIO.md e RASTREABILIDADE.md foram produzidos nesta etapa documental. A01 avan?ou para minuta, sem aceite formal e sem aferi??o de esfor?o. A02 continua pendente: os fluxos e desenhos preliminares n?o substituem os quatro diagramas finais. O total 104?174 h ? a estimativa original do escopo completo; n?o ? estimativa de esfor?o restante. Reestimar ap?s revis?o de A01 e confirma??o da equipe.

| Atividade | Refinamento necess?rio pela ERS | Sa?da adicional obrigat?ria |
|---|---|---|
| A01 | Revisar cat?logo fixo, limites de campos, senha/sess?o e RN01?RN20 | Decis?es confirmadas; nenhuma aprova??o presumida |
| A02 | Contratos de cat?logo, resumo por m?s e erros; diagramas dos quatro objetos | Correspond?ncia com RF01?RF18 |
| A03 | Resolver impedimentos Python/Docker da auditoria; baseline legado | Resultado real e ambiente documentado |
| A04 | NUMERIC/DATE, UUID, ownership, constraints e unidade de trabalho | TA11/TA14; precis?o de agregados independente de pagina??o |
| A05 | Expira??o/revoga??o e rate limit com contadores persistidos | TA01?TA04/TA16; pol?tica revisada antes de codificar |
| A06 | Cat?logos somente leitura, CRUDs e seis meses de hist?rico real | TA05?TA10/TA17; sem novo CRUD de categorias |
| A07 | Login real, DOM seguro, estados de erro e acessibilidade | TA12/TA13/TA19; preservar recursos existentes |
| A08 | Definir formato de importa??o e autoriza??o de origem; corrigir c?lculos legados | TA18 e reconcilia??o expl?cita |
| A09 | Automatizar aceites de seguran?a/dados e executar TA24 | M?quina de medi??o confirmada; metas n?o apresentadas como medidas |
| A10 | Assets offline, CI com PostgreSQL e recupera??o de backup | TA15/TA20/TA22 |
| A11 | Exportar BRD em PDF e preparar DOCX/PDF posteriores; revisar documentos finais | TA23; cabe?alho/rodap?, diagramas e evid?ncias reais |
| A12 | Confirmar divis?o e agenda final; ensaiar demo | TA23 e todos os aceites obrigat?rios aprovados |

Os refinamentos detalham o escopo estimado; n?o constituem promessa de absor??o sem custo. Rate limit persistido, acessibilidade e importa??o precisam ser considerados na reestimativa. Categorias personalizadas, refresh token, notifica??es e recorr?ncia autom?tica s?o mudan?as de escopo, n?o tarefas implicitamente adicionadas. A autoriza??o desta etapa cobre documentos, n?o implementa??o.
