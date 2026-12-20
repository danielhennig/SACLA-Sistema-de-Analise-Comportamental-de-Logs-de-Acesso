# Correções pedidas pela banca

Situação de cada recomendação da banca no artigo (`docs/artigo/`), na branch
`fase-11-correcoes-banca`. O registro técnico está na D58 de `docs/decisoes.md`. Este arquivo
fica fora de `docs/artigo/` para não entrar no pacote do Overleaf.

| # | Recomendação da banca | Situação |
|---|---|---|
| 1 | Incluir termo de uso de IA conforme orientação da coordenação | **Feito.** Declaração no formato do modelo da UNIJUÍ (ferramenta, versão, finalidade e etapas), na voz do autor, e incluída no sumário; a Metodologia nomeia a ferramenta. Se a coordenação tiver um modelo próprio de termo, ele substitui o texto. |
| 2 | Rever o uso da IA em "partes" do texto | **Feito** (19/12/2026, a pedido do autor). Os trechos da seção 2 e as outras marcas de texto gerado (enumerações anunciadas, contrastes prontos, dois-pontos com a conclusão, adjetivos de efeito) foram reescritos no artigo inteiro, com os mesmos números (seção 9). |
| 3 | Incorporar a arquitetura usada nos testes | **Feito.** Subseção "Arquitetura do ambiente de testes", com o Quadro 5 (hardware e versões) e a Figura 1 (contêineres, redes e volumes). |
| 4 | Explicar como foi calculado o desvio-padrão da Tabela 2 | **Feito.** Parágrafo após a Tabela 2, com a Equação 6, a nota da tabela atualizada e os dez valores do F1, um por semente. |
| 5 | Incorporar as perguntas não respondidas na banca | **Feito.** As seis perguntas da sua lista entraram no texto (seção 5 abaixo), com a redação revista na seção 9. |
| 6 | Usar ABNT na formatação | **Feito no que depende do autor.** Detalhes e pendências abaixo. |

Depois das correções, o artigo foi reduzido a **35 páginas** (orientação recebida depois da
banca). O que saiu e o que foi condensado está na seção 7. A seção 8 traz a revisão completa do
artigo e o que foi corrigido. A seção 9 traz a revisão da redação e o que falta para a entrega.

## 1. Termo de uso de IA

- A declaração (`docs/artigo/declaracoes/declaracao-uso-ia.tex`) está na voz do autor: a
  ferramenta foi usada como apoio, a partir dos requisitos e das decisões do autor, na
  implementação, na execução dos comandos, na verificação das referências e na redação e
  revisão do texto, e o conteúdo foi revisado e validado pelos autores.
- Se a coordenação tiver um modelo próprio de termo (formulário, texto padrão ou local no
  trabalho), ele substitui ou complementa essa declaração.

## 2. Trechos com marcas de texto gerado por IA

Reescritos em 19/12/2026 (seção 9). As linhas abaixo são as da versão anterior e ficam como
registro.

### O que costuma denunciar texto gerado por IA

- **Enumeração anunciada:** "são cinco. A primeira... A segunda...", "três elementos:".
- **Contraste pronto:** "não prova X, mas é Y", "não por X, mas por Y".
- **Dois-pontos que revelam a conclusão** no fim da frase.
- **Adjetivos de efeito:** "imbatíveis", "de forma mais suave".
- **Ritmo uniforme:** frases do mesmo tamanho e a mesma estrutura em sequência.

### Onde aparecem

| Arquivo e linha | Trecho | Marca |
|---|---|---|
| `docs/artigo/main.tex:187` (resumo) e o *abstract* | "Conclui-se que o modelo não substitui regras simples, mas as complementa e degrada de forma mais suave" | contraste pronto e adjetivo de efeito |
| `docs/artigo/capitulos/01-introducao.tex:16` | "Esse limite importa porque..." | abertura retórica |
| `docs/artigo/capitulos/01-introducao.tex:26` | "não prova um ataque, mas é o tipo de sinal que merece a atenção" | contraste pronto |
| `docs/artigo/capitulos/01-introducao.tex:42` | "Ele **auxilia** a identificação...: um alerta indica..." | dois-pontos com a conclusão |
| `docs/artigo/capitulos/01-introducao.tex:54` | "O diferencial do trabalho está na combinação de três elementos:" | enumeração anunciada |
| `docs/artigo/capitulos/04-desenvolvimento.tex:466` | "Três decisões de implementação... A primeira... A segunda... A terceira" | enumeração anunciada |
| `docs/artigo/capitulos/04-desenvolvimento.tex:631` | "mas não por ordenar mal as janelas" | contraste pronto |
| `docs/artigo/capitulos/04-desenvolvimento.tex:675` e `:833` | Antes "As regras são imbatíveis..."; o adjetivo saiu na seção 8. Ainda: "custam pouco e quase não erram" (`:834`) | dois-pontos com a conclusão |
| `docs/artigo/capitulos/04-desenvolvimento.tex:835` | "degrada de forma mais suave" | adjetivo de efeito |
| `docs/artigo/capitulos/04-desenvolvimento.tex:843` | "As principais ameaças à validade são cinco." (condensado na seção 7) | enumeração anunciada |
| `docs/artigo/capitulos/05-consideracoes-finais.tex:11` | Antes "o modelo não supera as regras sozinho, mas as complementa"; reescrito na seção 8 para corrigir o conteúdo, mas a redação nova também é do assistente | contraste pronto |
| `docs/artigo/capitulos/05-consideracoes-finais.tex:22` | Antes "As contribuições do trabalho são cinco:"; condensado na seção 8 em uma frase com "com... com... com..." | enumeração |

