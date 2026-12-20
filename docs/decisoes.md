# Decisões técnicas do SACLA

Registro das decisões de projeto, com a fonte na documentação oficial e, quando houver,
a evidência empírica obtida no próprio ambiente. Atualizado ao fim de cada fase.

Evidências da Fase 1: `python tasks.py smoke` (linhas reais em
`tests/fixtures/jsonlog_smoke.jsonl` e verificações em `results/ambiente/smoke_checks.json`)
e `python tasks.py bench` (`results/ambiente/bench_auto_explain__n1000x5_seed20260302.*`).

## 1. Banco de dados e base de exemplo

**D1 — PostgreSQL 18.6 com pgvector 0.8.7** (`pgvector/pgvector:0.8.7-pg18-bookworm`, fixado
por digest). A proposta falava em "PostgreSQL ≥ 15", mas o schema atual do Pagila usa
`uuidv7()` e colunas geradas `VIRTUAL` (PG 18+) e executa `CREATE EXTENSION vector`, que não
vem na imagem oficial do PostgreSQL. A imagem do pgvector é a oficial do PostgreSQL com a
extensão compilada e inclui os módulos contrib (`auto_explain`).

**D2 — Pagila fixado no commit `ce6e1142`** (o repositório não publica tags), com SHA-256 dos
dois arquivos SQL conferidos no build (`ADD --checksum`). As contagens de 15 tabelas são
validadas a cada `setup` (ex.: rental 51.805, payment 51.061, customer 999, staff 1.500).

**D3 — Partições de `payment` até 2027-12.** O Pagila traz partições mensais até 2026-07; um
`INSERT` com `payment_date = now()` falharia sem elas. Criadas pelo provisionamento.

**D4 — `REVOKE CREATE ON SCHEMA public FROM PUBLIC`.** O dump do Pagila concede `ALL` no
schema a `PUBLIC`; os usuários simulados não devem criar objetos.

## 2. Configuração dos logs (`docker/postgres/sacla.conf`)

