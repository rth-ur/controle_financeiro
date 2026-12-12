# Riscos e decisões — FinTrack

Data: 12/12/2026. Decisões abaixo são recomendações pendentes de autorização para implementar. Fatos de base estão na [auditoria](AUDITORIA_INICIAL.md). Nenhum risco remoto foi explorado.

## Registro de riscos

Probabilidade é uma avaliação qualitativa, não estatística. Responsável por cada mitigação: papel indicado, pessoa a confirmar.

| ID | Risco/evidência | Probabilidade / impacto | Mitigação e verificação | Responsável |
|---|---|---|---|---|
| R01 | Ausência de identidade própria; política RLS remota desconhecida | Indeterminada / alto | Ownership no backend e testes entre usuários; não presumir vazamento remoto | Backend/segurança, a confirmar |
| R02 | Interpolação de entrada em `innerHTML` | Alta / alto | DOM seguro; testar payload como texto; revisar atributos e handlers | Frontend, a confirmar |
| R03 | Perda de metas/eventos por salvamento indireto | Alta / alto | API como fonte de verdade; teste após reload | Frontend/backend, a confirmar |
| R04 | Colisão de IDs locais e migração sem proprietário | Alta / alto | UUID, mapa de procedência, prévia e usuário confirmado | Dados/backend, a confirmar |
| R05 | Datas, dinheiro, saldo e gráficos mudam incorretamente | Alta / alto | Decimal/DATE, contrato de período, testes e correções documentadas | Backend/QA, a confirmar |
| R06 | Python inacessível e Docker ausente na sessão | Confirmado / alto | Preparar ambiente e repetir linha de base; não declarar pytest/Compose aprovados | Infra/QA, a confirmar |
| R07 | CDN, Supabase ou câmbio indisponíveis na apresentação | Média / alto | Assets locais, banco local, imagens prontas e câmbio degradável | Infra/frontend, a confirmar |
| R08 | Pages não executa novo backend | Alta se mantido como única hospedagem / alto | Compose para demonstração; planejar hospedagem da API separadamente | Infra, a confirmar |
| R09 | Testes atuais passam apesar de falhas de fluxo | Confirmado / alto | Adicionar HTTP/PostgreSQL/E2E; manter testes de regras | QA, a confirmar |
| R10 | Documentação promete mais que o código faz | Confirmado / médio-alto | Corrigir links, números e funções simuladas; evidências reais | Documentação, a confirmar |
| R11 | Novos segredos versionados por falta de ignore | Média / alto | `.env.example` sem valores reais, ignore e inspeção antes de commit | Backend/infra, a confirmar |
| R12 | Migração dupla ou retorno destrutivo | Média / alto | Importação idempotente, backups, sem dual-write e sem apagar origem | Dados, a confirmar |
| R13 | Estimativas excedem prazo acadêmico desconhecido | Indeterminada / alto | Confirmar prazo/equipe; priorizar P0; evitar framework novo/microsserviços | Coordenação, a confirmar |
| R14 | Versões flutuantes e falta de inventário de vulnerabilidades | Média / médio-alto | Lock, pin de assets/imagens e scanner na implementação; nenhuma CVE afirmada nesta etapa | Infra/segurança, a confirmar |
| R15 | Paginação reduz total exibido ou ordenação muda | Alta sem adaptação / médio | Endpoint de agregados e ordenação estável; cenários com várias páginas | Backend/frontend, a confirmar |
| R16 | Renderização/teclado/WebGL sem teste real | Indeterminada / médio | Capturar base e realizar E2E/inspeção desktop/mobile | Frontend/QA, a confirmar |

## Decisões propostas

| ID | Decisão | Justificativa e consequência |
|---|---|---|
| D01 | Preservar SPA vanilla | Evita reescrita e regressões; introduzir apenas módulos de API/autenticação e correções necessárias |
| D02 | FastAPI e monólito modular | Requisito aceita linguagem livre; contratos/OpenAPI e stack proposta se adequam. .NET continua alternativa se competência da equipe favorecer |
| D03 | PostgreSQL + SQLAlchemy 2 + Alembic | Entidades relacionais simples; entrega banco em Docker, ORM e schema reproduzível |
| D04 | User, Transaction, Goal e CalendarEvent | Corresponde ao domínio observado; sem separar Projeto de Meta ou inventar vínculo automático evento/transação |
| D05 | JWT curto em memória e Argon2id | Evita token persistido no localStorage; recarga exige login; invalidar por versão no logout. Segurança depende também de corrigir XSS |
| D06 | Fonte de verdade financeira na API | localStorage apenas para aparência; sem fallback silencioso que fragmente dados |
| D07 | Decimal/NUMERIC e DATE | Precisão monetária e datas civis; adaptador mantém apresentação pt-BR |
| D08 | Compose local como demonstração principal | Não depende de hospedagem pública; manter capacidade estática legada quando aplicável |
| D09 | Sem mutação remota nesta etapa | Auditoria e importação futura baseada em exportação autorizada; preservar origem |
| D10 | Evidência só após execução | Não atribuir aprovação a README, mocks, diagramas ou planejamento sem resultado real |

## Pontos a confirmar antes de executar as partes dependentes