### Texto novo desta revisão, também redigido com o assistente

Revisto na seção 9, com os números, as remissões e as citações mantidos.

Das recomendações 3, 4 e 6:

- `docs/artigo/capitulos/04-desenvolvimento.tex:218` a `:284`: subseção "Arquitetura do ambiente
  de testes", com o Quadro 5 e a Figura 1.
- `docs/artigo/capitulos/04-desenvolvimento.tex:642` a `:666`: parágrafo do desvio-padrão, com a
  Equação 6 e os valores de cada semente.
- `docs/artigo/capitulos/02-metodologia.tex:34` a `:44`: último parágrafo, com a ferramenta de IA
  e o ambiente de testes.
- `docs/artigo/declaracoes/declaracao-uso-ia.tex`: a declaração inteira.

Da recomendação 5 (perguntas da banca):

- `docs/artigo/capitulos/03-referencial-teorico.tex:74` a `:98`: matriz de confusão, Equação 3
  (precisão, *recall* e F1) e por que F1 e não acurácia.
- `docs/artigo/capitulos/04-desenvolvimento.tex:109` a `:112`: abertura de "Modelagem e
  arquitetura" (as três partes).
- `docs/artigo/capitulos/04-desenvolvimento.tex:194` a `:216`: as seis etapas do laboratório.
- `docs/artigo/capitulos/04-desenvolvimento.tex:286` a `:317`: os cinco módulos, os comandos
  `fit` e `score`, o sentido das dependências e a Figura 2.
- `docs/artigo/capitulos/04-desenvolvimento.tex:391` a `:464`: abertura da Implementação,
  Quadro 7 (ficha técnica) e Código 1 (treino, limiar e pontuação).
- `docs/artigo/capitulos/04-desenvolvimento.tex:481` a `:495`: por que deixar o dia de fora.
- `docs/artigo/capitulos/04-desenvolvimento.tex:520` a `:566`: exemplo do log ao alerta e
  Quadro 8.
- `docs/artigo/capitulos/04-desenvolvimento.tex:634` a `:640`: o F1 da Tabela 2 calculado com os
  números da semente 0 e das regras.
- `docs/artigo/main.tex`: siglas FN, FP, VN e VP.

Depois de reescrever, gere o PDF com `python tasks.py artigo`, confira os números com a
Tabela 2 e com `results/experimentos/sim-s42-28d__w5m__ne200-ms1024-mf0.5-log1/tables/test_seeds.csv`
e veja se o total continua em 35 páginas (seção 7).

## 4. Como o desvio-padrão foi calculado (para responder, se perguntarem)

- Os **dados** são os mesmos nas dez execuções. Muda só a **semente do modelo** (`random_state`
  do scikit-learn, sementes 0 a 9). A semente muda as subamostras, os atributos sorteados e os
  cortes de cada árvore.
- Para cada semente: treino nas semanas 1 e 2, limiar de maior F1 na validação e métricas na
  semana de teste.
- A tabela mostra a média e o desvio-padrão **amostral** (divisor n − 1 = 9). No F1: média 68,1,
  desvio 2,0, de 63,6 (semente 7) a 70,5 (semente 2). Com divisor n, o desvio seria 1,9.
- As regras são determinísticas, por isso não têm desvio. Na combinação IF ∪ regras, todo o
  desvio vem do modelo.
- Esse desvio **não** mede a variação entre conjuntos de dados. Essa variação aparece nas três
  simulações da robustez (67,2 ± 1,6, o desvio entre as três) e na validação confirmatória.

## 6. ABNT

### O que mudou

- **Citações (NBR 10520:2023).**
  - Entre parênteses, autores em maiúsculas e minúsculas, separados por ";":
    (Bertino; Sandhu, 2005).
  - Na narrativa, separados por "e": Bertino e Sandhu (2005).
  - Mesmos autores em anos diferentes: (Liu; Ting; Zhou, 2008, 2012).
