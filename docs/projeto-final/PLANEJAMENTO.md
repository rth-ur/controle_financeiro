# Planejamento proposto — FinTrack

## Atualização confirmada em 14/12/2026

O usuário informou os integrantes **Arthur Clemente, Wendel Cavalcante e Wadson Venancio**. Não informou atribuições individuais, datas de execução nem prazo. Nenhuma responsabilidade foi inferida a partir de commits. Esses campos continuam pendentes.

Os estados nas seções de 12/13 de dezembro abaixo são históricos. PDFs 01–07 e diagramas já existem; CI do SHA 2647460 passou em PostgreSQL/Compose, consultada em 14/12; testes locais atuais constam em [AUDITORIA_FINAL.md](AUDITORIA_FINAL.md). Isso não confirma a divisão de tarefas, não converte horas estimadas em trabalhadas e não encerra o ensaio/apresentação. A soma A01–A12 foi corrigida nesta rodada para 94–154 horas-pessoa.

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

Total estimado de A01–A12: **94–154 horas-pessoa**. Reserva sugerida de 20%: aproximadamente **113–185 horas-pessoa** no total. Soma corrigida na auditoria de 14/12/2026; os intervalos individuais foram preservados. Reserva não é esforço já gasto. Estimativa inclui implementação incremental de testes; A09 consolida integração e regressão. Ajustar após confirmar experiência e escopo; não transformar horas-pessoa diretamente em dias corridos sem capacidade definida.

## Cronograma relativo por marcos

| Janela relativa | Atividades | Marco e condição de conclusão |
|---|---|---|
| Ciclo 1 | A01–A02 | M1: documentos e contratos revisados |
| Ciclo 2 | A03–A05 | M2: banco reproduzível e autenticação/isolamento testados |
| Ciclo 3 | A06–A07 | M3: três CRUDs operados no frontend preservado |
| Ciclo 4 | A08–A10 | M4: dados, regressão, CI e Compose validados |
| Ciclo 5 | A11–A12 | M5: documentação final e ensaio concluídos |

**Simulação para revisão pelo grupo.** Com capacidade conjunta hipotética de 20 horas-pessoa por semana, reservando 20% sobre cada estimativa máxima e arredondando cada ciclo para semanas inteiras, o cronograma seria o seguinte.

| Ciclo | Esforço sem reserva | Semanas relativas |
|---|---|---|
| 1 | 14–22 h | 1–2 |
| 2 | 22–36 h | 3–5 |
| 3 | 24–40 h | 6–8 |
| 4 | 22–38 h | 9–11 |
| 5 | 12–18 h | 12–13 |

As janelas servem para dimensionar o trabalho. O prazo acadêmico, a disponibilidade da equipe e as datas executadas ainda precisam de confirmação.

 Caminho principal: A01 → A02 → A03 → A04 → A05 → A06 → A07 → A08 → A09 → A10 → A11 → A12. A revisão documental pode acompanhar os demais trabalhos, mas evidências finais dependem de execução real.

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

## Revisão após especificação de negócio e software

Registro histórico: BRD.md, ERS_SRS.md, REGRAS_NEGOCIO.md e RASTREABILIDADE.md foram produzidos na etapa documental. A01 avançou para minuta, sem aceite formal ou medição de esforço. A02 continuava pendente: fluxos preliminares não substituem quatro diagramas finais. O total 104–174 h é a estimativa original completa, não esforço restante. Reestimar após revisão e confirmação da equipe.