- Prazo de entrega e disponibilidade real da equipe; pessoas responsáveis por cada papel. Não há datas ou nomes inventados no planejamento.
- Escopo dos controles demonstrativos (perfil ampliado, 2FA, notificações, exportações e plano). Login/logout e CRUD financeiro são obrigatórios; os demais não podem ser tratados como existentes apenas por aparecerem na tela.
- Necessidade de migrar dados reais e quem pode autorizar/atribuir sua propriedade. Demo com dados fictícios permite começar sem tocar no Supabase remoto.
- Regras de valores, datas, metas, categorias e período dos relatórios, com contratos sugeridos na arquitetura.
- Hospedagem além da apresentação local e requisitos específicos do professor para formatação dos documentos/diagramas. O BRD deve ser PDF, conforme requisito explícito.

Essas confirmações não impedem a entrega da auditoria. A autorização solicitada ao fim desta etapa decorre da restrição expressa do usuário de não alterar código antes de revisar o diagnóstico e o plano.

## Decisões registradas na etapa de especificação

Referência: 12/12/2026. Estado: propostas documentadas, sem aprovação formal de implementação. O usuário autorizou a elaboração do BRD/ERS e atualização dos planos, mantendo a proibição de implementar backend nesta etapa.

| ID | Decisão de referência | Consequência / pendência |
|---|---|---|
| D11 | Manter catálogo fixo observado em `f-cat`/`f-met`, exposto somente para consulta | RF10 e RN13; CRUD de categorias personalizadas depende de aprovação de nova modelagem e estimativa |
| D12 | Rejeitar fração de centavo; normalizar apenas zeros excedentes; NUMERIC(14,2) por registro | RN05; agregados usam precisão ampliada, não truncar total ao limite de um registro |
| D13 | Mês civil selecionado, seis meses reais, saldo com sinal e percentuais não aplicáveis quando divisor é zero | RN07/RN09; corrige indicadores fictícios sem preservar seus erros |
| D14 | Meta pode superar alvo; evento pode não ter valor; planejamento não movimenta saldo | RN10–RN12; não criar recorrência ou contribuições automáticas |
| D15 | Detalhar senha 15–128, sessão de 15 minutos sem refresh e limites de login mensuráveis | Proposta técnica em ERS; revisar com equipe. Logout invalida tokens anteriores de todas as abas |
| D16 | Definir TA01–TA24 e metas de qualidade como planejados | Não reutilizar resultados de 12 testes legados como prova desses aceites; desempenho depende de ambiente confirmado |
| D17 | Preservar histórico da auditoria e corrigir links após reorganização dos requisitos | Arquivos já estavam movidos no início desta etapa; não reverter movimentação nem atribuí-la ao assistente |
| D18 | Tratar exportação acadêmica separadamente de exportação financeira da aplicação | Markdown agora; PDF/DOCX profissionais depois. BRD PDF segue obrigatório e pendente |

Riscos adicionais: limites de sessão/senha podem afetar usabilidade (revisar em A01); categorias legadas fora do catálogo podem exigir correção manual na prévia (A08); validação de desempenho sem máquina definida não é reproduzível (A09). A especificação concreta permite revisão, mas não implica concordância de stakeholders não consultados.

## Decisões da implementação autorizada

O pedido posterior de implementar o backend autoriza esta etapa; substitui a restrição de não codificar das etapas documentais. Referência da sessão: 12/12/2026. Não se presume aprovação do professor, participantes ou cronograma.

| ID | Decisão aplicada | Evidência / consequência |
|---|---|---|
| D19 | FastAPI/Python conforme arquitetura; frontend vanilla preservado | Backend modular, cliente HTTP pequeno; sem framework frontend novo |
| D20 | Catálogo fixo D11/RN13, sem CRUD de categorias | `/catalogs`, validação e CHECK; personalização continua fora do escopo |
| D21 | Dinheiro em strings JSON e Decimal, rejeição de frações de centavo | Evita perda antes da validação; frontend usa Number apenas para visualização |
| D22 | Sessão em memória e revogação de todos os tokens por logout | Reload pede login; sem refresh, cookie ou token em storage |
| D23 | Limites de login no banco, locks e upsert PostgreSQL | Compartilha contadores entre processos; teste de concorrência PostgreSQL pendente; limpeza de buckets antigos ainda não automatizada |
| D24 | Dois papéis de banco e API não publicada | Init somente em volume vazio; rotação de segredo exige atualizar papel existente |
| D25 | Catálogos, Chart/fontes e Swagger disponíveis localmente | Câmbio é dependência externa restante; imagens/dependências precisam ser preparadas antes de ficar offline |
| D26 | Importação local versionada, explícita, atômica e idempotente por digest | Nenhum dado real exportado/importado; arquivos alterados exigem reconciliação, IDs antigos não viram PKs |
| D27 | SQLite como verificação local complementar | Não substitui PostgreSQL, Docker, locks concorrentes, recuperação de volume ou backup |
| D28 | CI preservada e ampliada; Pages opt-in | Pages não hospeda FastAPI/PostgreSQL; execução remota do workflow ainda não comprovada |
| D29 | Ajustar dois testes legados cujo contrato foi corrigido | Saldo negativo conserva sinal; apenas preferências em localStorage. Não se removeram casos para ocultar falhas |
| D30 | Configurações legadas simuladas identificadas como demonstrativas | Sem alegar foto, senha, plano ou notificações implementados |

Riscos remanescentes: Docker ausente impede homologação da stack final; versões fixadas não equivalem a auditoria CVE; publicações externas exigem HTTPS e política operacional; frontend mantém handlers inline e estado global legado, sem CSP estrita; limites de sessão impactam usabilidade; paginação completa no cliente pode custar memória com grandes volumes; medições RNF09/TA24 não realizadas. PDF, diagramas finais, evidências profissionais e responsáveis continuam pendentes. Essas pendências não são apresentadas como requisitos atendidos.