- **Referências (NBR 6023:2018).**
  - Sem a lista "Citado N vezes nas páginas..." (pacote backref).
  - Endereço eletrônico sem `< >`.
  - Trabalhos em eventos no formato "In: NOME DO EVENTO, número, ano, local. Proceedings [...].
    Local: Editora, ano. p.".
  - Lei com ementa e "Brasília, DF: Presidência da República, 2018".
  - "[S. l.]" na grafia de 2018.
  - Artigos com número de artigo como "n. 3, art. 15", e a série (Lecture Notes in Computer
    Science) no fim da referência.
  - Mesmo autor e mesmo ano com letra também na lista: as duas páginas da documentação do
    PostgreSQL saem como 2025a e 2025b, como nas citações.
- **Siglas (NBR 14724).** "p.p." saiu, porque não aparece no texto. Entraram PCA, CERT, CSV,
  HTML, IA, NVMe, RAM, SSD, UTC, WSL e YAML; a lista tem todas as 31 siglas usadas e cabe em uma
  página, com 0,1 cm entre os itens (seção 8, item 17).
- **Lugar.** "Santa Rosa/RS" e "Ijuí/RS" nas notas dos autores, como na capa.
- **Referências com número de artigo.** Saito e Rehmsmeier (2015) sai como "n. 3, art.
  e0118432", como as outras.
- **Resumo e *abstract*.** O título ABSTRACT não fica mais sozinho no pé da página; o *abstract*
  inteiro está na página seguinte.
- **Equação 4.** Ponto e vírgula entre os argumentos de "max(1,4826 · MAD; 1)", porque a vírgula
  decimal confundia a leitura.
- **Palavras-chave (NBR 6028:2021).** Minúsculas, exceto os nomes próprios: *Isolation Forest*,
  PostgreSQL.
- **Códigos (NBR 14724).** Título acima e fonte abaixo, como nas outras ilustrações. Cada
  código fica inteiro em uma página, com a fonte (ambiente `blococodigo`, no `main.tex`).
- **Estrangeirismo.** *recall* em itálico em todo o texto.
- **Sumário (NBR 6027).**
  - A declaração de IA passou a constar.
  - Os apêndices aparecem como no texto, "APÊNDICE A – ...", quando voltarem ao PDF (seção 7).

### O que não mudou (decidir com o orientador)

Esses pontos vêm do modelo LaTeX do curso, não do texto. Por isso não foram alterados sem
consultar o orientador:

- **Seções sem numeração.** A NBR 6024 pede numeração progressiva (1, 1.1, 1.1.1). O modelo da
  UNIJUÍ esconde os números de propósito.
- **Apresentação, resumo e abstract no sumário.** A NBR 6027 diz que os elementos pré-textuais
  não constam no sumário. O modelo os inclui.
- **Lugar de publicação dos periódicos.** A NBR 6023:2018 inclui o lugar de publicação do
  periódico nas referências de artigos. Ele não foi acrescentado: seria preciso conferir a
  cidade de cada revista internacional na fonte.

## 5. Perguntas não respondidas

A sua lista: "explique melhor o F1, apresente os dados da ferramenta desenvolvida, partes do
código e como o laboratório e o próprio SACLA funcionam, explique melhor a arquitetura e por que
ficou um dia de fora".

| Pergunta | Onde a resposta entrou |
|---|---|
| F1 | Referencial, "Avaliação de detectores": Equação 3 e um exemplo numérico. Resultados, após a Tabela 2: o F1 calculado com os números reais. |
| Dados da ferramenta | Implementação: Quadro 7 (ficha técnica), com os tempos de cada etapa. |
| Partes do código | Códigos 1 (treino, limiar e pontuação) e 2 (deixando um dia de fora), trechos reais resumidos. Os códigos do Apêndice D saíram do PDF com o limite de páginas (seção 7). |
| Como o laboratório funciona | Laboratório de simulação: as seis etapas, com os números da simulação de referência. |
| Como o SACLA funciona | Arquitetura do SACLA (módulos e comandos `fit` e `score`) e Quadro 8: uma janela real do teste, do log ao alerta. |
| Arquitetura | Figura 2 (pacotes, módulos e arquivos) e o sentido das dependências; a Figura 1 mostra o ambiente de testes. |
| Por que um dia de fora | Implementação, parágrafo após a segunda decisão. |

### Para responder, se perguntarem