Fonte: [Error Reporting and Logging](https://www.postgresql.org/docs/18/runtime-config-logging.html).

**D5 — `log_destination='jsonlog'` com `logging_collector=on`.** O jsonlog exige o coletor
("logging_collector must be enabled to generate JSON-format log output"). O coletor também
cria um arquivo `.log` (stderr), quase vazio; o SACLA lê apenas `*.json`.

**D6 — `log_statement='none'` + `log_min_duration_statement=0`.** A proposta previa
`log_statement='all'` junto com a duração, "para que a duração saia junto com o comando". A
documentação diz o contrário: "the text of statements that are logged because of
log_statement will not be repeated in the duration log message". Sem `log_statement`,
cada comando concluído gera **uma** linha `duration: X ms  statement: <texto>`.
*Evidência:* verificação `uma_linha_por_comando`.

**D7 — `log_min_error_statement='error'` (padrão).** Comandos que falham aparecem na linha
`ERROR` no campo `statement`, inclusive erros de sintaxe, que nem o `log_statement='all'`
registraria. *Evidência:* `erro_permissao_42501` (`statement` = o SELECT em `staff`) e
`erro_sintaxe_42601` (`statement` = `SELEC 1`).

**D8 — Protocolo simples nos simuladores (`psycopg.ClientCursor`).** "For clients using
extended query protocol, durations of the Parse, Bind, and Execute steps are logged
independently." A [documentação do psycopg](https://www.psycopg.org/psycopg3/docs/advanced/cursors.html)
garante o protocolo simples com `ClientCursor`. O parser do SACLA também aceitará o formato
estendido, contando só a linha `execute`.
*Evidência:* `protocolo_estendido_em_3_linhas` — linhas `parse <unnamed>`, `bind <unnamed>` e
`execute <unnamed>` separadas, com os parâmetros no campo `detail`.

**D9 — `log_connections='receipt,authentication,authorization'`, `log_disconnections=on`.**
No PG 18 o parâmetro virou uma lista ("on" equivale a esses três). Falhas de autenticação são
registradas sempre.

**D10 — `log_timezone='UTC'`.** Os horários de expediente são aplicados na agregação, com o
fuso configurado (America/Sao_Paulo).

**D11 — `compute_query_id=on`.** Preenche `query_id`. *Evidência:* 10 de 10 linhas de duração
com `query_id` preenchido.

### Fatos do formato observados no ambiente (importantes para o parser — Fase 3)

| Linha | Observação |
|---|---|
| `connection received` | sem `user`, `backend_type="not initialized"`; o usuário só aparece nas linhas seguintes da mesma `session_id` |
| `connection authenticated` / `authorized` | com `user`; `authorized` traz o `application_name` na mensagem |
| `FATAL 28P01` (senha errada) | **traz `user`** (o usuário atacado) e `remote_host`; **não traz `application_name`**; `detail` indica a linha do `pg_hba.conf` |
| `ERROR 42501` | mensagem `permission denied for table <tabela>`; comando no campo `statement`; `query_id` preenchido |
| `ERROR 42601` | comando no campo `statement`; `query_id = 0` |
| plano do `auto_explain` | protocolo **simples**: vem **antes** da linha de duração (mesma sessão). Protocolo **estendido**: vem **depois** da linha `execute` |
| `BEGIN` / `COMMIT` | linhas de duração próprias, sem plano |
| `timestamp` | precisão de milissegundos; `session_start` com precisão de segundos |

## 3. Linhas retornadas e afetadas (item 2 da proposta)

Fonte: [auto_explain](https://www.postgresql.org/docs/18/auto-explain.html).

**D12 — `auto_explain` com `log_analyze=on` e `log_timing=off`, formato JSON.** O log padrão
não informa quantas linhas um comando retornou. Com `log_analyze`, o plano registrado traz a
contagem real de linhas de cada nó; `log_timing=off` evita cronometrar cada nó ("it may be
useful to set this parameter to off when only actual row counts, and not exact times, are
needed"). Regras de extração:

- **linhas retornadas** = `Actual Rows` do nó raiz;
- **linhas afetadas** (INSERT/UPDATE/DELETE sem `RETURNING`) = `Actual Rows` do filho do
  `ModifyTable` (a raiz mostra 0);
- **tabelas acessadas** = todos os `Relation Name` do plano.

*Evidência:* `linhas_retornadas_auto_explain` (51.805 no plano = 51.805 no cliente) e
`linhas_afetadas_update` (1 = 1). No `INSERT` em `payment` sem `RETURNING`, a raiz
`ModifyTable` mostrou `Actual Rows = 0`, como esperado.

**Overhead medido** (`python tasks.py bench`: 5 repetições × 1.000 comandos por condição, mesma
carga em ordem rotativa, latência medida no cliente):

| Condição | Mediana (µs) | p95 (µs) | Overhead da mediana | Bytes de log/comando |
|---|---:|---:|---:|---:|
| sem registro de comandos | 790,3 | 2.235,6 | — | 0,5 |
| só comandos (`log_min_duration_statement=0`) | 821,9 | 2.266,9 | +4,0% | 539,2 |
| **SACLA** (comandos + auto_explain JSON, `log_timing=off`) | 865,2 | 2.995,4 | **+9,5%** | 10.079,0 |
| auto_explain JSON com `log_timing=on` | 919,9 | 3.142,5 | +16,4% | 11.348,6 |
| auto_explain em texto, `log_timing=off` | 842,4 | 2.640,7 | +6,6% | 3.767,1 |

Duas execuções anteriores (com uma versão preliminar da carga) deram, na mesma ordem,
+1,5% / +9,7% / +14,5% (sem a condição em texto) e +3,9% / +11,6% / +21,0% / +8,9%. A variação
entre execuções é de alguns pontos percentuais; os valores devem ser lidos como ordem de
grandeza. Os bytes de log por comando são estáveis entre execuções.

**Por que JSON e não texto:** o texto gera 2,7× menos log e um overhead da mesma ordem, dentro
da variação entre execuções. Mas o JSON entrega `Relation Name` e `Actual Rows` como campos tipados. No texto, as
tabelas teriam de ser extraídas por expressões regulares que dependem do tipo de nó
(`Seq Scan on`, `Index Scan using … on`, `Update on`, `CTE Scan on`…), o que é frágil. O
volume maior (~2 GB brutos estimados para a simulação completa) é contornado comprimindo os
logs com gzip na coleta.

**Limitações:** (i) overhead de ~10% na latência mediana e ~10 KB de log por comando, o que
desaconselha usar a configuração em produção sem avaliação; (ii) comandos que falham não
geram plano, então ficam sem contagem de linhas; (iii) comandos utilitários (DDL, `BEGIN`)
não passam pelo executor e também não têm plano.

## 4. Horário dos acessos (item 3 da proposta)

**D13 — Agenda simulada + execução sequencial acelerada + remapeamento exato (`retime`).**
Implementação na Fase 2. A agenda é gerada em tempo simulado (4 semanas), executada o mais
rápido possível e depois cada linha de log recebe o horário simulado do seu evento. A ligação
é feita por um comentário opaco `/* simlab:e=<id> */` nos comandos, que o `retime` remove;
pelo `session_id` nas linhas de conexão; e pela ordem de execução nas falhas de login. A
Fase 1 confirmou dois fatos necessários: a linha `FATAL 28P01` não traz `application_name`, o
que impede usá-lo como marcador; e cada sessão tem `session_id` e `line_num` próprios.
**Limitação metodológica:** os horários são sintéticos e a execução é sequencial, sem
concorrência real. As durações são reais, mas medidas sem contenção.

**Implementação (Fase 2, `src/simlab/retime.py`).** Duas passagens sobre o log bruto:

1. **Índice:** para cada linha, `session_id`, PID, horário real e a marca, se houver. Cada
   sessão do log é ligada a uma sessão simulada:
   - pela marca dos seus comandos;
   - pelo PID, se a sessão não tiver comandos;
   - pela ordem de execução, nas sessões com `FATAL 28P01`. Aqui o usuário da linha do log
     precisa coincidir com o do evento.
2. **Reescrita:** `timestamp` e `session_start` passam para o tempo simulado. O `session_id`
   é recalculado (início simulado + PID), o "session time" da desconexão é refeito e a marca
   é removida de `message` e `statement`, inclusive do `Query Text` dentro do plano.

Detalhes:
- O deslocamento real dentro de um evento é somado ao horário simulado, mas limitado para
  nunca alcançar o evento seguinte.
- A linha de desconexão é gravada pelo servidor de forma assíncrona, às vezes depois de linhas
  de eventos posteriores. Uma janela de reordenação (`retime_reorder_window`) põe a saída em
  ordem simulada.
- Saída: um arquivo `.json.gz` por dia (UTC), no mesmo formato do jsonlog.

**Verificações que fazem a execução falhar** (`retime_report.json`):
- linha de cliente sem evento;
- sessão do log ligada a duas sessões simuladas;
- número ou usuário das falhas de login diferente do agendado;
- comando executado sem a sua linha de duração (ou de erro);
- linhas do plano diferentes das recebidas pelo cliente;
- saída fora de ordem.

Além disso, `verify.py` cruza o manifesto com o log remapeado: dentro do intervalo de cada
cenário, o log do usuário precisa ter pelo menos tantos comandos e falhas de login quanto o
cenário gerou.

## 5. Ambiente

**D14 — Três redes Docker** (`rede_lan` 172.30.10.0/24, `rede_app` 172.30.20.0/24,
`rede_externa` 172.30.30.0/24). O container `sacla` está nas três; a rede usada depende do
nome do banco na conexão (`db-lan`, `db-app`, `db-externa`). *Evidência:*
`remote_host_por_rede` — 172.30.10.50, 172.30.20.50 e 172.30.30.50 conforme a rede.

**D15 — Healthcheck sem conexão.** O healthcheck verifica a porta 5432 em LISTEN em
`/proc/net/tcp`. Um `pg_isready` periódico apareceria nos logs analisados. Durante o initdb o
servidor temporário não escuta TCP, então "healthy" significa carga concluída.
*Evidência:* nenhuma conexão de healthcheck no log.

**D16 — Carga do Pagila fora do log.** A configuração do SACLA é incluída no
`postgresql.conf` por um script do initdb, depois que o servidor temporário já subiu.
*Evidência:* a primeira linha do jsonlog é a inicialização definitiva do servidor.

**D17 — Sessão administrativa silenciosa.** O provisionamento e o benchmark desligam o
registro de comandos na própria sessão (`SET log_min_duration_statement = -1` etc.), porque
enviam senhas e não fazem parte do comportamento estudado. *Evidência:* o usuário `postgres`
só aparece em linhas de conexão e desconexão, e nenhuma linha contém senha.

**D18 — `sslmode=disable` e `gssencmode=disable` nos clientes.** O servidor do laboratório não
usa TLS; sem isso o libpq poderia fazer duas tentativas de conexão por login, o que dobraria
as linhas de falha de autenticação.

**D19 — Python em container** (`python:3.13.17-slim-bookworm`, fixado por digest, dependências
em `requirements.txt` e `requirements.lock`) e orquestração por `tasks.py`, porque o Windows
não tem `make`.

## 6. Simulação de acessos (Fase 2)

**D20 — Perfis.** 10 usuários em 5 papéis, com privilégios mínimos (`config/profiles.yaml`):

| Usuário(s) | Papel | Comportamento | Origem | Pode | Não pode |
|---|---|---|---|---|---|
| atendente_01..04 | atendente | turnos manhã (08–14) e tarde (13–19), seg–sáb | lan | ler cadastro, catálogo e locações; registrar locação e pagamento | `staff`, relatórios de loja, DELETE |
| gerente_01..02 | gerente | 09–18 seg–sex, hora extra ocasional | lan (10% externa) | SELECT em tudo; alterar cliente, filme, funcionário; estornar pagamento | DELETE em locação; UPDATE em pagamento |
| analista_01..02 | analista | 09–18 seg–sex | lan (20% externa) | só leitura de catálogo, locações, pagamentos e views de relatório | clientes, endereços, `staff` |
| svc_locadora | servico_app | 24 h, curva horária (pico às 20h), conexão reciclada a cada hora | app | catálogo, disponibilidade, cliente, locação online | `staff`, alterar pagamento |
| svc_batch | servico_batch | rotina diária às 02:00 | app | leituras grandes, UPDATE em lote, `REFRESH MATERIALIZED VIEW` (privilégio MAINTAIN) | demais escritas |

As ações de cada papel estão em `config/queries.yaml` (SQL parametrizado). Chegadas seguem um
processo de Poisson com taxa diária variável (lognormal); para o serviço, a taxa é modulada
por hora (afinamento). Cada usuário usa um gerador aleatório próprio, derivado da semente e do
nome: mudar um usuário ou as anomalias não altera o tráfego dos demais.

**D21 — Ruído legítimo.** Sem ele, cada anomalia seria separável por um único atributo. Há:
- erro de digitação: `SELCT`, 0,5% dos SELECT fora de transação, gera 42601;
- senha errada antes de entrar: 2% das sessões interativas;
- engano de permissão: 4% por usuário e dia de trabalho, gera 42501;
- hora extra do gerente;
- extração semanal do analista, que lê milhares de linhas;
- rotina noturna do serviço batch: leituras grandes e UPDATE em lote, de madrugada.

Várias intensidades "baixa" das anomalias ficam de propósito na mesma faixa desse ruído.

**D22 — Anomalias** (`config/anomalies.yaml`): seis tipos × três intensidades, mais o tipo
inédito `leitura_atipica`, que aparece só no teste.

| Tipo | Quando | Baixa / Média / Alta |
|---|---|---|
| rajada | dentro de uma sessão do usuário | 3× / 8× / 20× a taxa normal do usuário, por 3–8 min |
| fora_horario | horário em que o usuário nunca trabalha, nova sessão (60% rede externa) | 5 / 20 / 60 comandos |
| volume_alto | dentro de uma sessão | 2 mil / 10 mil / tabelas inteiras (rental + payment) |
| sem_permissao | dentro de uma sessão | 1–2 / 5 / 15 tentativas negadas |
| falha_auth | qualquer horário (70% rede externa) | 3 / 10 / 40 tentativas |
| dml_incomum | dentro de uma sessão | UPDATE/DELETE permitido em 5 / 50 / 500 linhas |
| leitura_atipica (inédito) | dentro de uma sessão | 8 / 20 / 40 páginas de 50 linhas, a cada 30–60 s |

As anomalias "dentro de uma sessão" usam a conexão já aberta pelo usuário, para que a nova
conexão não denuncie o cenário. As ações de uma sessão nunca se intercalam: um comando de
anomalia não cai dentro de uma transação aberta por uma ação normal.

**Quantidades** (para 28 dias): 20 cenários no treino (tipo e intensidade sorteados), 5 por
tipo × intensidade na validação e 8 no teste, mais 12 do tipo inédito no teste (um por papel ×
intensidade, D37). A distância mínima entre cenários do mesmo usuário é de 30 min.

**D23 — Rótulos isolados.** `events.parquet` (lido pelo executor e pelo retime) não tem
nenhuma coluna de rótulo; o cenário de cada evento só serve para calcular o intervalo do
manifesto (`manifest.csv`). *Evidência:* `test_exported_events_carry_no_label_information`.

**D24 — Executor sequencial.** Um evento por vez, na ordem simulada, com `ClientCursor` e
marca por comando. Como um comando bloqueado por lock de outra sessão simulada travaria a
execução inteira, as sessões usam `lock_timeout = 5 s`; um bloqueio apareceria como erro
inesperado (55P03), que faz a execução falhar. Só 42501 e 42601 são esperados.

**D25 — Execução de referência** (`python tasks.py simulate`: 28 dias, semente 42; evidências
em `results/simulacao/sim-s42-28d/`):

| Medida | Valor |
|---|---|
| Eventos / comandos / falhas de login | 110.738 / 107.909 / 733 |
| Sessões (conexões) | 1.048 |
| Cenários anômalos (treino / validação / teste) | 20 / 90 / 156 (144 + 12 do tipo inédito) |
| Erros provocados (42501 / 42601) / erros inesperados | 324 / 127 / 0 |
| Execução | 101 s (~1.100 eventos/s); pipeline completo ~2,5 min |
| Log bruto / com gzip / remapeado com gzip | 427 MB (com rotação) / 21 MB / 21 MB |
| Linhas remapeadas / sem evento / fora de ordem | 207.769 / 0 / 0 |
| Linhas do plano comparadas com o cliente / divergências | 94.174 / 0 |
| Cenários coerentes com o log remapeado | 266 de 266 |

Valores da simulação refeita após as correções da D37 (a primeira versão tinha 264 cenários e
números da mesma ordem).

Atividade anômala (comandos e falhas de login dos cenários sobre o total de comandos, erros e
falhas de login do split): treino 0,44%, validação 4,35%, teste 8,41%. O teste concentra mais
anomalias para que cada tipo × intensidade tenha 8 casos; a contaminação por janela será
medida na Fase 3.

**Achado — `REFRESH MATERIALIZED VIEW` gera plano no auto_explain**, mesmo com
`log_nested_statements = off`: a consulta interna da view é registrada como plano de topo,
com as linhas gravadas na view (16), enquanto o cliente recebe `rowcount = -1`. *Evidência:*
eventos 26 e 4137 da execução de 2 dias. **Consequência para a Fase 3:** as linhas do plano
de um comando utilitário não são "linhas retornadas ao cliente"; o parser precisa classificar
o comando antes de atribuir as linhas do plano.

## 7. Leitura, tratamento e agregação (Fase 3)

**D26 — Leitura (`sacla/reader.py`, módulo 1).**
- Lê arquivos `.json`, `.json.gz`, `.jsonl` e `.jsonl.gz` em ordem de nome, que acompanha a
  rotação.
- Uma linha que não é JSON, não é objeto ou não tem horário válido é descartada e contada como
  malformada.
- A última linha de um arquivo, sem quebra de linha e incompleta (arquivo ainda em gravação),
  é contada à parte como truncada. Um `.gz` cortado no meio também: as linhas anteriores ao
  corte são mantidas.
- Campos ausentes ou de tipo errado viram nulos; campos desconhecidos são ignorados, como
  recomenda a documentação ("applications … should ignore unknown fields").
- O horário aceita deslocamento numérico (`-03`) e as abreviações de
  `reader.zone_offsets_min` (padrão `UTC` e `GMT`). Uma abreviação desconhecida (ex.: `CET`) é
  contada à parte, com erro explícito, em vez de sumir entre as malformadas. Recomendado:
  `log_timezone = 'UTC'`.

**D27 — Eventos (`sacla/events.py`, módulo 2a).** Cada linha de cliente vira um de cinco
eventos:

| Evento | Origem no log |
|---|---|
| comando concluído | `duration: … statement:` ou `… execute <nome>:` |
| comando com erro | `ERROR` com o campo `statement` |
| falha de autenticação | `FATAL` com SQLSTATE 28P01 ou 28000 |
| conexão | `connection authorized` |
| desconexão | `disconnection` |

Regras:
- As linhas `parse` e `bind` do protocolo estendido não são comandos.
- Linhas sem `user` (`connection received`) herdam o usuário da sessão.
- Processos de fundo e usuários administrativos (`postgres`) são ignorados.
- O plano do auto_explain é ligado ao comando pela sessão **e** pelo texto (`Query Text` = texto
  do comando). No protocolo simples o plano chega antes; no estendido, depois da linha
  `execute`. Os dois casos são tratados.
- Linhas e tabelas do plano só são atribuídas a SELECT/INSERT/UPDATE/DELETE: o plano de um
  `REFRESH MATERIALIZED VIEW` não vira "linhas retornadas".
- Partições contam como a tabela pai (`payment_pAAAA_MM` → `payment`).
- Num erro de permissão, a tabela vem da mensagem (`permission denied for table staff`).

**D28 — Classificação do comando (`sacla/sqlclass.py`).** Classes: SELECT, INSERT, UPDATE,
DELETE, DDL, TCL e OTHER. A classe vem da primeira palavra-chave fora de comentários, literais
e parênteses. Parênteses iniciais são ignorados (`(SELECT …) UNION …` é SELECT), e um `WITH` é
classificado pelo comando principal depois das CTEs (`WITH … UPDATE` é UPDATE). TCL
(`BEGIN`/`COMMIT`) não entra na contagem de comandos nem nas durações.

**D29 — Atributos por usuário × janela (`sacla/features.py`, módulo 2b).** Janelas fixas
`[t, t+5 min)`, alinhadas ao relógio. Só existem janelas com pelo menos um evento do usuário.

| Atributo | Definição |
|---|---|
| `n_commands` | comandos (concluídos ou com erro), sem TCL |
| `n_select` … `n_other` | comandos por classe |
| `n_errors`, `n_permission_denied` | comandos com erro; com SQLSTATE 42501 |
| `n_auth_failures`, `n_connections` | falhas de autenticação; conexões autorizadas |
| `rows_returned_sum`, `rows_returned_max` | linhas retornadas (nó raiz do plano) |
| `rows_affected_sum` | linhas afetadas por INSERT/UPDATE/DELETE (filho do ModifyTable) |
| `duration_mean_ms`, `duration_max_ms`, `duration_p95_ms` | duração dos comandos concluídos |
| `n_tables`, `n_ips` | tabelas distintas (do plano ou da mensagem de permissão); IPs distintos |
| `hour_sin`, `hour_cos`, `weekend` | hora do início da janela (fuso local), codificação cíclica; sábado/domingo |
| `z_commands` | (comandos − mediana do usuário) / max(1,4826·MAD, 1) |
| `z_rows_returned` | idem, sobre log(1 + linhas retornadas) |
| `hour_surprisal` | −log da frequência (suavização de Laplace, α = 1) daquela hora no histórico do usuário |
| `new_tables_frac`, `new_ips_frac`, `new_query_shapes_frac` | fração de tabelas, IPs e formatos de consulta (`query_id`) da janela nunca vistos no histórico do usuário |

Notas:
- **Histórico sem vazamento.** Os atributos relativos usam só janelas que *terminam* até o fim
  do treino (`history_end`, de `run.json`). Além disso, a montagem do conjunto recusa
  tamanhos de janela que não dividem os limites dos splits (ex.: 7 min), para que nenhuma
  janela atravesse de um split para outro. Testes:
  `test_changing_data_after_history_end_does_not_change_baselines` e
  `test_window_crossing_history_end_is_not_part_of_history`.
- **Sem rótulos no histórico.** O histórico usa todas as janelas do treino, inclusive as
  anômalas, porque o SACLA é não supervisionado e não conhece rótulos; a contaminação do
  treino (0,37% das janelas) fica documentada.
- **Usuário sem histórico.** Recebe referência neutra: z sobre zero, hora com probabilidade
  1/24, tudo "inédito".
- **Formatos de consulta inéditos.** Este atributo vai além da lista mínima. Foi incluído porque
  o tipo inédito (`leitura_atipica`) usa tabelas permitidas e já conhecidas; o único sinal
  genérico é o formato de consulta novo para o usuário. **Ver D41 e D45:** com o histórico
  calculado sobre o próprio treino (v1), as três frações de novidade valiam 0 em todas as
  janelas de treino e o Isolation Forest não as usava; desde a D45, cada janela de treino é
  comparada com os outros dias do usuário.
- **Transformação `log1p`** das contagens: é decisão do modelo e será avaliada na validação
  (Fase 4).

**D30 — Regra de rótulo (`evaluation/labels.py`).** A janela `[t, t+Δ)` do usuário *u* é
anômala se, e somente se, existe um cenário do manifesto com usuário *u* e intervalo
`[início, fim)` tal que `início < t+Δ` e `t < fim`. Detalhes:
- Os intervalos são semiabertos: uma janela que termina exatamente no início de um cenário, ou
  começa exatamente no fim dele, não é anômala.
- Com vários cenários na mesma janela, todos ficam em `scenario_ids`; tipo, intensidade e
  "inédito" vêm do de maior sobreposição, e `overlap_frac` registra a fração coberta.
- O split de cada janela vem do seu início.
- Testes: `tests/test_labels.py`.

**D31 — Conferência com o executor (`evaluation/crosscheck.py`).** Ao montar o conjunto de
dados, os eventos do SACLA são comparados, por usuário, com o que o executor de fato fez
(comandos, comandos com erro, falhas de login, conexões e linhas). Qualquer diferença faz a
montagem falhar sem gravar o conjunto de dados; só o resumo é gravado, para diagnóstico.

Resultado na execução de referência (`python tasks.py features`, janela de 5 min):

| Medida | Valor |
|---|---|
| Linhas lidas / malformadas / truncadas | 207.769 / 0 / 0 (29 arquivos) |
| Eventos / planos sem par / planos ilegíveis | 110.738 / 0 / 0 |
| Linhas ignoradas | 2.829 = `connection received` (1.781) + `connection authenticated` (1.048) |
| Conferência (comandos, erros, falhas de login, conexões, linhas) | 107.909 · 451 · 733 · 1.048 · 2.743.519 — **iguais ao executor para os 10 usuários** |
| Janelas: treino / validação / teste | 9.109 / 4.684 / 4.662 |
| Janelas anômalas (contaminação) | 34 (0,37%) / 176 (3,76%) / 337 (7,23%) |
| Tempo: leitura + eventos / agregação | 5,7 s / 3,2 s |

A execução de 2 dias passa pela mesma conferência (8.224 comandos, iguais por usuário).

## 8. Modelo, avaliação e baseline (Fase 4)

**D32 — Isolation Forest (`sacla/model.py`, módulo 3).** É o único algoritmo, do
scikit-learn.
- O score de anomalia é `−score_samples`: quanto maior, mais anômala a janela.
- `contamination` fica em `'auto'`. No scikit-learn esse parâmetro só define o limiar
  (`offset_`) e não muda as árvores; por isso o SACLA usa um limiar de score explícito, e
  ajustar `contamination` e o limiar seria ajustar a mesma coisa duas vezes.
- `log(1 + x)` nas contagens e volumes é um hiperparâmetro (`log1p`), escolhido na validação.
- `n_jobs = 1`: com ~9 mil janelas, o treino paralelo foi mais lento (0,58 s contra 0,45 s com
  500 árvores), por causa do custo de coordenação.

**D33 — Protocolo de avaliação (`evaluation/experiment.py`).**
1. **Treino:** split de treino inteiro, sem rótulos, inclusive as janelas anômalas
   (contaminação real de 0,37%).
2. **Ajuste, só na validação:** grade completa de `n_estimators` {100, 200, 500} ×
   `max_samples` {256, 1024, 0,1} × `max_features` {0,5; 0,75; 1,0} × `log1p` {sim, não} = 54
   combinações, cada uma com 5 sementes. Para cada uma, o limiar de melhor F1 na validação.
   Escolhe-se a combinação de maior F1 médio (desempate: PR-AUC).
3. **Teste, usado uma vez:** a configuração escolhida é treinada com 10 sementes; o limiar de
   cada semente vem da validação. São reportadas média e desvio. As 10 sementes medem a
   variação do modelo; o teste não influencia nenhuma escolha.
4. **Configuração sem rótulos:** padrões do scikit-learn e limiar no quantil 99% dos scores do
   próprio treino. Mostra o que se obtém sem nenhuma janela rotulada, porque ajustar na
   validação é otimista: em produção não há rótulos.
5. **Métricas no teste:**
   - por janela: precisão, recall, F1, FP (contagem e taxa), ROC-AUC e PR-AUC;
   - por tipo × intensidade: recall por janela;
   - por cenário: o cenário é detectado se ao menos uma de suas janelas é sinalizada;
   - tempo de cada etapa.

**D34 — Baseline de regras (`config/rules.yaml`, `evaluation/rules_baseline.py`).** Seis
regras, com limiares fixados antes de rodar a avaliação. As estatísticas por usuário vêm só do
treino.

| Regra | Dispara quando |
|---|---|
| falhas_autenticacao | 3 ou mais falhas de login na janela |
| erro_permissao | 1 ou mais erros de permissão |
| rajada | comandos acima de 3 × o p99 do usuário |
| volume | linhas retornadas acima do máximo do usuário |
| dml_volume | linhas afetadas acima do máximo do usuário |
| hora_inedita | hora nunca vista no histórico do usuário |

As regras foram escritas pensando nos seis tipos conhecidos; o tipo inédito não tem regra, de
propósito. Para responder se o Isolation Forest "agrega algo além das regras", são
reportados:
- os três detectores lado a lado;
- a combinação IF ∪ regras;
- por cenário, o que só o IF detecta, o que só as regras detectam, o que ambos detectam e o
  que nenhum detecta.

**D35 — Sensibilidade, só na validação.**
- Hiperparâmetros: varia um de cada vez, com os demais na configuração escolhida (sai da
  grade).
- Tamanho da janela (1, 5 e 15 min): o conjunto é reagregado e a grade é refeita para cada
  tamanho. O F1 por janela não é comparável entre tamanhos, porque a unidade muda; por isso
  também se compara a fração de cenários detectados.

**D36 — Robustez à semente da simulação.** A configuração escolhida fica congelada e é
reavaliada em duas novas simulações (sementes 7 e 2026), com o limiar escolhido na validação
de cada uma (`python tasks.py robustness --exp-id <experimento>`).

**Ambiente:** testes, lint, conjuntos e avaliação rodam no serviço `analise` (mesma imagem,
sem IPs fixos). Por isso podem rodar junto com uma simulação, que ocupa os IPs fixos do
serviço `sacla`.

**D37 — Correções na simulação antes da avaliação final.** A primeira rodada da avaliação
expôs três defeitos. Eles foram corrigidos, e a simulação, os conjuntos e a avaliação foram
refeitos do zero. Nenhum hiperparâmetro, atributo ou regra foi alterado em função do teste.
- **Tipo inédito confundido com o usuário.** Todos os cenários de intensidade alta caíam no
  mesmo atendente. Agora o plano é balanceado: cada papel × intensidade aparece o mesmo número
  de vezes (`count_per_role_intensity`). Em execuções mais curtas, usa-se um subconjunto em
  diagonal que cobre todos os papéis e intensidades.
- **Paginação passando do fim da tabela.** Isso gerava páginas vazias, com zero linhas. O
  deslocamento agora dá a volta dentro da tabela, e a configuração rejeita tabelas menores que
  uma página.
- **Sensibilidade de `max_samples` incompleta.** A coluna misturava inteiros e frações e
  perdia valores. Agora ela é gravada como texto.

**D38 — Resultados da Fase 4 (v1).** Arquivados em
`results/historico/v1-historico-na-amostra/`. São os resultados com os atributos relativos do
treino calculados na amostra (D41); a versão corrigida está na D46. O teste tem 4.662
janelas, 337 delas anômalas (7,23%), de 156
cenários. Configuração escolhida na validação: 500 árvores, `max_samples` 1024,
`max_features` 0,5 e `log1p`.

| Detector (teste, semente 42) | Precisão | Recall | F1 | FP | Cenários detectados | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Isolation Forest (ajustado) | 74,5 ± 1,9 | 55,8 ± 2,1 | 63,8 ± 1,1 | 65 | 69,8 ± 2,3 | 0,939 | 0,644 |
| Isolation Forest (sem rótulos) | 64,7 ± 2,6 | 24,7 ± 2,3 | 35,8 ± 2,7 | 45 | 33,8 ± 3,3 | 0,902 | 0,456 |
| Regras | 96,7 | 68,5 | 80,2 | 8 | 73,1 | — | — |
| Isolation Forest ∪ regras | 80,0 ± 1,9 | 78,5 ± 0,9 | 79,2 ± 0,9 | 66 | 84,7 ± 1,1 | — | — |

Entre as três simulações (sementes 42, 7 e 2026; média ± desvio das médias), o F1 foi:

| Detector | F1 entre simulações | Cenários detectados |
|---|---:|---:|
| IF ajustado | 62,4 ± 1,2 | 66,9 ± 3,2 |
| IF sem rótulos | 35,9 ± 2,4 | 32,1 ± 3,6 |
| Regras | 78,8 ± 4,2 | 73,1 ± 1,3 |
| IF ∪ regras | 79,0 ± 3,0 | 85,0 ± 3,5 |

O resultado do IF quase não depende da semente da simulação (desvio de 1,2 ponto no F1). As
regras variam mais (4,2 pontos).

**Interpretação**
1. **As regras vencem o IF sozinho, como esperado.** Elas foram escritas conhecendo os seis
   tipos, e o comportamento normal simulado é muito regular. A principal ameaça à validade é
   esse viés de quem projeta os dois lados (ver item 6).
2. **O IF agrega detecção.** A combinação IF ∪ regras eleva o recall de 68,5% para 78,5% e os
   cenários detectados de 73,1% para 84,7%, ao custo de 8 → 66 falsos positivos. Os cenários
   pegos só pelo IF (maioria das sementes) concentram-se em:
   - `rajada` (8 cenários);
   - `fora_horario` (4);
   - o tipo inédito `leitura_atipica` (3).

   Os cenários pegos só pelas regras concentram-se em `dml_incomum` (7), `falha_auth` (5) e
   `sem_permissao` (5). Nesses três tipos, um único evento já é sinal forte, e uma regra de
   limiar fixo o captura sem custo.
3. **Tipo inédito (`leitura_atipica`).** O IF detecta 25–55% dos cenários conforme a
   intensidade, e a união chega a 50–75%. As regras pegam alguns cenários pela regra `volume`
   (15 das 49 janelas), mas só para usuários de pouco volume: gerentes e um atendente. Isso é
   coincidência do desenho, não uma regra para o tipo. Por cenário:
   - os 3 dos analistas são detectados só pelo IF;
   - os 3 dos gerentes, só pelas regras;
   - 1 de atendente, por ambos;
   - os 3 do serviço `svc_locadora` e 2 de atendentes, por nenhum.

   Para o serviço, que já lê clientes o dia todo, a paginação lenta se mistura ao tráfego
   normal.
4. **Sem rótulos o desempenho cai pela metade** (F1 35,8). Em particular, `falha_auth` fica
   em 0%. Uma janela só com falhas de login tem quase todos os atributos zerados e parece
   "pouca atividade", que é comum. O quantil 99% do treino é um limiar conservador. Ajustar o
   limiar na validação é a parte que mais depende de rótulos.
5. **O que ninguém detecta.**
   - `rajada` baixa (3× a taxa por 2–10 min) fica dentro da variação normal de uma janela de
     5 min.
   - `dml_incomum` média tem recall menor que a baixa (15% contra 49% no IF). Há dois motivos:
     - **Sorteio de papéis.** A intensidade média caiu em atendentes e no serviço, para quem
       UPDATE é rotina. A baixa caiu em gerentes, para quem DELETE é raro. É a mesma confusão
       papel × intensidade corrigida no tipo inédito (D37); nos tipos conhecidos ela foi mantida
       porque o sorteio é aleatório e documentado.
     - **Contaminação do treino.** Um cenário `dml_incomum` médio caiu no treino em
       `svc_locadora` e elevou o máximo de linhas afetadas desse usuário para 52. Isso mascara
       os cenários de 50 linhas tanto para a regra `dml_volume` quanto para o IF.

     Esse efeito é real e vale para qualquer referência por máximo: anomalias no histórico
     elevam o limiar.
   - O IF não tem atributo relativo de linhas afetadas (há z robusto só para comandos e linhas
     retornadas). Isso é uma limitação registrada, não corrigida: alterar atributos depois de
     ver o teste violaria o protocolo.
6. **Ameaças à validade.**
   - Dados sintéticos com rotina regular.
   - O mesmo autor desenha anomalias, atributos e regras.
   - Um sorteio de papéis por tipo.
   - Contaminação de treino pequena (0,37%).
   - Três simulações apenas.
7. **Janela.** A janela de 1 min detecta mais cenários na validação (79,6% contra 65,6%),
   porém com o dobro de alertas (394 contra 181). A de 15 min tem F1 maior porque cada janela
   agrega mais sinal, mas detecta menos cenários. A janela padrão de 5 min é o meio-termo, sem
   ajuste no teste.
8. **Custo.** Leitura e eventos levam 5,7 s (36,7 mil linhas/s). A agregação, 3,2 s. O treino,
   0,43 s, e o score do teste, 0,09 s. O SACLA processa quatro semanas de log em ~10 s.

## 9. Relatórios, uso real e figuras (Fase 5)

**D39 — Uso real: `sacla fit` e `sacla score` (`sacla/pipeline.py`, `sacla/cli.py`).** O SACLA
roda sobre qualquer jsonlog, sem rótulos e sem a bancada:
- `fit --logs <pasta> --model <arquivo> [--since] [--until]`: lê o período considerado normal,
  ajusta os históricos por usuário, o Isolation Forest e o limiar. Salva tudo num arquivo
  (joblib), inclusive a configuração usada (janela, fuso, aliases), para que o `score` monte as
  janelas do mesmo jeito.
- `score --logs <pasta> --model <arquivo> --out <pasta> [--since] [--until]`: pontua um novo
  período com os históricos já ajustados e gera o relatório.
- Hiperparâmetros: os escolhidos na validação da avaliação vigente (`config/sacla.yaml`,
  `detector`; hoje a v2, D46). A lista de atributos com `log1p` passou de `model.yaml` para
  `sacla.yaml`, porque é do SACLA; a avaliação lê a mesma lista.
- `python tasks.py report` confere se o `detector` do `sacla.yaml` é o escolhido no experimento
  e se a taxa de alertas corresponde ao limiar da validação. Se não for, avisa e mostra os
  valores certos em `relatorio/resumo_anexo.json` (`uso_real`).

*Evidência de equivalência* (conferida na v1 e de novo na v2): `fit` no período de treino da
simulação (`--until 2026-03-16T03:00:00Z`) e `score` no de teste produziram as mesmas 9.109
janelas de treino e os **mesmos scores** que a semente 0 do experimento nas 4.662 janelas de
teste (diferença máxima 0,0). O caminho de uso real é, portanto, o mesmo que foi avaliado.

**D40 — Limiar sem rótulos no uso real.** Em produção não há rótulos para escolher o limiar.
Ele é o score acima do qual fica uma fração fixa das janelas do próprio histórico
(`detector.train_alert_rate`). O valor é a fração que o limiar escolhido na validação
(semente 0) produz no treino:
- v2: 2,13%; o `fit` dá limiar 0,5331 contra 0,5332 do experimento, e só 1 das 4.662 janelas de
  teste muda de lado;
- v1: 1,44%; 0,5544 contra 0,5547, com 3 janelas mudando de lado.

A taxa é um parâmetro de operação: diz quantos alertas o analista aceita receber num período
normal.

**D41 — Achado: atributos constantes no treino não influenciam o Isolation Forest.** O
scikit-learn só corta as árvores em atributos que variam na amostra. Nas janelas de treino,
`new_tables_frac`, `new_ips_frac` e `new_query_shapes_frac` valem sempre 0, porque o histórico
é o próprio treino: tudo o que aparece no treino já é "conhecido". `n_ddl` também é sempre 0.
*Evidência:* no modelo avaliado, forçar qualquer um desses quatro atributos a 1 em todas as
janelas de teste não muda nenhum score; multiplicar `n_commands` por 100 muda até 0,049.
Consequências:
- O IF avaliado usa, na prática, 24 dos 28 atributos. A novidade (13 das 49 janelas do tipo
  inédito têm tabela nunca vista) só aparece na explicação dos alertas, não no score. O que o
  IF detecta do tipo inédito vem de volume, hora e duração.
- Uma correção possível é calcular os atributos relativos das janelas de treino fora da
  amostra (ex.: histórico de outros dias, "deixando um dia de fora"). Isso muda a Fase 3 e
  exige refazer a avaliação com um teste já observado.
- **Situação:** corrigido na D45 (opção aprovada na revisão da Fase 5). Os resultados acima
  (D38) passam a ser a v1, arquivada em `results/historico/v1-historico-na-amostra/`.

**Achado relacionado: o score satura fora da faixa do treino.** Os cortes das árvores ficam
dentro da faixa de valores do treino. Uma janela com 300 comandos, quando o máximo do treino
era 8, percorre as árvores como a janela de 8 comandos. Uma rajada extrema pode ter score
parecido com o de uma janela normal "de borda". Isso explica parte da vantagem das regras, que
comparam com o máximo sem saturar, e o ganho da união IF ∪ regras.
*Evidência:* `tests/test_pipeline.py`, em que a rajada de 300 comandos fica entre as 10
primeiras janelas, mas não necessariamente em 1º.

**D42 — Explicação dos alertas (`sacla/explain.py`).** Para cada atributo de
`report.explain_features`, mede-se a fração das janelas do histórico do próprio usuário com
valor maior ou igual ao da janela (cauda superior).
- Entram até 3 atributos (`top_features`) com cauda ≤ 5% (`max_tail_fraction`), do mais raro
  ao menos raro. Entre empates (ex.: vários acima do máximo), vence o que mais passa do
  máximo.
- O texto é legível para o analista: "linhas retornadas (soma): 112.507 (acima do máximo do
  histórico; mediana 61, máximo 10.072)", "horário incomum para o usuário: 03h (0,0% das
  janelas do histórico)" e "tabelas nunca acessadas pelo usuário: staff".
- **Por que a cauda empírica e não o z robusto?** Ela não depende de escala nem de piso para o
  MAD (muitos atributos têm MAD 0) e se lê diretamente ("acima do máximo", "atingido em só
  0,4% das janelas").
- **Limite declarado:** é uma explicação descritiva do que mais foge do normal do usuário, não
  a atribuição interna do modelo. Quando nenhum atributo isolado é raro, o alerta diz que "a
  combinação de valores é que é incomum".
- Hora em seno/cosseno e os z robustos ficam de fora: a raridade da hora e as contagens já
  dizem o mesmo de forma legível.

**D43 — Relatório (`sacla/report.py`, `templates/relatorio.html.j2`).**
- Saídas: `alertas.csv` (uma linha por janela sinalizada), `episodios.csv`, `usuarios.csv` e
  `relatorio.html`.
- Cada alerta tem score, posição entre todas as janelas analisadas, percentil do score no
  histórico, explicação e resumo da janela (comandos por tipo, erros, falhas de login, linhas,
  tabelas e IPs).
- **Episódio:** janelas sinalizadas do mesmo usuário separadas por até 1 janela
  (`episode_gap_windows`). É a unidade que o analista examina; o HTML lista os episódios do
  mais atípico ao menos atípico.
- **Sem rótulos e seguro:** o relatório não tem colunas de ground truth (teste
  `test_alerts_have_position_percentile_and_no_label_columns`). O HTML escapa tudo o que vem do
  log (nomes de usuário, tabelas, IPs), com teste específico. O aviso fixo diz que um alerta
  indica comportamento atípico, não um ataque.
- **Relatório do experimento** (`python tasks.py report`): o mesmo código, aplicado ao período
  de teste com o modelo avaliado (semente 0). Fica em
  `results/experimentos/<exp_id>/relatorio/`. Antes de gerar, confere que o modelo salvo
  reproduz os scores gravados pela avaliação. À parte, `anexo_*_vs_manifesto.csv` cruza
  alertas e episódios com o manifesto; é a única saída da Fase 5 que usa rótulos.

**Resultado no teste** (semente 0):
- v2: 295 janelas sinalizadas em 195 episódios; 125 contêm ao menos uma janela de cenário e
  70 não contêm nenhuma. Gerar o relatório com as explicações levou 0,6 s.
- v1: 233 janelas em 158 episódios (111 com cenário e 47 sem).

O limiar da semente 0 na v2 é mais baixo (2,13% do treino acima dele, contra 1,44%), por isso
ela sinaliza mais janelas. Na média das 10 sementes, os falsos positivos ficaram iguais (65).

**Achado — deriva de dados no serviço batch** (v1 e v2). Os 6 episódios de maior score são a
rotina noturna legítima do `svc_batch`, um por noite do teste. A explicação mostra o motivo: o lote
passou a ler 4.290–4.619 linhas, acima do máximo do histórico (4.014). As tabelas `rental` e
`payment` crescem com a simulação, e o lote lê mais a cada semana.
- É uma deriva lenta dos dados, não uma anomalia de acesso.
- Responde por 8 dos falsos positivos da semente 0.
- Sugere reajustar o histórico periodicamente (janela móvel), o que fica como trabalho futuro.
- Mostra também o valor das explicações: o analista descarta esses alertas em segundos.

**D44 — Figuras (`evaluation/plots.py`, `results/experimentos/<exp_id>/figuras/`).**
- Formato: PNG (300 dpi) e PDF com fontes embutidas, 6,3 pol (~16 cm) de largura, textos em
  pt-BR com vírgula decimal. `legendas.md` traz uma legenda sugerida para cada figura.
- **Cores:** paleta de referência da skill de visualização, conferida com o validador dela
  (`validate_palette.js`), não a olho.
  - Os quatro detectores (azul, laranja, água, amarelo) passam como pares vizinhos em barras.
  - Nas curvas PR/ROC, com qualquer par podendo se tocar, quatro cores reprovam (laranja ×
    amarelo, ΔE 13,7 < 15). Por isso só três séries ali; a união aparece na comparação.
  - "Ambos" usa a cor da união; "só IF" e "só regras", as cores de cada detector.
  - Mapas de calor usam uma rampa de um só matiz (azul).
  - O contraste baixo do amarelo e do água é compensado por rótulos e pelas tabelas em
    `tables/`.
- As figuras são feitas para impressão (só modo claro). Os PDFs não gravam data de criação:
  refazê-las gera arquivos idênticos (conferido por hash), exceto `tempos_etapas`, que mostra o
  tempo medido em cada execução.

## 10. Correção dos atributos relativos no treino (v2)

**D45 — Histórico "deixando um dia de fora" para as janelas de treino.** Corrige o defeito da
D41. Opção escolhida na revisão da Fase 5, entre manter o defeito como limitação ou corrigir e
refazer a avaliação.
- **Regra** (`features.training_history: leave_one_day_out`, em `config/sacla.yaml`): cada
  janela do treino é comparada com o histórico do mesmo usuário **sem o dia local dela**.
  Valem para todos os atributos relativos: z robustos, raridade da hora e frações de novidade.
  Exemplo: uma tabela que o usuário só leu num dia do treino conta como inédita naquele dia.
- **O que não muda:**
  - janelas de validação e teste, e o uso real (`sacla score`), continuam comparadas com o
    treino inteiro;
  - os históricos salvos são os mesmos;
  - os atributos absolutos e as regras (que usam só atributos absolutos e horas) são os
    mesmos.
- **Por quê:** treino e teste passam a ter atributos relativos da mesma natureza, calculados
  "fora da amostra". Antes, o treino era comparado consigo mesmo: a novidade era sempre 0 e os
  z e a raridade da hora eram menores do que seriam para uma janela nova.
- **Usuário com um só dia de histórico:** naquele dia fica sem referência e é tratado como
  usuário sem histórico.
- **O modo antigo continua disponível** (`in_sample`), para reproduzir a v1.
- **Conjuntos refeitos sozinhos:** o resumo de cada conjunto rotulado passou a guardar uma
  impressão digital da configuração de leitura, eventos e atributos (`settings_fingerprint`).
  A avaliação e a robustez remontam o conjunto quando ela muda. Antes, só uma nova simulação
  disparava a remontagem.
- **Testes:** `test_training_windows_are_compared_with_the_other_days_only` (com uma tabela
  lida em um único dia: inédita no modo novo, 0 no antigo; validação, teste e históricos
  idênticos nos dois modos), `test_user_with_a_single_history_day_has_no_reference_on_that_day`
  e `tests/test_dataset.py`.

**Transparência metodológica.** A v2 usa o conjunto de teste uma segunda vez. Para que isso
não vire escolha guiada pelo teste:
- o defeito foi achado sem olhar desempenho: um atributo constante no treino e o efeito nulo
  de forçá-lo (D41);
- a correção é estrutural, decidida antes de qualquer número da v2;
- o protocolo da v2 é o mesmo da v1: grade, seleção na validação, sementes e regras;
- a v1 fica arquivada e as duas são reportadas lado a lado (D46). A monografia deve apresentar
  a v2 como versão corrigida, sem esconder a v1.

**D46 — Resultados da avaliação corrigida (v2) e comparação com a v1.** Mesmo protocolo da
D33, com os atributos da D45. Resultados em
`results/experimentos/sim-s42-28d__w5m__ne200-ms1024-mf0.5-log1/` e
`results/robustez/sim-s42-28d__w5m__ne200-ms1024-mf0.5-log1/`.
- **Configuração escolhida na validação:** 200 árvores, `max_samples` 1024, `max_features` 0,5
  e `log1p`. A v1 escolhera 500 árvores. A diferença entre 200 e 500 é pequena (F1 de validação
  61,0 contra 60,4).
- **Validação:** F1 de 61,0% (v1: 57,0%).

*Evidência de que a correção funcionou:*
- Nas janelas de treino, a novidade deixou de ser constante: 83 janelas com IP inédito, 13 com
  formato de consulta inédito e 2 com tabela inédita (antes, 0 em todas).
- Forçar cada fração de novidade a 1 no teste agora muda o score em até 0,076 (IP), 0,052
  (formato) e 0,015 (tabela); antes, nada mudava.
- Só `n_ddl` continua constante, porque não há DDL na simulação.

**Teste, v1 × v2** (média ± desvio nas 10 sementes; %):

| Detector | F1 v1 | F1 v2 | Cenários v1 | Cenários v2 | ROC-AUC v1 → v2 | PR-AUC v1 → v2 |
|---|---:|---:|---:|---:|---:|---:|
| IF ajustado | 63,8 ± 1,1 | **68,1 ± 2,0** | 69,8 ± 2,3 | **75,5 ± 4,7** | 0,939 → 0,953 | 0,644 → 0,700 |
| IF sem rótulos | 35,8 ± 2,7 | 39,3 ± 2,3 | 33,8 ± 3,3 | 36,3 ± 3,6 | 0,902 → 0,918 | 0,456 → 0,507 |
| Regras | 80,2 | 80,2 | 73,1 | 73,1 | — | — |
| IF ∪ regras | 79,2 ± 0,9 | 79,7 ± 1,3 | 84,7 ± 1,1 | 86,2 ± 1,3 | — | — |

Na v2, o IF ajustado teve precisão 76,5 ± 3,7%, recall 61,7 ± 4,3% e, em média, 65 falsos
positivos (os mesmos da v1). As regras não mudam, o que confere com a D45: elas só usam
atributos absolutos e horas.

**Robustez, v1 × v2** (três simulações; média ± desvio das médias por simulação):

| Detector | F1 v1 | F1 v2 | Cenários v1 | Cenários v2 |
|---|---:|---:|---:|---:|
| IF ajustado | 62,4 ± 1,2 | 67,2 ± 1,6 | 66,9 ± 3,2 | 71,4 ± 6,2 |
| IF sem rótulos | 35,9 ± 2,4 | 38,2 ± 2,2 | 32,1 ± 3,6 | 33,7 ± 3,4 |
| Regras | 78,8 ± 4,2 | 78,8 ± 4,2 | 73,1 ± 1,3 | 73,1 ± 1,3 |
| IF ∪ regras | 79,0 ± 3,0 | 80,0 ± 2,3 | 85,0 ± 3,5 | 85,9 ± 4,3 |

A melhora do IF (+4 a +5 pontos de F1) aparece nas três simulações, não só na de referência.

**Tipo inédito (`leitura_atipica`), cenários detectados pelo IF:**

| Intensidade | v1 | v2 |
|---|---:|---:|
| baixa | 27,5% | 37,5% |
| média | 25,0% | 40,0% |
| alta | 55,0% | 87,5% |

Por cenário (maioria das sementes), na v2:
- só o IF: 4 cenários (v1: 3);
- ambos: 4 (v1: 1);
- só as regras: 0 (v1: 3);
- nenhum: 4 (v1: 5).

O IF passou a detectar, na maioria das sementes, um cenário do serviço de aplicação e os três
dos gerentes. Continuam sem detecção dois cenários de atendentes e dois do serviço.

**Outros tipos:** o IF melhorou em `dml_incomum` (média: 15% → 36%), `fora_horario` baixa
(80% → 91%), `volume_alto` baixa (27,5% → 55%) e `sem_permissao` baixa (42,5% → 54%).
`rajada` ficou parecida (média 90% → 82,5%; alta 87,5% nas duas). `falha_auth` variou para os
dois lados (baixa 91% → 84%; média 62,5% → 65%; alta 77,5% → 84%). A variação entre sementes
é maior na v2 (desvio de F1 2,0 contra 1,1), porque 200 árvores são menos estáveis que 500.

**Sensibilidade (validação, v2):**
- `max_samples` = 256 continua o pior caso (F1 47,6%);
- sem `log(1+x)`, o F1 cai para 56,7%;
- janela de 1 min: 82,0% dos cenários com 422 alertas; 5 min: 70,2% com 191; 15 min: F1 68,8%
  e 67,8% dos cenários com 106.

**Interpretação.**
1. Corrigir o cálculo fora da amostra deu ao IF o sinal de novidade que o desenho previa (D29).
   Os maiores ganhos estão no tipo inédito, como esperado.
2. As regras continuam com o maior F1 sozinhas, pelos mesmos motivos da D38. A distância para
   o IF caiu de 16,4 para 12,1 pontos.
3. A união IF ∪ regras segue como a melhor cobertura: 86,2% dos cenários.
4. Mais estabilidade pediria fixar 500 árvores. Mas a escolha é feita só na validação, onde 200
   e 500 empatam dentro do desvio; mudar agora seria escolher pelo teste.

## 11. Monitor contínuo e painel local (Fase 6)

**D47 — Escopo ampliado: painel local e monitor em lotes curtos, fora da avaliação.** O
escopo original fechava "interface web" e "tempo real". A pedido, foram acrescentados um painel
local e um monitor que pontua as janelas assim que fecham, como **protótipo de uso
operacional**. Limites:
- **Fora da avaliação do TCC.** Nenhum resultado das fases 4 e 5 muda. *Evidência:* depois da
  Fase 6, o conjunto de 5 min tem os mesmos 28 atributos e os mesmos rótulos nas 18.455
  janelas; o relatório do experimento tem os mesmos 295 alertas em 195 episódios; o CSV ganhou
  só as colunas de banco.
- **Não é tempo real.** É processamento em lotes de uma janela: atraso de até 5 min mais a
  tolerância de gravação do log (60 s).
- **Só local.** O painel fica publicado em `127.0.0.1`, sem autenticação; é para uma pessoa,
  na própria máquina.
- **Continuam fora:** API REST, bloqueio automático, vários algoritmos de ML, Grafana e
  Kafka/Spark.
- **Vale confirmar com o orientador** se o painel entra no texto como ferramenta de apoio.

**D48 — Monitor (`sacla/monitor.py`, `sacla/store.py`; `config/monitor.yaml`).**
- **Fontes:** cada fonte é um servidor PostgreSQL com jsonlog numa pasta acessível ao
  container. Tem um relógio:
  - **ao vivo:** o agora menos a tolerância;
  - **reprodução:** começa numa data e anda N vezes mais rápido. Serve para ver o monitor
    sem tráfego ao vivo, por exemplo a semana de teste a 288×, um dia a cada 5 min.
- **Ciclo** (a cada 5 s):
  1. calcula o ponto de corte, alinhado ao início de uma janela;
  2. se ele passou da última janela pontuada, lê os eventos do período com uma janela de
     margem antes, que recupera o pareamento de plano e comando na borda;
  3. pontua só as janelas completas, com o mesmo detector do `sacla fit` (`pipeline.Detector`)
     e a mesma explicação do relatório (`report.describe_windows`).
- **Arquivos:** como os arquivos, em ordem de nome, são cronológicos, o monitor pula os que
  terminam antes do período e os que começam depois. Isso usa um cache do primeiro horário de
  cada arquivo. Na reprodução, cada passada lê um arquivo (~7 mil linhas, 0,3 s) em vez dos 8
  da semana.
- **Estado:** SQLite em modo WAL num volume Docker (`sacla_monitor`), porque num bind mount do
  Windows o travamento do SQLite não é confiável. A chave (fonte, usuário, início da janela)
  torna as gravações idempotentes: reprocessar não duplica, e a triagem de um alerta
  existente é mantida.
- **Concorrência entre monitor e painel:**
  - uma trava com prazo impede duas análises da mesma fonte;
  - a análise lê o estado só depois de travar;
  - as ações do painel que mexem no estado (limpar, reprocessar, reiniciar a reprodução,
    ajustar e reprocessar) esperam a trava (`Store.locked`), então uma análise em curso nunca
    desfaz uma dessas ações;
  - o ponteiro só avança se ninguém o mudou durante a análise (compare-and-set).
- **Reprocessar com outro detector:** alertas ainda não triados que o detector atual deixou de
  gerar são removidos. Os triados ficam, como registro do analista. Voltar o ponteiro
  (`rewind`) só vale para trás; para a frente, pularia janelas.
- **Robustez:**
  - o detector é recarregado quando o arquivo muda, e a gravação é atômica;
  - fonte sem detector fica "aguardando ajuste";
  - o erro de uma fonte fica registrado sem parar as outras;
  - o `reset`/`simulate` preserva o volume de estado.

*Evidência de coerência com o lote:* a semana de teste inteira, passada pelo monitor (168
passadas de 1 h simulada), deu **4.662 janelas e 296 alertas, exatamente os mesmos (usuário,
janela) do `sacla score`** com o mesmo detector. São 296, e não os 295 da avaliação, porque o
limiar do uso real é a taxa de alertas do histórico (D40): uma janela muda de lado.

**D49 — Painel (`src/dashboard/`, Streamlit 1.66.0 + Altair 6.3.0; `python tasks.py dashboard`).** Pacote e módulos com nomes em inglês, como manda a regra do projeto; os textos da interface são em pt-BR.
- **Páginas:**
  - Visão geral: indicadores, estado de cada fonte, alertas no tempo por banco e usuários com
    mais alertas;
  - Bancos supervisionados: bancos por fonte; ações "Analisar agora", "Ajustar detector" e
    "Reprocessar" (mantendo ou apagando a triagem);
  - Alertas: filtros por fonte, banco, usuário, status, período e score; episódios; detalhe
    com indicadores, explicação, bancos inéditos, gráfico de 3 h em volta e triagem com nota;
    exportação em CSV;
  - Usuários: score por janela e horários comparados ao histórico;
  - Dados: fontes, últimas análises, exportação e limpeza do estado.
- **Alertas no painel:** contador de alertas novos na barra lateral, atualizado a cada 20 s, e
  um aviso na tela quando o número sobe. O status de triagem aparece sempre com ícone e rótulo.
- **Período por fonte:** cada fonte conta o período a partir da própria janela mais recente.
  Uma fonte ao vivo (outubro) e uma reprodução (março) aparecem juntas sem uma esconder a
  outra.
- **Triagem pelo episódio certo:** a seleção guarda a chave do episódio (fonte, usuário e
  início), não a posição na tabela, que muda quando chegam alertas.
- **Alertas sem banco** aparecem como "(sem banco)" nos filtros, em vez de sumirem.
- **Sem valores fixos no código:** atualização, limite de alertas, horas em volta do alerta e
  agrupamento por hora/dia ficam em `config/monitor.yaml` (`dashboard`).
- **Sem rótulos:** o painel só importa `sacla`. Um teste de arquitetura garante que ele não
  importa `simlab` nem `evaluation`, e que o `sacla` não depende da interface.
- **Conteúdo do log:** é mostrado como texto, em tabelas ou com a marcação escapada, nunca
  como HTML.
- **Gráficos:** seguem a skill de visualização. A paleta foi validada nos fundos claro e escuro
  do Streamlit; no claro, amarelo e água ficam abaixo de 3:1, por isso todo gráfico tem a
  tabela dos dados ao lado. A linha do tempo se interrompe onde não há atividade.
- **Versões:**
  - a 1.65.0 (com mais de duas semanas) exige `pyarrow < 26`, e o projeto fixa a 26.0.0 usada
    nos resultados; para não mexer no ambiente avaliado, ficou a 1.66.0, publicada 8 dias
    antes;
  - o Altair é a versão que a Streamlit resolve, fixada por ser usado diretamente.
- *Evidência:* `tests/test_dashboard.py` abre cada página com o `AppTest` do Streamlit sobre
  um estado real do monitor, inclusive o detalhe de um episódio com a triagem. Capturas feitas
  com o Edge sem interface conferiram o layout. A revisão de código da fase achou 10 pontos
  (concorrência, período, seleção, nomes em português, valores fixos); todos foram corrigidos,
  com testes.

**D50 — Bancos (`dbname`).** Os eventos passaram a ter o banco da linha do log. Linhas sem o
campo herdam o banco da sessão, como já acontecia com o usuário. As janelas ganharam a coluna
`dbs`.
- **A chave e os atributos do modelo não mudam:** o banco é contexto para filtros, alertas e
  relatório.
- A referência de cada usuário guarda os bancos do histórico, e o painel avisa quando um alerta
  envolve um banco que o usuário nunca acessou. É só contexto: não entra no score.
- `sacla.__version__` foi para 0.2.0: detectores salvos antes são recusados com a mensagem
  de refazer o `fit`.
- Na simulação há um só banco (`pagila`); os testes cobrem um segundo banco (`rh`).

**Limitações da Fase 6.**
- No laboratório não há histórico ao vivo representativo: a fonte `laboratorio` fica
  "aguardando ajuste" até alguém ajustar um detector com um período normal do próprio servidor.
- O arquivo de log ativo é relido inteiro a cada análise (até 100 MB pela rotação
  configurada). Ler a partir de um deslocamento fica como melhoria futura.
- A saturação do score (D41) vale também aqui: nos testes sintéticos, uma rajada de 300
  comandos às 00h ficou abaixo do limiar. Para alertar nesses casos, a combinação IF ∪ regras
  (a melhor cobertura na avaliação, D46) seria o próximo passo, levando as regras para o
  pacote `sacla`.

**D51 — Identidade visual do painel** (`.streamlit/config.toml`, `src/dashboard/common.py`).
Feita com o plugin `frontend-design` (skill oficial da Anthropic), em duas passadas: plano de
design, revisão contra os padrões genéricos e, depois do código, autocrítica com capturas de
tela.
- **Assunto e público:** um console de plantão para uma pessoa que faz a triagem de acessos
  atípicos a bancos PostgreSQL; as telas também vão para a monografia.
- **Cores:**
  - "papel" `#F4F6F7` no conteúdo e "tinta" `#18232C` no texto;
  - **índigo** `#2E4A8C` em tudo que é interação (botões, filtros, seleção, barras de
    score);
  - console lateral `#16222D`;
  - **âmbar** `#F0A93B` só no contador de alertas que aguardam triagem, o único elemento em
    destaque.
- **O vermelho padrão do Streamlit saiu de filtros e botões.** Antes, tudo parecia alarme.
  Vermelho e âmbar ficaram reservados para status.
- **Status de triagem com significado:**
  - novo = âmbar (pede atenção);
  - em análise = azul;
  - suspeito confirmado = vermelho;
  - falso positivo = cinza (encerrado).
  Antes, "novo" era vermelho, como um suspeito já confirmado.
- **Modo escuro:** passos próprios, sem preto puro.
- **Tipografia: Atkinson Hyperlegible Next, e Mono para código** (Braille Institute; licença
  OFL; servida pelo próprio painel em `src/dashboard/static/fonts`, sem internet).
  - Foi desenhada para distinguir caracteres parecidos (0/O, 1/l/I), o que importa para quem
    lê usuários como `atendente_01`, IPs e contagens.
  - O zero cortado é a marca dessa fonte e foi mantido de propósito.
- **Estrutura:**
  - navegação no topo, deixando a barra lateral só para o console;
  - na visão geral, a situação vem numa frase ("Supervisionando 1 banco em 2 servidores…"),
    em vez de uma fileira de cartões de número grande;
  - os servidores aparecem num quadro único, e não em cartões repetidos;
  - os filtros de alertas começam pelo período e pelo status.
- **Textos:** saíram os vícios de modelo apontados pela skill:
  - metadados ligados por " · ";
  - nomes no formato "Laboratório — PostgreSQL";
  - estados vazios vagos.
  Os botões dizem o que fazem ("Ajustar detector", "Salvar triagem").
- **Ajustes de dados vistos nas capturas:**
  - o período de cada fonte conta da última janela COM atividade (uma reprodução terminada
    não deixa o período vazio);
  - a fonte mostra "Reprodução concluída: o log vai até …";
  - com um só banco, o gráfico não tem legenda;
  - análises sem janelas nem erro não são mais guardadas. Depois do fim da reprodução eram
    uma linha a cada 5 s; 1.840 linhas vazias foram removidas do estado existente.

## 12. Validação confirmatória (Fase 7)

**D52 — Pré-registro da validação confirmatória.** Escrito e versionado ANTES de simular as
sementes novas e de rodar qualquer análise da Fase 7: no `git log`, o commit deste registro
vem antes do commit dos resultados. Ele responde a três fraquezas:
- o teste da simulação 42 foi usado duas vezes (v1 e v2, D45);
- as comparações entre detectores só tinham média ± desvio, sem teste;
- não se sabia o peso de cada grupo de atributos, nem o que se perde sem o `auto_explain`, que
  custa ~10% de latência (D12).

*Fica congelado (nada muda depois de ver os números):*
- o Isolation Forest `ne200-ms1024-mf0.5-log1` (D46), com os atributos e o histórico "deixando
  um dia de fora" (D45);
- as regras de `config/rules.yaml` (D34);
- o protocolo da robustez (D36): em cada simulação, para cada uma das 10 sementes do modelo, só
  o limiar é escolhido, na validação daquela simulação; o teste é avaliado uma vez;
- o simulador e a configuração da simulação (`config/profiles.yaml`, `queries.yaml`,
  `anomalies.yaml`).

*Simulações confirmatórias:* sementes 101, 202, 303, 404 e 505, com 28 dias, nunca simuladas
antes (até aqui, `data/runs` só tem 42, 7 e 2026).
- Nas sementes 42, 7 e 2026, a semana de teste tem 156 cenários, 12 deles do tipo inédito.
  Espera-se o mesmo nas novas: 780 cenários, 60 inéditos.
- Se uma simulação falhar numa verificação (retime, conferência com o executor, D31), o defeito
  é corrigido e a mesma semente é refeita, com registro. Nenhuma semente é trocada nem
  descartada.

*Hipóteses* (`stats.hypotheses` em `config/model.yaml`). Testes bicaudais, α = 0,05, com
correção de Holm sobre as três, no agregado das cinco semanas de teste:

| | Pergunta | Medida | Teste |
|---|---|---|---|
| H1 | O IF acrescenta cenários às regras? | cenários detectados: IF ∪ regras × regras | McNemar exato |
| H2 | A união muda o F1 por janela em relação às regras? | F1: IF ∪ regras × regras | permutação pareada por blocos |
| H3 | O IF detecta o tipo inédito melhor que as regras? | cenários `leitura_atipica` detectados: IF × regras | McNemar exato |

- **Cenário detectado:** ao menos uma janela dele sinalizada (D33). Para o IF e para a união,
  isso precisa acontecer em pelo menos metade das 10 sementes do modelo, como em
  `test_scenario_overlap`.
- **McNemar exato:** teste binomial nos cenários discordantes (só um dos dois detecta). Em H1,
  a união contém as regras, então os discordantes só podem ser a favor da união. O teste diz se
  o ganho é maior que o acaso; o tamanho do ganho vem do intervalo.
- **Permutação pareada (H2):**
  - bloco = usuário × dia local, porque janelas vizinhas não são independentes;
  - em cada permutação, cada bloco troca ou não, com probabilidade 1/2, as saídas dos dois
    detectores;
  - a estatística é a diferença de F1, com a média nas 10 sementes para a união;
  - 10.000 permutações; p = (1 + nº de |Δ*| ≥ |Δ|) / (10.000 + 1).
- **Expectativa**, tirada das sementes 42, 7 e 2026 (exploratórias):
  - H1 e H3 a favor do IF;
  - H2 sem diferença (F1 de 79,7 × 80,2 na v2).
  Fica escrita para que a pergunta não mude depois.

*Intervalos de confiança* (descritivos): 95%, bootstrap percentil, 2.000 reamostragens,
semente 0.
- Precisão, recall e F1 por janela: reamostragem de blocos usuário × dia, estratificada por
  simulação.
- Cenários detectados: reamostragem de cenários, estratificada por simulação.
- Diferença entre dois detectores: a mesma reamostragem para os dois (pareada).
- São calculados:
  - no agregado confirmatório e em cada simulação;
  - só como referência, nas simulações de desenvolvimento (42, 7 e 2026), que não entram nos
    testes.
- Diferenças só descritivas, sem teste:
  - F1 e cenários detectados, IF × regras;
  - precisão e recall, IF ∪ regras × regras.

*Ablação* (exploratória; não muda o modelo):
- Cada grupo de atributos sai do IF, um de cada vez, com os hiperparâmetros congelados
  (`max_features` = 0,5 passa a valer sobre os atributos que sobram).
- Grupos em `ablation.groups`:
  - relativos ao histórico;
  - novidade;
  - horário;
  - origem;
  - "sem `auto_explain`": linhas e tabelas, que vêm do plano (D27).
- Usa só o treino e a validação das 8 simulações (42, 7, 2026 e as 5 novas), com as 5 sementes
  de ajuste. O teste nunca é usado.
- Medidas:
  - F1 com o melhor limiar da validação (otimista, mas igual para todas as variantes);
  - PR-AUC;
  - cenários detectados nesse limiar;
  - variação em relação ao conjunto completo.
- **Sem `auto_explain`, também:**
  - as regras sem `volume` e `dml_volume`;
  - a união das duas versões reduzidas.
- Intervalo: t de Student sobre as 8 simulações (a simulação é a réplica independente).

*Comandos:*
- `python tasks.py confirm --exp-id <exp>` → `results/confirmatorio/<exp>/`;
- `python tasks.py ablation --exp-id <exp>` → `results/ablacao/<exp>/`.

*Compromisso:* os resultados são relatados como saírem, inclusive se forem piores que os da v2
ou se alguma hipótese não se confirmar.

Fontes:
- McNemar exato para comparar classificadores no mesmo conjunto: Dietterich (1998), *Neural
  Computation* 10(7).
- Correção de Holm: Holm (1979), *Scandinavian Journal of Statistics* 6(2).
- Bootstrap percentil: Efron e Tibshirani (1993), *An Introduction to the Bootstrap*.
- Permutação pareada (aleatorização aproximada) para F1: Noreen (1989), *Computer-Intensive
  Methods for Testing Hypotheses*.
- `scipy.stats.binomtest`: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html

**D53 — Resultados da validação confirmatória.** O protocolo do pré-registro (D52) foi seguido
sem desvios: `python tasks.py confirm --exp-id sim-s42-28d__w5m__ne200-ms1024-mf0.5-log1`.
- **Saída** em `results/confirmatorio/<exp_id>/`:
  - `confirmatorio.md`, `hypotheses.csv`, `intervals.csv`;
  - `janelas/`: sinalizações de cada detector e semente, janela por janela, para conferência;
  - `figuras/`.
- **Simulações:** as cinco passaram em todas as verificações.
  - Cada uma tem 266 cenários; nenhum problema no confronto do manifesto com o log, e a
    conferência com o executor foi aprovada.
  - A contaminação do teste ficou entre 6,7% e 7,2%.
- **Reprodução:** as simulações de desenvolvimento (42, 7 e 2026), reavaliadas pelo mesmo
  código, reproduziram exatamente os números publicados da v2 (diferença máxima de 5,6·10⁻¹⁷).

*Hipóteses* (agregado das cinco semanas de teste: 780 cenários, 60 do tipo inédito; %):

| | Medida | A | B | A − B [IC 95%] | Discordantes (só A / só B) | p | p (Holm) | Resultado |
|---|---|---:|---:|---:|---:|---:|---:|---|
| H1 | cenários detectados, IF ∪ regras × regras | 84,4 | 73,5 | +10,9 [8,9; 13,0] | 87 / 0 | 1,3·10⁻²⁶ | 3,9·10⁻²⁶ | confirmada |
| H2 | F1 por janela, IF ∪ regras × regras | 79,0 | 79,1 | −0,1 [−2,3; 2,5] | — | 0,96 | 1,00 | sem diferença |
| H3 | tipo inédito detectado, IF × regras | 50,7 | 41,7 | +9,0 [−9,5; 27,0] | 20 / 15 | 0,50 | 1,00 | não confirmada |

*Desempenho no agregado confirmatório* (%, intervalo de 95%):

| Detector | Precisão | Recall | F1 | Cenários detectados | Tipo inédito |
|---|---:|---:|---:|---:|---:|
| IF ajustado | 74,6 [71,4; 78,0] | 59,6 [56,2; 62,8] | 66,3 [63,4; 68,9] | 69,0 [65,9; 71,9] | 50,7 [39,3; 62,0] |
| IF sem rótulos | 71,7 [66,8; 76,7] | 30,9 [28,0; 34,1] | 43,2 [39,9; 46,6] | 37,5 [34,6; 40,6] | 19,3 [12,3; 26,7] |
| Regras | 94,7 [93,0; 96,2] | 67,9 [63,9; 71,6] | 79,1 [76,3; 81,7] | 73,5 [70,4; 76,5] | 41,7 [30,0; 53,3] |
| IF ∪ regras | 78,8 [75,9; 81,6] | 79,3 [76,5; 82,1] | 79,0 [76,9; 81,2] | 84,4 [81,9; 86,7] | 76,7 [68,0; 85,3] |

Nas simulações de desenvolvimento, que só servem de referência, o F1 do IF foi 67,3 e a união
detectou 85,9% dos cenários. Entre as cinco simulações confirmatórias, o F1 do IF variou de
63,5 a 68,8.

*Como ler os intervalos.* O bootstrap reamostra janelas e cenários dentro de cada simulação,
com as simulações como estratos fixos. O intervalo mede a incerteza de amostragem dessas
semanas de teste, com os modelos já ajustados. Ele não inclui a variação entre simulações, que
aparece à parte: pontos cinza da figura e faixa de 63,5 a 68,8 acima.

*Interpretação:*
1. **O resultado se repetiu em dados novos.** Nenhuma conclusão do desenvolvimento dependia do
   teste reutilizado da semente 42 (D45). Para o IF ajustado, as regras e a união, os números
   confirmatórios ficam a 1 ou 2 pontos dos de desenvolvimento. O IF sem rótulos ficou 5 pontos
   acima (F1 43,2 contra 38,3).
2. **H1:** em 87 dos 780 cenários, só a união detectou; em nenhum, só as regras. A união nunca
   perde um cenário das regras, por construção. O teste mostra que o ganho não é acaso, e o
   intervalo dá o tamanho dele: cerca de 11 pontos.
3. **H2:** o ganho de cobertura tem custo. A precisão cai 15,9 pontos [13,6; 18,1] e o recall
   sobe 11,4 [9,0; 14,4], então o F1 por janela fica igual. Para quem faz a triagem, a escolha é:
   - com a união: cerca de 1 alerta falso a cada 5 (precisão 78,8%), com 84,4% dos cenários
     cobertos;
   - só com as regras: 1 a cada 19 (94,7%), com 73,5% dos cenários.
4. **H3 não se confirmou.** No tipo inédito, o IF detectou 50,7% e as regras 41,7%, mas os
   acertos se dividem: 20 cenários só o IF, 15 só as regras. Não há regra própria para esse tipo
   (D34), mas a regra de volume pega 25 dos 60 cenários inéditos. Ela usa linhas lidas acima do
   máximo do usuário, e a leitura atípica às vezes passa desse máximo. Essa contagem é uma
   conferência descritiva, feita depois do teste.
   - A vantagem do IF no tipo inédito, vista na semente 42 (D46: 4 cenários só do IF, nenhum só
     das regras), não se sustentou: era variação de uma simulação.
   - O que se sustenta é a complementaridade: a união detectou 76,7% [68,0; 85,3] dos cenários
     inéditos. Isso é descritivo, porque não era uma hipótese.
5. **Diferenças descritivas:** o IF sozinho fica abaixo das regras em F1 (−12,8 [−16,2; −9,3]) e
   em cenários detectados (−4,5 [−7,9; −1,3]).

**D54 — Ablação de atributos e o custo de dispensar o `auto_explain`.** É exploratória (D52),
usa só treino e validação e não muda o modelo.
- **Comando:** `python tasks.py ablation --exp-id sim-s42-28d__w5m__ne200-ms1024-mf0.5-log1`.
- **Saída:** `results/ablacao/<exp_id>/`, com `ablacao.md`, as tabelas e a figura
  `ablacao_grupos`.
- **Desenho:** 8 simulações × 5 sementes de ajuste. Δ é a variante menos o conjunto completo,
  em pontos; o intervalo é t de 95% entre as simulações.

*IF sem cada grupo* (completo: F1 64,9, PR-AUC 0,592, cenários 73,0%):

| Grupo retirado | Δ F1 | Δ PR-AUC | Δ cenários | Pior em (F1) |
|---|---:|---:|---:|---:|
| relativos ao histórico (z, raridade da hora, novidade) | −17,0 [−19,4; −14,7] | −0,201 | −4,8 [−8,5; −1,2] | 8 de 8 |
| horário | −10,9 [−12,7; −9,1] | −0,129 | −1,6 [−5,4; +2,3] | 8 de 8 |
| novidade | −2,6 [−4,2; −1,0] | −0,029 | −4,0 [−5,2; −2,9] | 8 de 8 |
| origem | −0,9 [−2,6; +0,9] | −0,012 | −2,2 [−4,8; +0,4] | 6 de 8 |
| sem `auto_explain` (linhas e tabelas) | +0,1 [−1,3; +1,5] | +0,017 | −9,6 [−12,7; −6,6] | 5 de 8 |

*Sem `auto_explain`, o sistema inteiro.* As regras perdem `volume` e `dml_volume`; o IF perde
o grupo; a união junta as duas versões reduzidas.

| Detector | F1 completo → sem | Cenários completo → sem |
|---|---:|---:|
| IF ajustado | 64,9 → 65,0 | 73,0 → 63,3 |
| Regras | 83,2 → 77,1 | 76,4 → 52,5 |
| IF ∪ regras | 75,2 → 73,0 | 85,3 → 70,2 |

A perda está em dois tipos (cenários detectados pela união, %):
- `volume_alto`: 89,0 → 35,5;
- `dml_incomum`: 69,5 → 32,5.

Os demais ficam iguais, com variação de até 1 ponto:
- `falha_auth`: 98,3 → 98,2;
- `sem_permissao`: 100 → 100;
- `fora_horario`: 98,5 → 99,5;
- `rajada`: 56,7 → 55,8.

*Interpretação:*
1. **Os atributos relativos ao histórico de cada usuário são o núcleo do IF.** Sem eles, o F1
   cai 17 pontos em todas as simulações. Isso sustenta o desenho da D29: comparar o usuário
   consigo mesmo, e não com uma média geral. O horário vem em seguida (−10,9).
2. **A novidade (D45) contribui pouco, mas sempre:** pior nas 8 simulações. A origem (IP) não
   tem efeito mensurável, porque as três redes simuladas dão pouca variação de origem.
3. **Sem `auto_explain`, o F1 do IF não muda, mas a cobertura cai.** O IF compensa no F1
   sinalizando outras janelas. Mas a detecção de volume alto pelo IF cai de 80,7% para 35,5%, e
   a de DML incomum, de 46,7% para 32,5%. São justamente os casos de extração de dados e de
   alteração em massa.
4. **Recomendação prática.** Manter o `auto_explain` (com `log_analyze` e `log_timing = off`,
   D12) quando extração de dados e DML em massa importam. Os ~10% de latência compram cerca de
   15 pontos de cobertura da união. Sem ele, o SACLA continua cobrindo autenticação,
   permissão, horário e rajada no mesmo nível.
   - O `auto_explain.sample_rate` explicaria só uma fração dos comandos de cada sessão. A
     documentação oficial confirma o parâmetro
     (https://www.postgresql.org/docs/18/auto-explain.html).
   - Isso baratearia o custo, mas subestimaria as linhas lidas. Não foi avaliado.
5. **Limite:** o F1 de cada variante usa o melhor limiar da própria validação, o que é
   otimista. Por isso a comparação vale entre variantes, e não como estimativa de desempenho.

## 13. Tráfego normal não estacionário (Fase 8)

**D55 — Pré-registro: mudanças legítimas de rotina.** Escrito e versionado ANTES de qualquer
simulação com deriva. No `git log`, este commit vem antes do primeiro resultado com deriva.

*Motivação.* A ameaça à validade que mais pesava (metodologia, seção 11) era o tráfego
regular demais. Os usuários repetem a mesma rotina por quatro semanas, o que favorece regras
de "máximo do usuário" e de "hora inédita". A Fase 8 cria um cenário adicional em que a rotina
muda de forma legítima. Ele não substitui os resultados anteriores, e o modelo continua
congelado (D46).

*Catálogo de mudanças* (`config/drift.yaml`). Foi fixado pelo realismo e não será ajustado
depois de ver os detectores. A coluna "afeta" diz, antes de qualquer dado, que detector cada
mudança deve atingir, para mostrar que o desenho não favorece um lado.

| Mudança | Quem e quanto | Afeta no IF | Afeta nas regras |
|---|---|---|---|
| Troca de turno (manhã ↔ tarde) | 2 atendentes, permanente | hora, raridade da hora | `hora_inedita` |
| Férias | 2 entre atendentes, gerentes e analistas, 7 a 9 dias | histórico menor | — |
| Pico de movimento (1,5× a 2,5× a taxa) | 2 entre atendentes e serviço web, 3 a 7 dias | comandos | `rajada` |
| Crescimento (+10% de taxa por semana) | serviço web, permanente | comandos | `rajada` |
| Home office (50% externa) | 2 entre gerentes e analistas, permanente | IPs, IP inédito | — |
| Nova rotina (relatório semanal em `city`, `country` e `store`) | 1 analista, permanente | tabelas e formatos inéditos | talvez `volume` |
| Plantão num sábado | 1 gerente, 1 dia | fim de semana, hora | `hora_inedita` |

- **Início de cada mudança:** sorteado entre os dias 8 e 27. Cerca de 1/3 começa no treino,
  1/3 na validação e 1/3 no teste.
- **Sem sobreposição:** duas mudanças temporárias do mesmo usuário (férias, pico, plantão) não
  se sobrepõem, porque um pico durante as férias não teria efeito.
- **Sorteio independente:** cada mudança tem gerador próprio (`"{semente}:drift:{mudança}"`) e
  não consome o gerador do tráfego normal nem o das anomalias.
- **Rótulos:** as janelas afetadas continuam **normais** (rótulo 0). O plano sorteado vai para
  `drift.csv`, só para a análise. Ele não entra nos eventos do executor, no log nem nos
  atributos.
- **Anomalias "fora do horário":** respeitam a rotina do dia (turno novo, plantão, ausência).
  Um acesso durante as férias conta como fora do horário.
- **Sem `--drift`, nada muda.** A agenda gerada (eventos e manifesto) tem o mesmo hash SHA-256
  com o código do `master` e com o desta fase (sementes 42 e 606, 28 dias, pools sintéticos).
  Um teste (`tests/test_drift.py`) também garante isso.

*Simulações, pareadas por semente.* Cada uma das 10 sementes é simulada sem e com deriva
(`sim-s{semente}-28d` e `sim-s{semente}-28d-deriva`):
- 101, 202, 303, 404 e 505: as confirmatórias da Fase 7, que já têm a versão sem deriva;
- 606, 707, 808, 909 e 1010: novas.
A mesma semente dá o mesmo tráfego até a primeira mudança. Depois, o tráfego do usuário
afetado e a posição de parte das anomalias mudam. O par controla a semente, não cada evento.

*Protocolo:* o mesmo da robustez (D36). A configuração `ne200-ms1024-mf0.5-log1` e as regras
ficam congeladas; em cada simulação, só o limiar vem da validação dela, e o teste é usado uma
vez.

*Hipóteses* (`drift.hypotheses` em `config/model.yaml`). Testes bicaudais, α = 0,05, Holm
sobre as duas:
- **H4 (principal): a perda de F1 com deriva difere entre o IF ajustado e as regras.**
  - Medida, por semente: Δ = [F1 do IF com − sem] − [F1 das regras com − sem], com o F1 do
    IF como média das 10 sementes do modelo.
  - Teste t pareado nas 10 sementes, com a simulação como unidade. Inclui a variação entre
    simulações, que o bootstrap da Fase 7 não incluía.
  - Expectativa: o IF perde menos (Δ > 0). Os atributos relativos ao histórico (D54)
    comparam o usuário consigo mesmo, e o limiar do IF vem de uma validação que já pode
    conter parte da deriva.
  - Há incerteza real nessa expectativa: home office e nova rotina atingem só o IF.
- **H5: com deriva, IF ∪ regras ainda detecta mais cenários que as regras.**
  - Repete H1 (D53) no agregado das 10 simulações com deriva.
  - Teste: McNemar exato, com a maioria das sementes do modelo.

*Descritivo (sem teste):*
- precisão, recall, F1 e cenários detectados, com e sem deriva, por detector, com intervalos
  de 95% por bootstrap (como na D52);
- diferença das diferenças também para precisão e cenários detectados;
- **alarmes falsos por mudança:** fração das janelas normais de teste afetadas por cada
  mudança (usuário e período no `drift.csv`) que cada detector sinaliza;
- a taxa de alarme falso nas janelas não afetadas, como referência.

*Comando:* `python tasks.py drift --exp-id sim-s42-28d__w5m__ne200-ms1024-mf0.5-log1`, com
saída em `results/deriva/<exp_id>/`. Ele simula os pares que faltam e depois avalia.

*Compromisso:*
- os resultados são relatados como saírem;
- nenhuma mudança do catálogo é ajustada depois de ver detectores;
- durante o desenvolvimento, as simulações de conferência do gerador só verificaram a
  validade da simulação, nunca saídas de detector.

**D56 — Resultados com tráfego não estacionário.** O protocolo do pré-registro (D55) foi
seguido: `python tasks.py drift --exp-id sim-s42-28d__w5m__ne200-ms1024-mf0.5-log1`. A saída
está em `results/deriva/<exp_id>/`:
- `deriva.md`, `hypotheses.csv`, `drift_losses.csv`;
- `false_alarms_by_change.csv` e `drift_plans.csv`;
- `janelas/` e `figuras/`.

*Simulações.* As 15 novas (10 com deriva e as 5 sem deriva que faltavam) passaram em todas as
verificações:
- cada uma com 266 cenários coerentes com o log;
- retime correto;
- conferência com o executor aprovada;
- nenhum erro inesperado.

Contaminação do teste:
- com deriva, de 7,0% a 8,3%; nas férias há menos janelas normais, o que eleva a fração;
- sem deriva (sementes 606 a 1010), de 6,85% a 7,3%.

Houve 110 mudanças sorteadas, 11 por simulação.

- **Falha refeita:** a simulação sem deriva da semente 1010 parou no evento 106.478 de
  108.078. O container não conseguiu resolver o nome `db-externa` (DNS interno do Docker).
  - O banco não reiniciou (0 reinícios, sem falta de memória), e o código dessa simulação é o
    mesmo do `master`.
  - Pela regra do pré-registro, a mesma semente foi refeita e passou. Nenhuma semente foi
    trocada.
- **Conferência:** as simulações sem deriva da Fase 7 (101 a 505), reavaliadas, reproduziram
  os números publicados (diferença máxima de 1,1·10⁻¹⁶).
- **Ajuste no relatório, depois do primeiro resultado:** a definição de "janela afetada"
  pré-registrada deixa as férias sem nenhuma janela, porque o usuário não acessa o banco. O
  relatório e a figura quebravam com a taxa indefinida. Agora a tabela mostra "—", a figura
  omite a linha e a legenda explica por quê. A definição não mudou.

*Hipóteses* (10 sementes; Holm sobre as duas):

| | Medida | IF ou união | Regras | Diferença [IC 95%] | p | p (Holm) | Resultado |
|---|---|---:|---:|---:|---:|---:|---|
| H4 | perda de F1 com deriva (com − sem), IF × regras | −1,7 | −15,9 | +14,2 [5,8; 22,5] | 0,0039 | 0,0039 | confirmada |
| H5 | cenários detectados com deriva, IF ∪ regras × regras | 86,1 | 74,4 | +11,8 [10,3; 13,3] | 1,3·10⁻⁵⁷ | 2,5·10⁻⁵⁷ | confirmada |

Em H5, os discordantes foram 190 cenários só da união e 0 só das regras.

*Perda de cada detector* (média nas 10 sementes, intervalo t de 95%; %):

| Detector | F1 sem → com | Precisão sem → com | Cenários sem → com |
|---|---:|---:|---:|
| IF ajustado | 66,2 → 64,5 (−1,7 [−4,1; +0,7]) | 75,6 → 72,1 | 70,0 → 71,0 |
| IF sem rótulos | 41,2 → 37,8 (−3,4 [−6,8; −0,0]) | 70,0 → 64,6 | 36,8 → 36,1 |
| Regras | 80,0 → 64,1 (−15,9 [−23,7; −8,1]) | 94,0 → 61,7 | 74,7 → 74,4 |
| IF ∪ regras | 79,6 → 65,3 (−14,2 [−21,5; −7,0]) | 79,2 → 56,7 | 85,4 → 86,1 |

*Alarmes falsos nas janelas normais de teste afetadas por cada mudança* (%; entre parênteses,
a parte de todos os alarmes falsos do detector com deriva que cai nessas janelas):

| Mudança | Janelas | IF ajustado | Regras | IF ∪ regras |
|---|---:|---:|---:|---:|
| troca de turno | 5.026 | 3,8 (24%) | **32,5 (91%)** | 33,7 (72%) |
| pico de movimento | 1.405 | 11,0 (19%) | 10,0 (8%) | 14,9 (9%) |
| plantão | 340 | 4,3 (2%) | 0,0 | 4,3 (1%) |
| nova rotina | 1.791 | 2,9 (6%) | 0,2 | 2,9 (2%) |
| home office | 4.217 | 2,5 (13%) | 0,5 (1%) | 2,7 (5%) |
| crescimento | 15.703 | 0,8 (16%) | 0,1 (0,5%) | 0,9 (6%) |
| férias | 0 | — | — | — |
| (janelas não afetadas) | 14.015 | 1,9 | 0,7 | 2,1 |

*Interpretação:*
1. **A deriva quase não afeta o IF.** O F1 cai 1,7 ponto, e o intervalo inclui zero. Os
   cenários detectados não mudam. Os atributos relativos ao histórico (D45, D54) comparam o
   usuário consigo mesmo. Quando a mudança começa no treino ou na validação, o histórico e o
   limiar já a incorporam em parte.
2. **As regras perdem 15,9 pontos de F1, quase todos de uma única mudança.** Na troca de
   turno, a regra `hora_inedita` dispara em toda janela de um horário nunca visto no treino. O
   resultado: 32,5% das janelas afetadas viram alarmes falsos, e elas respondem por 91% dos
   alarmes falsos das regras com deriva. A precisão cai de 94,0% para 61,7%.
   - Nas outras mudanças, as regras são tão ou mais robustas que o IF: crescimento 0,1%, home
     office 0,5%, nova rotina 0,2%, plantão 0%. A regra de hora não olha o dia da semana.
   - O IF sofre mais nas mudanças que só ele enxerga (home office, nova rotina, plantão), como
     previsto na D55, mas com taxas de 2,5% a 4,3%, próximas da sua taxa de base de 1,9%.
3. **H4 se confirma, mas depende sobretudo da troca de turno.** A conclusão honesta não é "o
   IF é mais robusto a qualquer mudança". É esta: regras de limiar fixo sobre o comportamento
   passado quebram quando a rotina muda de forma legítima, e o IF degrada de forma mais suave.
   O tamanho da perda das regras depende da frequência das trocas de turno, um parâmetro do
   catálogo: 2 de 4 atendentes num mês é muito.
4. **A união herda a fragilidade das regras:** precisão de 79,2% para 56,7%. Ela continua
   cobrindo mais cenários (H5), porque a deriva gera alarmes falsos, não perda de detecção.
   Na prática, uma regra de horário precisa de manutenção quando a escala muda, por exemplo
   reaprender as horas do usuário depois de uma troca confirmada na triagem. O IF não precisa
   disso para manter o F1.
5. **Mesmo autor:** o mesmo autor desenhou as mudanças, as regras e o modelo. A tabela "afeta"
   da D55, escrita antes, mostra que o catálogo também tinha mudanças desfavoráveis ao IF. Elas
   de fato o afetaram, mas pouco.

## 15. Correções pedidas pela banca (Fase 11)

A seção 14 e a D57 estão na branch `fase-10-apresentacao`, ainda não integrada.

**D58 — Recomendações da banca aplicadas ao artigo.** A banca fez seis recomendações. Todas as
mudanças estão em `docs/` (artigo, diagrama e este registro). Não houve simulação, treino ou
nova consulta ao teste: os números novos foram lidos de resultados já versionados.

1. **ABNT.** Mudou só o que depende do autor. O que vem do modelo do curso foi deixado para o
   orientador decidir (lista em `docs/REVISAO-BANCA.md`).
   - **Citações (NBR 10520:2023).** Entre parênteses: "(Bertino; Sandhu, 2005)". Na narrativa:
     "Bertino e Sandhu (2005)".
     - O modelo do curso trocou, no `abntex2cite.sty`, o rótulo do `\cite` de IMPL para EXPL.
       Com isso saía "(Bertino e Sandhu, 2005)". As duas linhas voltaram a IMPL, como no
       abnTeX2 original.
     - O estilo `(Author, YEAR)` do `abntex2-alf.bst` deixa o rótulo IMPL em caixa mista. Ele é
       ligado por uma entrada `@ABNT-options{sacla-cite-style}` no `referencias.bib`.
     - A entrada pronta (`abnt-cite-style=AuthorYEAR`, do `abntex2-options.bib`) falhou. O
       BibTeX compara chaves sem distinguir maiúsculas. Saída: "Repeated entry---line 11 of
       file abntex2-options.bib".
   - **Referências (NBR 6023:2018).**
     - Sem o backref ("Citado N vezes nas páginas...") e com o endereço eletrônico sem `< >`.
     - Eventos: "In: NOME DO EVENTO, n., ano, local. Proceedings [...]. Local: Editora, ano.
       p.". Número, local e editora de cada evento conferidos em busca na web (DBLP, Springer,
       Crossref):
       - ICDM 2008: 8.ª, Pisa, IEEE Computer Society;
       - RAID 2010: 13.ª, Ottawa, Springer, LNCS 6307;
       - EDBT 2013: 16.ª, Genoa, ACM;
       - S&P 2010: 31.ª, Oakland, IEEE Computer Society.
     - "Los Alamitos", lugar das duas editoras IEEE Computer Society, vem do selo editorial dessa
       sociedade. A busca não o confirmou para esses volumes. Se o orientador preferir, troque por
       "[S. l.]".
     - Lei com ementa e "Brasília, DF: Presidência da República, 2018".
     - "[S. l.]" na grafia de 2018.
     - Artigos com número de artigo como "n. 3, art. 15".
     - Série no fim (Lecture Notes in Computer Science, v. 6307).
   - **Outros pontos:**
     - palavras-chave com nomes próprios em maiúscula (NBR 6028:2021);
     - códigos com título acima e fonte abaixo (NBR 14724). Cada código fica num bloco que não
       se parte entre páginas: o float `blococodigo` no corpo (`\newfloat` do memoir, como o
       quadro do modelo) e uma `minipage` no Apêndice D, onde o float deixava um código por
       página;
     - *recall* em itálico;
     - no sumário, a declaração de IA e os apêndices como no texto ("APÊNDICE A – ...").
2. **Desvio-padrão da Tabela 2.** É o desvio-padrão amostral, com divisor n − 1, nas dez
   sementes do modelo (`evaluation_seeds` em `config/model.yaml`; `std()` do pandas, que usa
   `ddof=1`).
   - Conferido em `tables/test_seeds.csv`: no F1, 0,0195 com n − 1 e 0,0185 com n. A tabela
     mostra 2,0, logo o divisor é n − 1.
   - O texto ganhou a equação do desvio (Equação 6 depois do item 6) e o Apêndice C, com os
     valores de cada semente, gerados do mesmo CSV.
   - O "67,2 ± 1,6" da robustez é outra conta: o desvio entre as três simulações, cada uma
     resumida pela média das dez sementes (`robustness_summary.csv`).
3. **Arquitetura dos testes.** Nova subseção "Arquitetura do ambiente de testes", com:
   - o Quadro 5: hardware, mais o núcleo e as versões dos pacotes registrados em `env.json`
     pelo experimento;
   - a Figura 2: função `arquitetura` em `docs/monografia/diagramas.py`, convertida para RGB.
4. **Termo de uso de IA.**
   - A declaração foi refeita pela orientação do modelo da UNIJUÍ: ferramenta, versão,
     finalidade e etapas.
   - Ela entrou no sumário, e a Metodologia agora nomeia a ferramenta.
   - Pendente: o modelo de termo da coordenação, se houver.
5. **Partes do texto com marcas de IA.** Não foram reescritas pelo assistente. A lista dos
   trechos está em `docs/REVISAO-BANCA.md`, para o autor reescrever.
6. **Perguntas não respondidas na banca.** Lista do autor: F1, dados da ferramenta, partes do
   código, funcionamento do laboratório e do SACLA, arquitetura e por que um dia de fora. O que
   entrou no artigo:
   - **F1:** matriz de confusão e Equação 3 no Referencial; nos Resultados, o F1 calculado com as
     contagens da semente 0 (213 VP, 82 FP, 124 FN, de `tables/test_seeds.csv`) e das regras
     (231, 8, 106, de `tables/test_comparison.csv`), e a acurácia de cada um (95,6%, 97,6% e
     92,8% para quem nunca alerta).
   - **Laboratório:** as seis etapas do `simulate`, com os números de
     `results/simulacao/sim-s42-28d/simulation_report.json`, e o Código 1
     (`_poisson_actions`, de `simlab/behavior.py`).
   - **SACLA e arquitetura:** os cinco módulos, os comandos `fit` e `score` e a Figura 3
     (função `arquitetura_sacla` em `docs/monografia/diagramas.py`, convertida para RGB). As
     setas tracejadas foram conferidas nos imports: `simlab`, `evaluation` e `dashboard` importam
     o `sacla`, e o `sacla` não importa nenhum dos três (`tests/test_architecture.py`).
   - **Dados da ferramenta:** Quadro 7. Linhas contadas com `wc -l` em `src/sacla/*.py`
     (3.029 no total; 886 do monitor e do `store.py`).
   - **Código:** Código 2 (treino, limiar e pontuação) e Apêndice D (Códigos 4 a 7). São trechos
     reais, resumidos e reformatados, com os nomes do código.
   - **Do log ao alerta (Quadro 8):** a janela de 23/03, 1h25, do `analista_02` (episódio 2 do
     relatório, escore 0,6136, posição 65). A linha do log, o evento (16 linhas, seis tabelas) e
     os escores das duas janelas do cenário 82 (0,6136 e 0,5129; limiar 0,5332) foram lidos do
     log remapeado, de `extract_events` e de `scores/test_scores.parquet`. É uma leitura
     descritiva de resultados já versionados: nada foi ajustado com ela.
   - **Por que um dia de fora:** contagem nova, feita só nas 9.109 janelas de treino de
     `data/features/sim-s42-28d/w5m.parquet`. Janelas com IP inédito: 0 com a própria janela no
     histórico (v1), 1 deixando só a janela de fora e 83 deixando o dia (o valor guardado no
     conjunto). As 83 são 77 do `gerente_02` em 09/03 (um dia inteiro pela rede externa), 5 do
     cenário de treino 243 e 1 do cenário de treino 78. Para tabelas, 2 nos dois modos. A rede de
     um usuário interativo é sorteada uma vez por dia (`interactive_day` em
     `simlab/behavior.py`), e os turnos terminam antes da meia-noite (`config/profiles.yaml`).
7. **Limite de 35 páginas.** Orientação recebida depois da banca: o artigo não pode passar de
   35 páginas. Com os itens 1 a 6, o PDF tinha 49.
   - **Interpretação:** total do PDF, com as 11 páginas pré-textuais fixas do modelo e as
     referências. É a leitura mais segura. Nem o modelo do curso (README, `main.tex`,
     `template-tutorial.pdf`) nem o repositório dele trazem limite de páginas.
   - **Corte:**
     - os quatro apêndices saíram do PDF. O bloco `apendicesenv` está comentado no `main.tex`, e
       os arquivos continuam em `apendices/`. O conteúdo está no repositório:
       `docker/postgres/sacla.conf`, a seção "Reproduzir o experimento" do `README.md`,
       `tables/test_seeds.csv` e `src/`;
     - saíram também oito figuras (fluxo, comparação dos detectores, cenários IF × regras,
       detecção por tipo e intensidade, diferenças confirmatórias, alarmes na deriva, relatório
       e painel);
     - três tabelas (confirmatório, ablação e deriva), com os números principais passados para o
       texto;
     - o código do processo de Poisson;
     - frases de transição e detalhes.
   - **Renumeração:** as Figuras 2 e 3 dos itens 3 e 6 passaram a ser as Figuras 1 e 2, e os
     Códigos 2 e 3 viraram os Códigos 1 e 2.
     - Os dez valores do F1 por semente (item 2) passaram do Apêndice C para o parágrafo do
       desvio-padrão.
     - O diagrama do ambiente não cita mais o Apêndice A: a caixa do banco diz "jsonlog e
       auto_explain".
   - **Referências:** `goldstein2016` ficou sem citação e o BibTeX não a lista. São 26
     referências no PDF, de 27 entradas no `.bib`.
   - **Verificação contínua:** o `docker/latex/compilar.sh` imprime "ATENÇÃO: N páginas, acima
     do limite de 35" quando o PDF passa do limite. Com limite 30, a mensagem saiu, como
     esperado.
   - **O que não mudou:** nenhum número, resultado ou conclusão. Não houve simulação, treino
     nem nova consulta ao teste. Os trechos condensados pelo assistente estão listados em
     `docs/REVISAO-BANCA.md` (seção 7), para o autor reescrever.
8. **Correções mecânicas da revisão completa.** Uma releitura do artigo inteiro encontrou 32
   pontos, listados em `docs/REVISAO-BANCA.md` (seção 8). Quatro são de forma e foram aplicados;
   os outros mexem na redação e ficaram com o autor.
   - **Letras do ano na lista de referências.** As duas páginas da documentação do PostgreSQL
     têm o mesmo autor e o mesmo ano. O `abntex2-alf.bst` (v-1.9.7, TeX Live 2022) põe a letra só
     no rótulo da citação: `format.date` imprime o campo `year` como está, e a letra
     (`extra.label`) só entra em `label` e `year.label`. A NBR 6023 pede a letra também na lista.
     Com `year = {2025a}` e `{2025b}` no `.bib`, a lista imprime as letras. O estilo não
     acrescenta uma segunda letra, porque os rótulos de ano já diferem.
   - **Siglas.** "p.p." saiu da lista, porque não aparece no texto. PCA entrou (Quadro 1), e o
     Referencial passou a indicar a sigla ao lado de "análise de componentes principais". Outras
     siglas usadas no texto não entraram: a página de siglas comporta mais 4 itens. Com 5, a
     lista passa para uma segunda página, e o PDF teria 36 (teste numa cópia, com duas passadas
     do pdflatex).
   - **Título ABSTRACT sozinho no pé da página.** O `\imprimirpaginaresumos` do `unijui.sty` põe
     o *abstract* logo abaixo do resumo. Em vez de alterar o modelo, o `main.tex` insere, com
     `\patchcmd`, um `\needspace{6\baselineskip}` (do memoir) antes do resumo em inglês. O
     *abstract* vai para a página seguinte só quando faltam linhas, e o total de páginas não
     muda, porque o capítulo 1 já começava em página nova. Se o ajuste falhar, o LaTeX emite
     um aviso.
   - **Equação 4.** "max(1,4826 · MAD; 1)": ponto e vírgula entre os argumentos, porque a vírgula
     decimal confundia a leitura.
9. **Os outros pontos da revisão completa.** A pedido do autor ("faça tudo que falta"), os pontos
   restantes da seção 8 de `docs/REVISAO-BANCA.md` entraram no artigo, dentro das 35 páginas. A
   tabela de lá diz, item por item, o que mudou e onde.
   - **Redação.** Os trechos que a banca apontou como de IA não foram reescritos para "soar
     humanos": a banca pediu a revisão do autor, e uma reescrita do assistente seria mais texto
     de IA. Só mudaram os que tinham erro de conteúdo ou precisavam caber:
     - a resposta ao problema de pesquisa, que dizia "sim";
     - "imbatíveis", nos Resultados e na Discussão;
     - as contribuições.

     O texto novo também é do assistente e está listado para o autor reescrever.
   - **Números novos no texto, todos de arquivos versionados:**
     - p95 e média da latência:
       `results/ambiente/bench_auto_explain__n1000x5_seed20260302.md`. A mediana foi de 790,3 µs
       sem registro, 821,9 µs só com o log de comandos e 865,2 µs com o `auto_explain`. O p95 foi
       de 2.235,6 para 2.995,4 µs, e o log, de 539,2 para 10.079,0 bytes por comando;
     - log da simulação: 427.011.802 bytes para 107.909 comandos, cerca de 4 KB por comando
       (`results/simulacao/sim-s42-28d/simulation_report.json`);
     - deriva da combinação e pico de movimento: `results/deriva/.../deriva.md`;
     - alertas com atributo raro: 280 dos 295 alertas do teste (94,9%) no
       `relatorio/alertas.csv` do experimento; os 15 restantes recebem a mensagem genérica.
   - **Prevalência.** Uma conta descritiva sobre `tables/test_seeds.csv`, sem treino nem nova
     consulta ao teste. Para cada semente, com a sua taxa de acerto *r* e a de alarme falso *f*:
     precisão = *r*·π / (*r*·π + *f*·(1 − π)), com π = 0,7229%, um décimo dos 7,2287% do teste.
     - IF: média por semente de 0,238 (0,230 com as médias da Tabela 2), contra 0,765 no teste.
     - Regras: *r* = 0,685 e *f* = 8/4.325 = 0,00185, o que dá 0,730, contra 0,967.

     O texto diz "cerca de 24%" e "73%". Não há script versionado: a conta tem uma linha e está
     aqui.
   - **Referências novas, conferidas no Crossref e na página da editora:**
     - `sallam2019`: Sallam e Bertino, "Techniques and systems for anomaly detection in database
       systems", em *Policy-based autonomic data governance* (Springer, LNCS 11550,
       p. 113–133), DOI 10.1007/978-3-030-17277-0_7;
     - `le2021`: Le e Zincir-Heywood, *IEEE TNSM* 18(2), p. 1152–1164, DOI
       10.1109/TNSM.2021.3071928. Fica no `.bib` sem citação, porque não coube.

     A frase sobre Goldstein e Uchida (2016) não voltou: ela não justificava a escolha do IF, e
     a conclusão que atribuía ao artigo não foi conferida no original.
   - **Endereço do repositório.** O remoto `danielhennig/TCC-0.1` redireciona para
     `danielhennig/SACLA-Sistema-de-Analise-Comportamental-de-Logs-de-Acesso`, que é público. A
     API do GitHub dá a `master` remota no commit 8aaa99f, o mesmo da `master` local. A
     Apresentação usa `\href` com `\allowbreak`: dentro do argumento de `\textoapresentacao`, o
     `\url` não quebrava a linha (83 pt a mais).
   - **Siglas.** Entraram CERT, CSV, HTML, IA, NVMe, RAM, SSD, UTC, WSL e YAML (31 no total).
     Com `\itemsep` 0, a lista ainda passava para uma segunda página, porque a lista `symbols`
     do memoir copia `\parsep` para `\parskip` e o documento usa 0,2 cm. Com `\parsep` e
     `\parskip` de 0,1 cm dentro da lista, as 31 cabem em uma página, e o espaçamento das linhas
     continua 1,5.
   - **Quebra antes dos títulos.** O memoir põe `\addpenalty\@secpenalty` (−300) antes de cada
     título. Com `\raggedbottom`, o LaTeX preferia quebrar antes de um título e deixava em branco
     o fim da página anterior (um terço da página 26). Com `\@secpenalty=0`, a página é
     preenchida. O título continua preso ao texto que o segue, porque essa regra vem da
     penalidade depois do título, que não mudou.
   - **Fonte dos códigos.** `\ttfamily\footnotesize`, o mesmo corpo da fonte reduzida dos quadros
     e tabelas; antes, `\small`.
   - **Cortes para caber.** Frases de roteiro e repetições do Desenvolvimento; a terceira decisão
     e a ferramenta de apoio foram condensadas, e as Considerações finais também. A lista está na
     seção 8 de `docs/REVISAO-BANCA.md`. Nenhum número, resultado ou conclusão mudou, a não ser os
     que os itens corrigem.
10. **Redação, banca e limite (decisões do autor, 19/12/2026).**
    - **Banca:** Prof. Gerson Battisti, em 16/12/2026, às 19h10. A folha de aprovação mostra o
      nome e "Santa Rosa/RS, 16 de dezembro de 2026"; o modelo não imprime a hora.
    - **Trechos com marcas de texto gerado.** O autor pediu que o assistente os reescrevesse na
      sua voz. Isso substitui a decisão do item 9 de deixar a reescrita com o autor. Saíram, no
      artigo inteiro:
      - as enumerações anunciadas ("três partes", "cinco módulos", "A primeira... A segunda...",
        "são cinco");
      - os contrastes prontos ("não X, mas Y");
      - os dois-pontos que entregavam a conclusão;
      - os adjetivos de efeito ("imbatíveis", "degrada de forma mais suave", "compram").

      Números, remissões, citações e conclusões ficaram iguais.
    - **Declaração de IA.** Na voz do autor, sem a nota de conferência. Continua declarando as
      mesmas etapas: implementação, execução dos comandos, verificação das referências, e redação e
      revisão do texto. "Versões preliminares" virou "redação e revisão", porque o texto final
      também passou pela ferramenta. Continua dizendo que as decisões de projeto são do autor.
    - **Limite de 35 páginas.** O autor confirmou a leitura do item 7: 35 páginas no total do
      PDF.
    - **Sigla no resumo.** A NBR 6028 pede que a sigla seja definida na primeira vez que aparece
      no resumo, que é lido sozinho. O resumo passou a trazer "SACLA (Sistema de Análise
      Comportamental de Logs de Acesso)". O *abstract* traz o nome em português, em itálico, com
      a tradução. O resumo continua inteiro na página 10, e o *abstract*, na 11.
11. **Fórmulas explicadas (pedido do autor, 20/12/2026).** Uma releitura das equações achou
    símbolos sem definição. A F1 (Eq. 3) e o desvio (Eq. 6) já estavam bem explicados.
    - **Eqs. 1 e 2 (Referencial).** O tamanho da subamostra passou de $n$ para $\psi$, a notação
      de Liu, Ting e Zhou, para não se confundir com o número de janelas. Também ficaram
      definidos:
      - $h(x)$, como o número de arestas da raiz até a folha;
      - $c(\psi)$, como o caminho médio de uma busca malsucedida;
      - $H(i)$, com a aproximação $\ln(i) + 0{,}5772156649$;
      - $E(h(x))$, como a média nas árvores.

      Os três casos do escore ficaram explícitos: perto de 1, igual a 0,5 e bem abaixo de 0,5.
    - **Eq. 4 (desvio robusto).** Ganharam definição $\mathrm{med}_u$ e $\mathrm{MAD}_u$, ambos
      calculados nas janelas do histórico do usuário. Também foram explicados:
      - o fator 1,4826, que torna o MAD comparável ao desvio-padrão sob normalidade
        (`MAD_TO_SIGMA` em `src/sacla/features.py:41`);
      - o piso de 1 (`robust_scale_floor: 1.0`);
      - o uso de $\ln(1 + \text{linhas})$ no atributo de linhas (`np.log1p` em `_baseline`).
    - **Eq. 5 (raridade da hora).** A hora virou $j \in \{0, \dots, 23\}$, para não colidir com o
      $h(x)$ das árvores. Ficaram definidos $n_u(j)$ e $N_u$. A suavização de Laplace foi
      explicada (`hour_smoothing: 1.0`; `log((h + alpha)/(soma + 24*alpha))` e sinal negativo em
      `_baseline` e no cálculo da surpresa): com ela, uma hora nunca vista vale
      $\ln(N_u + 24)$, em vez de infinito.
    - **Escore do modelo.** O escore do SACLA é o oposto de `score_samples`, ou seja, o
      $s(x, \psi)$ da Eq. 2, com $\psi = 1.024$ (`max_samples: 1024` em `config/sacla.yaml`).
    - **Precisão com prevalência menor.** A estimativa de "um décimo da prevalência" ganhou a
      fórmula $R\pi/[R\pi + f(1 - \pi)]$, com $\pi = 0{,}72\%$ e $f = \mathrm{FP}/(\mathrm{FP} +
      \mathrm{VN})$. Os números do texto, cerca de 24% e 73%, não mudaram.
    - **Compensação das páginas.** O texto novo levou o PDF a 36 páginas. Para voltar a 35 com
      folga, foram cortadas palavras nos parágrafos depois da Tabela 3 e nas Considerações
      Finais, sem tirar nenhum número:
      - a frase da Discussão sobre a regra de "hora nunca vista", que repete o que o Tráfego não
        estacionário já mostra;
      - redundâncias de redação na ablação, no tráfego, na validade de conclusão e na abertura e
        nos objetivos das Considerações Finais;
      - "IF" no lugar de *Isolation Forest* em quatro pontos (a sigla já está na lista e é usada
        no capítulo 4).

Evidência:
- `python tasks.py artigo` gera 49 páginas (eram 41 antes do item 6), com um único aviso, o
  esperado da capa;
- depois do item 7, gera 35 páginas, com o mesmo aviso único e sem a mensagem de ATENÇÃO. No
  texto extraído do PDF:
  - nenhum "??" e nenhuma menção a apêndice;
  - Figuras 1 e 2, Quadros 1 a 8, Tabelas 1 a 3, Códigos 1 e 2 e Equações 3 e 6 citados;
  - a página 35 com folga de cerca de 4 linhas;
- o texto extraído do PDF tem citações com ";", nenhum "Citado", nenhum `<http` e nenhuma
  referência quebrada ("??");
- depois do item 8, o PDF continua com 35 páginas, com o mesmo aviso único da capa e sem
  "??". No texto extraído:
  - "2025a" aparece 4 vezes (3 citações e a referência) e "2025b", 2 vezes (1 citação e a
    referência), sem "2025aa";
  - a lista de siglas tem PCA e não tem "p.p.";
  - a Equação 4 sai como "max(1,4826 · MADu ; 1)".

  Nas páginas renderizadas, a página 10 termina no resumo e a 11 traz o título ABSTRACT e o
  *abstract* inteiro;
- `python tasks.py lint`: ruff e mypy sem problemas;
- depois do item 9, o PDF tem 35 páginas, com o mesmo aviso único da capa (Overfull de 12 pt) e
  sem a mensagem de ATENÇÃO; a última página tem folga de cerca de 44 pt. No texto extraído:
  - nenhum "??";
  - "Sallam e Bertino (2019)" no Referencial, e a referência sai como "SALLAM, A.; BERTINO, E.
    [...] In: CALO, S.; BERTINO, E.; VERMA, D. (Ed.). [...] Cham: Springer, 2019. p. 113–133.
    (Lecture Notes in Computer Science, v. 11550)";
  - o endereço do repositório na Apresentação.

  Nas páginas renderizadas, as 31 siglas cabem na página 7 (a 8 é o sumário), o endereço quebra
  num hífen do próprio nome na página 9 e os Códigos 1 e 2 (páginas 24 e 25) ficam inteiros;
- o pacote do Overleaf tem 32 entradas, com `main.tex`, `referencias.bib`, os capítulos, a
  declaração e os estilos;
- o `.bib` tem 29 entradas, 27 delas citadas (`brasil2018` com `\cite[art.~46]`); `goldstein2016`
  e `le2021` ficam sem citação e fora da lista;
- `python tasks.py lint`: ruff e mypy sem problemas; `python tasks.py test`: 206 testes
  passaram;
- depois do item 10, o PDF continua com 35 páginas, com o mesmo aviso único da capa, sem "??" e
  com folga de cerca de 44 pt na última página. Nas páginas renderizadas, a folha de aprovação
  (página 3) traz "Prof. Gerson Battisti / Membro da Banca", e a declaração (página 33) sai com
  o texto novo. A busca por "justamente", "imbatíve", "mais suave", "são cinco", "três
  elementos" e "A primeira/segunda/terceira" no texto corrido não acha mais nada; "A segunda"
  só aparece no Quadro 8 ("A segunda janela do cenário");
- depois do item 11, o PDF tem 35 páginas (o primeiro build com as fórmulas deu 36), com o
  mesmo aviso único da capa, sem "??" e com folga de cerca de 42 pt na última página. Nas
  páginas renderizadas:
  - a página 15 mostra a Eq. 1 como $c(\psi) = 2H(\psi-1) - 2(\psi-1)/\psi$ e a Eq. 2 como
    $s(x, \psi)$, com a constante de Euler–Mascheroni no texto;
  - a página 23 mostra a Eq. 5, $r_u(j) = -\ln[(n_u(j)+1)/(N_u+24)]$, e "o $s(x, \psi)$ da
    Equação 2, com $\psi = 1.024$".

  A busca por `hora $h$`, `n_u(h)`, `s(x, n)` e `c(n)` nos `.tex` não acha mais nada.
