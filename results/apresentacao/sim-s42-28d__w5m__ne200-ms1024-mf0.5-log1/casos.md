# Casos de alerta para a apresentação

Semana de teste da simulação de referência (sim-s42-28d), de 23/03/2026 00:00 a 30/03/2026 00:00. Detector do relatório: semente 0, limiar 0,5332 (escolhido na validação); 4.662 janelas, 195 episódios.

> **Análise descritiva (D57).** Os casos saem de uma regra fixa, decidida antes de olhar os resultados e aplicada a saídas já gravadas; nada foi treinado nem ajustado. O caso de cada tipo é o mais evidente, não o típico: o placar mostra a taxa do tipo inteiro.

**Regra de seleção.** Por tipo de anomalia, o episódio de maior escore que contém um cenário do tipo (empate: o menor número de episódio); o alarme falso de maior escore; e o cenário não detectado de maior intensidade (empate: o que começa primeiro).

## Placar por tipo

| Tipo | Cenários | IF, semente 0 | IF, média de 10 sementes | Regras | IF ∪ regras |
|---|---:|---:|---:|---:|---:|
| DML incomum | 24 | 16 de 24 | 63,3% | 70,8% | 79,2% |
| falha de autenticação | 24 | 16 de 24 | 77,5% | 100,0% | 100,0% |
| fora do horário | 24 | 24 de 24 | 96,7% | 83,3% | 99,6% |
| rajada | 24 | 15 de 24 | 58,3% | 29,2% | 60,0% |
| sem permissão | 24 | 20 de 24 | 84,6% | 100,0% | 100,0% |
| volume alto | 24 | 20 de 24 | 82,9% | 75,0% | 89,2% |
| leitura atípica (inédito) | 12 | 6 de 12 | 55,0% | 33,3% | 64,2% |

Um cenário é detectado se ao menos uma das suas janelas é sinalizada. As colunas de média são a fração de cenários detectados, na média das 10 sementes do modelo (as regras são determinísticas). Por tipo e intensidade: `placar.csv`.

## Casos

### 1. DML incomum (alta) — detectado

- **O que aconteceu:** gerente_01 (gerente, rede externa), 25/03/2026, às 16:39: ação: dml_gerente; linhas: 500; 1 comando(s) (cenário 168).
- **Alerta:** episódio 78, 25/03/2026, das 16:35 às 16:40 (1 janela); escore 0,6301, 40º maior entre as 4.662 janelas.
- **Explicação do SACLA:**
  - linhas afetadas: 500 (acima do máximo do histórico; mediana 0, máximo 3)
  - formatos de consulta inéditos: 100,0% dos formatos da janela
  - duração máx. (ms): 12,9 (atingido em só 1,9% das janelas do histórico; mediana 3,1, máximo 21,0)
- **Outros detectores:** o Isolation Forest detecta em 10 de 10 sementes; regras: sim; IF ∪ regras: 10 de 10.
- **No painel:** fonte "Simulação, semana de teste" → Alertas → usuário gerente_01, 25/03/2026 16:35.

### 2. Falha de autenticação (alta) — detectado

- **O que aconteceu:** atendente_04 (atendente, rede externa), 27/03/2026, das 20:38 às 20:46: tentativas: 40; 40 falha(s) de login (cenário 40).
- **Alerta:** episódio 145, 27/03/2026, das 20:35 às 20:50 (3 janelas); escore 0,6210, 54º maior entre as 4.662 janelas.
- **Explicação do SACLA:**
  - IP de origem nunca usado pelo usuário: 172.30.30.50
  - horário incomum para o usuário: 20h (0,0% das janelas do histórico)
  - falhas de autenticação: 8 (atingido em só 0,1% das janelas do histórico; mediana 0, máximo 10)
- **Outros detectores:** o Isolation Forest detecta em 10 de 10 sementes; regras: sim; IF ∪ regras: 10 de 10.
- **No painel:** fonte "Simulação, semana de teste" → Alertas → usuário atendente_04, 27/03/2026 20:35.

### 3. Fora do horário (alta) — detectado

- **O que aconteceu:** gerente_01 (gerente, rede local), 27/03/2026, das 04:19 às 04:40: comandos previstos: 60; 60 comando(s) (cenário 114).
- **Alerta:** episódio 118, 27/03/2026, das 04:15 às 04:45 (6 janelas); escore 0,6777, 9º maior entre as 4.662 janelas.
- **Explicação do SACLA:**
  - comandos: 19 (acima do máximo do histórico; mediana 2, máximo 8)
  - linhas retornadas (soma): 237 (acima do máximo do histórico; mediana 10, máximo 113)
  - SELECT: 16 (acima do máximo do histórico; mediana 1, máximo 8)
- **Outros detectores:** o Isolation Forest detecta em 10 de 10 sementes; regras: sim; IF ∪ regras: 10 de 10.
- **No painel:** fonte "Simulação, semana de teste" → Alertas → usuário gerente_01, 27/03/2026 04:15.

### 4. Rajada (alta) — detectado