**F1.** Precisão = VP / (VP + FP): dos alertas, quantos eram anomalias. *Recall* =
VP / (VP + FN): das anomalias, quantas geraram alerta. F1 = 2PR / (P + R): só é alto se os dois
forem altos. Na semente 0, o IF teve 213 VP, 82 FP e 124 FN: precisão 72,2%, *recall* 63,2% e
F1 67,4%. A acurácia não serve: com 7,2% de janelas anômalas, quem nunca alerta acerta 92,8%.

**Dia de fora.** No teste, a janela é comparada com o histórico das semanas 1 e 2, que nunca
contém o dia dela. No treino, a janela fazia parte do próprio histórico, e nada era "novo".
Tirar só a janela não resolve: as janelas do mesmo dia têm as mesmas sessões, consultas e IP.
Exemplo real: o `gerente_02` trabalhou um dia pela rede externa (77 janelas com um IP que ele
não usou em outro dia). Tirando só a janela, nenhuma das 77 tem IP novo; tirando o dia, todas
têm. No treino inteiro: 1 janela com IP novo contra 83.

Esses números foram medidos só nas janelas de treino; o conjunto de teste não foi usado
(registro na D58 de `docs/decisoes.md`).

## 7. Limite de 35 páginas

O PDF tinha 49 páginas e agora tem 35. O limite é o **total do PDF**, contando as 11 páginas
pré-textuais fixas do modelo e as referências (confirmado pelo autor em 19/12/2026).

### O que saiu do PDF (continua no repositório)

| O que saiu | Onde está agora |
|---|---|
| Apêndice A, configuração de log | `docker/postgres/sacla.conf`; o texto cita "a configuração de log adotada" |
| Apêndice B, reprodução do experimento | `README.md`, seção "Reproduzir o experimento" |
| Apêndice C, resultados por semente | `tables/test_seeds.csv` do experimento; os dez valores do F1 estão no texto |
| Apêndice D, trechos do código (Códigos 4 a 7) | `src/sacla/` e `docs/artigo/apendices/apendice-d.tex` |
| Figura do fluxo do sistema | `figuras/04-desenvolvimento/fluxo.png`; o fluxo é descrito em uma frase |
| Figuras dos resultados: comparação dos detectores, cenários IF × regras, detecção por tipo e intensidade, diferenças confirmatórias e alarmes na deriva | `figuras/04-desenvolvimento/` e `results/` |
| Figuras do relatório e do painel | `figuras/04-desenvolvimento/relatorio.png` e `painel.png` |
| Tabelas da validação confirmatória, da ablação e da deriva | os números principais estão no texto; as tabelas completas, em `results/` |
| Código do processo de Poisson do laboratório | `src/simlab/` |
| Frases de transição: o roteiro do artigo na Introdução, a abertura do Referencial, a frase sobre o CERT, a comparação de Goldstein e Uchida (2016), os 206 testes automatizados e detalhes do ambiente (WSL, contêineres do painel) | só no histórico do Git (`git show 32e73e9:docs/artigo/...`) |

Os quatro apêndices estão comentados no `main.tex`, com a explicação; para recolocar um,
descomente o bloco `apendicesenv` e a linha dele, e volte com as remissões no texto.

### O que foi condensado pelo assistente (reescreva com suas palavras)

Estes trechos foram resumidos para caber. Os números foram mantidos, mas a redação é do
assistente:

- `docs/artigo/main.tex`, apresentação: última frase (repositório e comandos).
- `docs/artigo/capitulos/02-metodologia.tex:22` a `:32`: as sete etapas, que eram uma lista, e o
  parágrafo das métricas.
- `docs/artigo/capitulos/04-desenvolvimento.tex:5` a `:13`: abertura do Desenvolvimento.
- `docs/artigo/capitulos/04-desenvolvimento.tex:198` a `:216`: as seis etapas do laboratório,
  agora curtas.
- `docs/artigo/capitulos/04-desenvolvimento.tex:394` a `:436`: Quadro 7, com os tempos de cada
  etapa na linha "Desempenho".
- `docs/artigo/capitulos/04-desenvolvimento.tex:492` a `:495` e `:516` a `:518`: fim do dia de
  fora e da terceira decisão (condensada de novo na seção 8).
- `docs/artigo/capitulos/04-desenvolvimento.tex:668` a `:686`: desempenho por tipo, sem as figuras.
- `docs/artigo/capitulos/04-desenvolvimento.tex:687` a `:728`: sensibilidade e validação
  confirmatória, com os números da tabela que saiu.
- `docs/artigo/capitulos/04-desenvolvimento.tex:769` a `:811`: ablação e deriva, com os números
  das tabelas que saíram.
- `docs/artigo/capitulos/04-desenvolvimento.tex:813` a `:828`: relatório e ferramenta, sem as
  figuras.
- `docs/artigo/capitulos/04-desenvolvimento.tex:843` ao fim: ameaças à validade, que eram uma
  lista.