| Atividade | Refinamento necessário pela ERS | Saída adicional obrigatória |
|---|---|---|
| A01 | Revisar catálogo, campos, senha/sessão e RN01–RN20 | Decisões confirmadas |
| A02 | Contratos, modelo e quatro diagramas | Correspondência com RF01–RF18 |
| A03 | Ambiente Python/Docker e baseline legado | Resultados reais registrados |
| A04 | NUMERIC/DATE, UUID, ownership e constraints | TA11/TA14; agregados independentes da paginação |
| A05 | Expiração, revogação e rate limit persistido | TA01–TA04/TA16 |
| A06 | Catálogos somente leitura e histórico real | TA05–TA10/TA17; sem CRUD de categorias |
| A07 | Login, DOM seguro, erros e acessibilidade | TA12/TA13/TA19 |
| A08 | Formato/origem autorizada de importação e cálculos | TA18 e reconciliação |
| A09 | Segurança, dados e carga | TA24; máquina de medição confirmada |
| A10 | Assets offline, CI PostgreSQL e backup | TA15/TA20/TA22 |
| A11 | PDF/DOCX, diagramas e evidências profissionais | TA23; revisão visual |
| A12 | Confirmar divisão/agenda e ensaiar demo | Aceites obrigatórios aprovados |

Refinamentos não representam promessa sem custo. Rate limit, acessibilidade e importação precisam entrar na reestimativa. Categorias personalizadas, refresh token, notificações e recorrência automática são mudanças de escopo. Naquela etapa a autorização cobria documentos; a autorização posterior de implementação está registrada abaixo.

## Acompanhamento da implementação autorizada

Esta atualização prevalece sobre estados históricos acima. O usuário autorizou implementar a stack planejada. Execução técnica pelo assistente nesta sessão; revisão e responsáveis humanos continuam a confirmar. Não houve medição de horas reais nem definição de datas de entrega.

| Atividade | Estado atual | Evidência / trabalho restante | Dependência | Estimativa restante |
|---|---|---|---|---|
| A01 | Minutas disponíveis | BRD/ERS usados; equipe, prazo e aceite humano pendentes | Revisão do usuário | A confirmar |
| A02 | Contratos implementados; diagramas parciais | Atualizar quatro diagramas com modelo real | Revisão do modelo | A confirmar |
| A03–A04 | Código/ambiente Python implementados; Docker não verificado | ORM, revisão 0001, testes locais; executar PostgreSQL/volume | Máquina com Docker | A confirmar |
| A05–A06 | Implementados e testados localmente | Autenticação, ownership, CRUDs, agregados, erros/OpenAPI; repetir no PostgreSQL | A03–A04 | A confirmar |
| A07 | Integração implementada | Smoke Chromium passou; ampliar revisão de acessibilidade/temas | API local | A confirmar |
| A08 | Importador e regras implementados com dados sintéticos | Nenhum lote real autorizado; reconciliar somente se solicitado | Dono/origem confirmados para dados reais | A confirmar |
| A09 | Parcialmente validado | Suítes locais e browser; PostgreSQL, concorrência, carga e matriz visual pendentes | Docker e máquina de medição | A confirmar |
| A10 | Configurado; homologação pendente | Assets offline, CI e Compose; build/backup/restauração/CI real pendentes | A09 e Docker | A confirmar |
| A11 | README e rastreabilidade atualizados | PDF/DOCX, diagramas finais e documento profissional de evidências pendentes | Execução Docker e revisão documental | A confirmar |
| A12 | Não executado | Confirmar pessoas/agenda, ensaiar e realizar entrega | A11 | A confirmar |

Próxima sequência: (1) executar Compose e suíte PostgreSQL; (2) testar reinício/backup/restauração e falhas de banco; (3) completar regressão visual, teclado e carga; (4) fechar diagramas e documentos acadêmicos; (5) ensaiar demonstração com dados sintéticos. Não converter estimativas originais em horas já realizadas. Responsáveis por cada etapa: a confirmar com o usuário/equipe. Nenhum marco M2–M5 é declarado encerrado apenas pelos testes SQLite.

## Integração do frontend em 13/12/2026

A07 e A09 avançaram com os 15 fluxos executados em Chromium e SQLite temporário. Evidências no [registro](REGISTRO_EXECUCAO.md). Restam PostgreSQL/Compose, teclado, contraste e matriz de telas, além dos demais aceites acadêmicos já previstos.