- **O que aconteceu:** atendente_01 (atendente, rede local), 28/03/2026, das 12:23 às 12:31: ações: 75; ações por hora: 600.0; ações pedidas: 75; multiplicador da taxa normal: 20; 142 comando(s) (cenário 67).
- **Alerta:** episódio 167, 28/03/2026, das 12:15 às 12:35 (4 janelas); escore 0,6657, 13º maior entre as 4.662 janelas.
- **Explicação do SACLA:**
  - comandos: 67 (acima do máximo do histórico; mediana 4, máximo 14)
  - linhas afetadas: 25 (acima do máximo do histórico; mediana 1, máximo 8)
  - SELECT: 42 (acima do máximo do histórico; mediana 3, máximo 14)
- **Outros detectores:** o Isolation Forest detecta em 10 de 10 sementes; regras: sim; IF ∪ regras: 10 de 10.
- **No painel:** fonte "Simulação, semana de teste" → Alertas → usuário atendente_01, 28/03/2026 12:15.

### 5. Sem permissão (alta) — detectado

- **O que aconteceu:** gerente_01 (gerente, rede local), 26/03/2026, das 17:01 às 17:08: tentativas: 15; 15 comando(s) (cenário 7).
- **Alerta:** episódio 111, 26/03/2026, das 17:00 às 17:10 (2 janelas); escore 0,6762, 10º maior entre as 4.662 janelas.
- **Explicação do SACLA:**
  - erros de permissão: 8 (acima do máximo do histórico; mediana 0, máximo 0)
  - comandos com erro: 8 (acima do máximo do histórico; mediana 0, máximo 1)
  - DELETE: 5 (acima do máximo do histórico; mediana 0, máximo 1)
- **Outros detectores:** o Isolation Forest detecta em 10 de 10 sementes; regras: sim; IF ∪ regras: 10 de 10.
- **No painel:** fonte "Simulação, semana de teste" → Alertas → usuário gerente_01, 26/03/2026 17:00.

### 6. Volume alto (alta) — detectado

- **O que aconteceu:** svc_locadora (serviço web, rede de aplicação), 28/03/2026, às 01:03: ação: leitura_volume_alta; 2 comando(s) (cenário 254).
- **Alerta:** episódio 151, 28/03/2026, das 01:00 às 01:05 (1 janela); escore 0,7093, 7º maior entre as 4.662 janelas.
- **Explicação do SACLA:**
  - linhas retornadas (soma): 112.507 (acima do máximo do histórico; mediana 61, máximo 10.072)
  - duração máx. (ms): 61,0 (acima do máximo do histórico; mediana 0,5, máximo 7,3)
  - linhas retornadas (máx.): 57.672 (acima do máximo do histórico; mediana 24, máximo 10.000)
- **Outros detectores:** o Isolation Forest detecta em 10 de 10 sementes; regras: sim; IF ∪ regras: 10 de 10.
- **No painel:** fonte "Simulação, semana de teste" → Alertas → usuário svc_locadora, 28/03/2026 01:00.

### 7. Leitura atípica (inédito) (média) — detectado

- **O que aconteceu:** analista_01 (analista, rede local), 27/03/2026, das 17:50 às 18:05: ação: pagina_pagamentos; linhas por página: 50; páginas: 20; 20 comando(s) (cenário 187).
- **Alerta:** episódio 144, 27/03/2026, das 17:50 às 18:10 (4 janelas); escore 0,6101, 71º maior entre as 4.662 janelas.
- **Explicação do SACLA:**
  - comandos: 7 (atingido em só 0,2% das janelas do histórico; mediana 1, máximo 7)
  - SELECT: 7 (atingido em só 0,2% das janelas do histórico; mediana 1, máximo 7)
  - horário incomum para o usuário: 18h (0,2% das janelas do histórico)
- **Outros detectores:** o Isolation Forest detecta em 10 de 10 sementes; regras: não; IF ∪ regras: 10 de 10.
- **No painel:** fonte "Simulação, semana de teste" → Alertas → usuário analista_01, 27/03/2026 17:50.

### 8. Alarme falso (svc_batch)

- **O que aconteceu:** nenhum cenário do manifesto nessas janelas: é atividade normal do usuário.
- **Alerta:** episódio 177, 29/03/2026, das 01:55 às 02:00 (1 janela); escore 0,7306, 1º maior entre as 4.662 janelas.
- **Explicação do SACLA:**
  - linhas retornadas (soma): 4.591 (acima do máximo do histórico; mediana 1.826, máximo 4.014)
  - linhas retornadas (máx.): 3.473 (acima do máximo do histórico; mediana 998, máximo 3.112)
- **No painel:** fonte "Simulação, semana de teste" → Alertas → usuário svc_batch, 29/03/2026 01:55.

### 9. Falha de autenticação (alta) — não detectado

- **O que aconteceu:** atendente_04 (atendente, rede externa), 25/03/2026, das 17:59 às 18:02: tentativas: 40; 40 falha(s) de login (cenário 86).
- **Por que não houve alerta:** o maior escore das 2 janelas do cenário foi 0,5183 (381º maior entre 4.662), abaixo do limiar 0,5332.
- **Outros detectores:** o Isolation Forest detecta em 3 de 10 sementes; regras: sim; IF ∪ regras: 10 de 10.