- `docs/artigo/capitulos/05-consideracoes-finais.tex:8` ao fim: o capítulo inteiro foi
  condensado de novo na seção 8.
- `docs/artigo/declaracoes/declaracao-uso-ia.tex`: a lista de etapas virou um parágrafo.

### Como manter as 35 páginas

- `python tasks.py artigo` avisa ("ATENÇÃO: N páginas, acima do limite de 35") quando o PDF
  passa do limite. Na última compilação (seção 8), a página 35 tinha folga de cerca de 44 pt:
  2 linhas de texto ou 3 de referência.
- Reescrever um trecho com mais palavras pode empurrar o texto para a página 36. Se isso
  acontecer, encurte o mesmo trecho.
- O Overleaf usa um TeX Live mais novo que o do contêiner, e as quebras de linha podem mudar um
  pouco: confira o total de páginas lá depois de enviar o pacote.

## 8. Revisão completa do artigo (19/12/2026)

As 35 páginas foram relidas, os números do texto foram conferidos contra os arquivos de
`results/` e as páginas renderizadas foram vistas uma a uma. Os números estão corretos. Os
problemas são de afirmação: o texto às vezes diz mais do que os resultados sustentam, ou omite um
número que pesa contra a conclusão. É isso que a banca tende a perguntar.

### Aplicado na primeira rodada (só forma, sem mexer na redação)

- **Referências:** letras 2025a e 2025b também na lista, no campo `year` do `referencias.bib`.
- **Siglas:** "p.p." saiu da lista, porque não aparece no texto. PCA entrou, e o Referencial
  passou a indicar "(PCA)" ao lado de "análise de componentes principais"
  (`docs/artigo/capitulos/03-referencial-teorico.tex:122`).
- **ABSTRACT:** o título não fica mais sozinho no pé da página 10; o *abstract* inteiro está na
  página 11. O total continua em 35 páginas.
- **Equação 4:** "max(1,4826 · MAD; 1)", com ponto e vírgula entre os argumentos.

O registro técnico está no item 8 da D58, em `docs/decisoes.md`.

### Aplicado na segunda rodada (19/12/2026)

Os 32 itens da revisão foram tratados no artigo, menos os marcados como **não feito** ou
**com você**. O PDF continua com 35 páginas, com folga de cerca de 44 pt na última (2 linhas de
texto). O registro técnico está no item 9 da D58. Os caminhos são relativos a `docs/artigo/`.

#### Importantes

| # | Problema | O que mudou | Onde |
|---|---|---|---|
| 1 | A conclusão respondia "sim" ao desempenho comparável às regras, mas o IF sozinho fica 12 pontos abaixo (68,1 × 80,2; na confirmatória, −12,8 [−16,2; −9,3]) | "Sozinho, o modelo fica cerca de 12 pontos de F1 abaixo das regras; combinado com elas, tem o mesmo F1 e detecta mais cenários." | `capitulos/05-consideracoes-finais.tex:11` e `:12` |
| 2 | "Teste usado uma vez", mas a v2 usou de novo o teste da simulação de referência | Introdução: "um protocolo em que o conjunto de teste não participe do ajuste"; Metodologia: "teste usado uma vez por versão do modelo"; contribuições: "teste fora do ajuste" | `capitulos/01-introducao.tex:49`, `capitulos/02-metodologia.tex:26`, `capitulos/05-consideracoes-finais.tex:26` |
| 3 | A interpretabilidade era afirmada, mas não foi medida | "Os alertas vêm explicados, mas a sua utilidade para um analista não foi avaliada com usuários reais"; nas limitações, o número descritivo: 280 dos 295 alertas (94,9%) citam um atributo raro | `capitulos/05-consideracoes-finais.tex:12` e `:30` a `:31` |
| 4 | Na deriva, faltava a perda da combinação | Em H5: o F1 da combinação caiu de 79,6% para 65,3% (−14,2 [−21,5; −7,0]), e a precisão, de 79,2% para 56,7% | `capitulos/04-desenvolvimento.tex:799` a `:802` |
| 5 | Os 2,13% do "uso real sem rótulos" vieram de rótulos | "Na configuração avaliada, ela é de 2,13%, tirada do limiar da validação rotulada (semente 0); em outra instalação, é escolhida pelo analista." | `capitulos/04-desenvolvimento.tex:469` e `:470` |

#### Números e definições

| # | Problema | O que mudou | Onde |
|---|---|---|---|
| 6 | Duas definições de "detectado" na Tabela 3 | Nota da tabela: "A e B são médias nas dez sementes; no McNemar, o cenário conta como detectado pela maioria delas, e por isso os discordantes não reproduzem A − B." | `capitulos/04-desenvolvimento.tex:753` e `:754` |
| 7 | Os 10% de latência eram atribuídos ao `auto_explain` | "Os cerca de 5% de latência mediana do `auto_explain` (Tabela 1) e o log 19 vezes maior compram..." | `capitulos/04-desenvolvimento.tex:781` |
| 8 | Faltava o p95 da latência | "custa cerca de 10% na latência mediana e 34% no p95" | `capitulos/04-desenvolvimento.tex:98` |
| 9 | A janela de 15 minutos teve F1 maior na validação | **Não feito.** A frase entrou e saiu por falta de espaço. Se perguntarem: o F1 por janela não é comparável entre tamanhos de janela, porque a unidade e a prevalência mudam (com 15 minutos, F1 de 68,8% com 124 de 1.968 janelas anômalas, 6,3%; `tables/sensitivity_window.csv` do experimento) | — |
| 10 | Média das três simulações × agregado | "contra 67,3% no agregado das janelas das três simulações de desenvolvimento"; "85,9% no agregado do desenvolvimento" | `capitulos/04-desenvolvimento.tex:719` e `:721` |
| 11 | "Oito simulações" sem explicação | "(as três de desenvolvimento e as cinco confirmatórias)" | `capitulos/04-desenvolvimento.tex:773` |
| 12 | Parecia haver um só limiar | "cada uma das dez sementes do modelo usa o seu próprio limiar, escolhido na validação" | `capitulos/04-desenvolvimento.tex:585` |
| 13 | Regra da explicação diferente do código | "entram até três atributos acima da mediana do usuário e com essa fração de no máximo 5%" | `capitulos/04-desenvolvimento.tex:378` |
| 14 | "Os resultados aparecem na ordem em que foram obtidos" era falso | Frase removida | `capitulos/04-desenvolvimento.tex:573` |
| 15 | Faltava o pico de movimento na deriva | "A exceção é o pico de movimento: 11,0% de alarmes falsos no IF, 10,0% nas regras e 14,9% na combinação. As férias não geram janelas." | `capitulos/04-desenvolvimento.tex:810` e `:811` |
| 16 | "Cerca de 11 pontos a mais" | "de 11 a 13 pontos acima das regras" | `capitulos/05-consideracoes-finais.tex:19` |

#### ABNT e diagramação

| # | Problema | O que mudou | Onde |
|---|---|---|---|
| 17 | Siglas usadas no texto e fora da lista | Entraram CERT, CSV, HTML, IA, NVMe, RAM, SSD, UTC, WSL e YAML (31 no total). Para caber em uma página, o espaço entre os itens passou de 0,2 cm (o do texto) para 0,1 cm; as linhas continuam com espaçamento 1,5. **Com você:** confirme com o orientador que esse espaço é aceito | `main.tex:329` a `:367` |
| 18 | Folha de aprovação incompleta | Nome preenchido na seção 9 (Prof. Gerson Battisti). **Falta:** a data | `main.tex:147` e `:148` |
| 19 | Saito e Rehmsmeier (2015) saía como "p. e0118432" | `number = {3, art. e0118432}`, sem `pages`; sai "n. 3, art. e0118432". O mesmo em Goldstein e Uchida (2016), que não é citado | `referencias.bib` |
| 20 | Declaração: "pelo autor" × "pelos autores" | **Mantido de propósito** na declaração reescrita (seção 9): as decisões são do autor, e a responsabilidade, dos dois autores do artigo | `declaracoes/declaracao-uso-ia.tex:19` e `:27` |
| 21 | "Santa Rosa-RS" na nota do autor | "Santa Rosa/RS" e "Ijuí/RS", como na capa | `main.tex:138` e `:141` |

#### Pontos de melhoria

| # | Problema | O que mudou | Onde |
|---|---|---|---|
| 22 | O texto citava o repositório sem dar o endereço | Endereço na Apresentação: `github.com/danielhennig/SACLA-Sistema-de-Analise-Comportamental-de-Logs-de-Acesso` (o repositório é público; o nome antigo, `TCC-0.1`, redireciona). **Com você:** a `master` pública está no commit 8aaa99f, sem a Fase 11; publique a Fase 11 antes de entregar, para o leitor achar o que o artigo descreve | `main.tex:165` a `:168` |
| 23 | Faltava uma justificativa comparativa para o IF | **Não feito.** A frase sobre Goldstein e Uchida (2016) que saiu no corte (`git show 32e73e9`) comparava algoritmos, mas não justificava a escolha do IF, e a conclusão que ela atribuía ao artigo não foi conferida no original. A referência continua no `.bib`, sem citação | — |
| 24 | Os trabalhos relacionados paravam em 2017 | **Parcial.** Entrou Sallam e Bertino (2019), capítulo de revisão sobre detecção de anomalias em bancos de dados (DOI 10.1007/978-3-030-17277-0_7, conferido no Crossref e na Springer). Le e Zincir-Heywood (2021), sobre ameaça interna com conjuntos não supervisionados (DOI 10.1109/TNSM.2021.3071928), foi conferido e está no `.bib`, mas não coube | `capitulos/03-referencial-teorico.tex:134` a `:136` |
| 25 | Faltava o modelo de ameaça | "O SACLA supõe que o log é íntegro, embora um superusuário possa alterá-lo", nas limitações da conclusão (nas ameaças à validade não coube) | `capitulos/05-consideracoes-finais.tex:32` e `:33` |
| 26 | LGPD do próprio log | "o log, com o texto de cada comando, guarda dados pessoais e exige controle de acesso e prazo de retenção, como pede a LGPD" | `capitulos/05-consideracoes-finais.tex:33` e `:34` |
| 27 | A prevalência do teste é alta | Na validade externa: "com um décimo da prevalência do teste (7,2%) e as mesmas taxas de acerto e de alarme falso, a precisão cairia para cerca de 24% no IF e 73% nas regras". **Correção:** a estimativa anterior deste arquivo dizia 23%; a média por semente dá 23,8% (com as médias da Tabela 2, 23,0%). A conta está na D58 | `capitulos/04-desenvolvimento.tex:851` a `:853` |
| 28 | Imagem pgvector sem explicação | "porque o *schema* da Pagila cria a extensão `vector`, que o SACLA não usa" | `capitulos/04-desenvolvimento.tex:244` e `:245` |
| 29 | O contêiner `sacla` executa o simulador | "O contêiner `sacla`, apesar do nome, executa o simulador" | `capitulos/04-desenvolvimento.tex:266` |
| 30 | A ferramenta não implementa a combinação recomendada | Nas limitações: "e a ferramenta, que alerta só pelo IF"; nos trabalhos futuros já estava "alertar pela combinação do modelo com as regras" | `capitulos/05-consideracoes-finais.tex:32` e `:38` |
| 31 | A pesquisa não era só exploratória e descritiva | "descritiva, ao medir com que precisão e cobertura isso acontece, e explicativa, ao testar hipóteses registradas antes dos dados" | `capitulos/02-metodologia.tex:11` e `:12` |
| 32 | O benchmark dá 10 KB por comando, e a simulação, 4 KB | "gera cerca de 10 KB de log por comando nessa carga, contra cerca de 4 KB na simulação de referência" (427 MB para 107.909 comandos) | `capitulos/04-desenvolvimento.tex:98` e `:99` |

#### Outros ajustes de diagramação

- **Fonte dos códigos:** passou de `\small` para `\footnotesize`, o mesmo corpo da fonte reduzida
  dos quadros e tabelas (`main.tex:87`).
- **Quebra antes dos títulos:** o memoir põe uma penalidade negativa antes de cada título, e,
  com o pé da página sem esticar, o LaTeX preferia quebrar a página antes de um título, deixando
  em branco o fim da anterior (era o caso da página 26). Com `\@secpenalty=0` (`main.tex:250`),
  a página é preenchida, e o título continua sem poder ficar sozinho no pé.

#### O que saiu para caber

- Desenvolvimento: a frase de roteiro de "Modelagem e arquitetura" ("As subseções seguintes
  descrevem..."), a frase sobre o custo de processamento ("O custo de processamento é
  pequeno..."), "Todo o experimento é reproduzível pelos comandos descritos no repositório" (o
  endereço está agora na Apresentação), "qualquer administrador as entende" e "não perda de
  detecção".
- Terceira decisão (`capitulos/04-desenvolvimento.tex:516` a `:518`): saiu a explicação de que o
  pacote do SACLA não importa o simulador nem a avaliação; fica "garantida por um teste de
  arquitetura".
- Ferramenta de apoio (`:825` a `:828`): saíram "acessível só na própria máquina" e "nenhum
  número deste trabalho vem dessa ferramenta", resumidos em "Fora da avaliação, e sem alterar o
  modelo".
- Considerações finais: o parágrafo dos objetivos e o das contribuições, que eram listas, viraram
  uma frase cada.

#### Texto novo ou condensado nesta rodada (revisto na seção 9)

Toda a coluna "O que mudou" das tabelas acima foi redigida pelo assistente, e também:

- `capitulos/04-desenvolvimento.tex:516` a `:518` (terceira decisão), `:825` a `:828`
  (ferramenta de apoio) e `:832` a `:841` (discussão, com "são a melhor escolha" no lugar de
  "imbatíveis");
- `capitulos/05-consideracoes-finais.tex:8` a `:34`: abertura, resposta ao problema, objetivos,
  contribuições e limitações.

A folga é de 2 linhas: quem reescrever com mais palavras precisa cortar no mesmo trecho.

## 9. Revisão da redação e entrega (19/12/2026)

A pedido do autor, o assistente reescreveu os trechos com marcas de texto gerado por IA. Os
números, as remissões e as citações não mudaram, e o PDF continua com 35 páginas (folga de cerca
de 44 pt na última). O registro técnico está no item 10 da D58.

- **Resumo e *abstract*:** "não substitui regras simples, mas as complementa e degrada de forma
  mais suave" virou "funciona melhor junto com regras simples do que no lugar delas e perde
  menos desempenho quando a rotina muda".
- **Introdução:** a abertura retórica ("Esse limite importa"), o contraste do desvio de rotina,
  os dois-pontos da frase do jsonlog e do "auxilia", e a enumeração do diferencial.
- **Metodologia:** a classificação da pesquisa e a justificativa do laboratório, em frases
  diretas.
- **Referencial:** dois-pontos que encadeavam explicações (anomalia contextual, exemplo do F1,
  acurácia, `auto_explain`, Kamra et al.).
- **Desenvolvimento:**
  - "O fluxo completo tem três partes", "O processamento segue cinco módulos" e "Três decisões...
    A primeira... A segunda... A terceira" viraram texto corrido;
  - os contrastes prontos (o IF sem rótulos, a explicação, a Discussão) e os dois-pontos com a
    conclusão (regras, combinação, acurácia, sensibilidade, H2, H5, troca de turno);
  - "compram, portanto,... justamente" na ablação e "imbatíveis"/"degrada de forma mais suave"
    na Discussão;
  - as ameaças à validade deixaram de ser anunciadas como "cinco".
- **Considerações finais:** a abertura e as contribuições, que eram uma enumeração com "com...
  com... com...".
- **Declaração de IA:** na voz do autor, sem a nota de conferência; o conteúdo é o mesmo.

**Nome da banca:** Prof. Gerson Battisti, na folha de aprovação (`docs/artigo/main.tex:147`). O
título acadêmico (Me. ou Dr.) não foi informado; se houver, acrescente-o como no orientador.

**Limite:** 35 páginas no total do PDF, confirmado pelo autor.

**Sigla SACLA:** além da Introdução e da lista de siglas, agora também vem por extenso no resumo e
no *abstract* (NBR 6028: siglas do resumo definidas na primeira vez que aparecem).

**Fórmulas (20/12/2026):** todos os símbolos das Equações 1, 2, 4 e 5 agora têm definição no
texto:
- $\psi$, $h(x)$, $c(\psi)$, $H(i)$ e $E(h(x))$;
- a mediana e o MAD do usuário, o fator 1,4826 e o piso de 1;
- $n_u(j)$, $N_u$ e a suavização de Laplace.

O texto também diz que o escore do SACLA é o $s(x, \psi)$ da Eq. 2, com $\psi = 1.024$. A
estimativa de precisão com um décimo da prevalência mostra a fórmula. A hora passou a ser $j$,
para não se confundir com o $h(x)$ das árvores. Pequenos cortes de redação no fim do capítulo 4
e nas Considerações Finais mantiveram as 35 páginas (D58, item 11).

### O que falta para entregar

- [x] **Data da banca** na folha de aprovação (`docs/artigo/main.tex:148`): 16 de dezembro de
  2026 (às 19h10; o modelo não imprime a hora).
- [ ] Modelo de termo de IA da coordenação, se houver.
- [ ] Ler o PDF final (`data/artigo/SACLA-artigo.pdf`) e mudar o que não soar como você. A folga
  é de 2 linhas: se um trecho crescer, corte no mesmo parágrafo.
- [ ] Com o orientador: o espaço de 0,1 cm na lista de siglas e os pontos de ABNT que vêm do
  modelo (seção 6).
- [ ] Enviar o pacote novo ao Overleaf e conferir as 35 páginas lá (abaixo).
- [x] Publicar a Fase 11 no repositório público, para o endereço da Apresentação mostrar o que o
  artigo descreve (a `master` pública acompanha cada correção).

## Overleaf

O pacote para o Overleaf é gerado de novo por `python tasks.py artigo`, em
`data/artigo/SACLA-artigo-overleaf.zip`.

- Se o projeto no Overleaf tiver edições que não estão no repositório, junte-as à mão antes de
  enviar o pacote novo.
- Senão, o pacote novo as apaga.
- Depois de enviar, confira no Overleaf se o PDF tem 35 páginas.

O artigo agora dá o endereço do repositório público. Para que ele mostre o que o artigo
descreve, a branch `fase-11-correcoes-banca` precisa ser publicada e juntada à `master` (a
`master` pública está no commit 8aaa99f).
