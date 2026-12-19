# Correções pedidas pela banca

Situação de cada recomendação da banca no artigo (`docs/artigo/`), na branch
`fase-11-correcoes-banca`. O registro técnico está na D58 de `docs/decisoes.md`. Este arquivo
fica fora de `docs/artigo/` para não entrar no pacote do Overleaf.

| # | Recomendação da banca | Situação |
|---|---|---|
| 1 | Incluir termo de uso de IA conforme orientação da coordenação | **Parcial.** Declaração refeita pela orientação do modelo da UNIJUÍ (ferramenta, versão, finalidade e etapas) e incluída no sumário; a Metodologia nomeia a ferramenta. **Falta:** o modelo de termo da coordenação, se houver. |
| 2 | Rever o uso da IA em "partes" do texto | **Com você.** Os trechos estão listados abaixo. Não foram reescritos pelo assistente: o objetivo é que o texto seja seu. |
| 3 | Incorporar a arquitetura usada nos testes | **Feito.** Subseção "Arquitetura do ambiente de testes", com o Quadro 5 (hardware e versões) e a Figura 1 (contêineres, redes e volumes). |
| 4 | Explicar como foi calculado o desvio-padrão da Tabela 2 | **Feito.** Parágrafo após a Tabela 2, com a Equação 6, a nota da tabela atualizada e os dez valores do F1, um por semente. |
| 5 | Incorporar as perguntas não respondidas na banca | **Feito, para revisar.** As seis perguntas da sua lista entraram no texto (seção 5 abaixo). O texto novo foi redigido com o assistente e precisa da sua reescrita. |
| 6 | Usar ABNT na formatação | **Feito no que depende do autor.** Detalhes e pendências abaixo. |

Depois das correções, o artigo foi reduzido a **35 páginas** (orientação recebida depois da
banca). O que saiu e o que foi condensado está na seção 7.

## 1. Termo de uso de IA

- A declaração é **sua**: confira se as etapas e o período (outubro a dezembro de 2026)
  correspondem ao que você fez. Arquivo: `docs/artigo/declaracoes/declaracao-uso-ia.tex`.
- Se a coordenação tiver um modelo próprio de termo (formulário, texto padrão ou local no
  trabalho), ele substitui ou complementa essa declaração.

## 2. Trechos para reescrever com suas palavras

### O que costuma denunciar texto gerado por IA

- **Enumeração anunciada:** "são cinco. A primeira... A segunda...", "três elementos:".
- **Contraste pronto:** "não prova X, mas é Y", "não por X, mas por Y".
- **Dois-pontos que revelam a conclusão** no fim da frase.
- **Adjetivos de efeito:** "imbatíveis", "de forma mais suave".
- **Ritmo uniforme:** frases do mesmo tamanho e a mesma estrutura em sequência.

### Onde aparecem

| Arquivo e linha | Trecho | Marca |
|---|---|---|
| `docs/artigo/main.tex:185` (resumo) e o *abstract* | "Conclui-se que o modelo não substitui regras simples, mas as complementa e degrada de forma mais suave" | contraste pronto e adjetivo de efeito |
| `docs/artigo/capitulos/01-introducao.tex:16` | "Esse limite importa porque..." | abertura retórica |
| `docs/artigo/capitulos/01-introducao.tex:26` | "não prova um ataque, mas é o tipo de sinal que merece a atenção" | contraste pronto |
| `docs/artigo/capitulos/01-introducao.tex:42` | "Ele **auxilia** a identificação...: um alerta indica..." | dois-pontos com a conclusão |
| `docs/artigo/capitulos/01-introducao.tex:54` | "O diferencial do trabalho está na combinação de três elementos:" | enumeração anunciada |
| `docs/artigo/capitulos/04-desenvolvimento.tex:465` | "Três decisões de implementação... A primeira... A segunda... A terceira" | enumeração anunciada |
| `docs/artigo/capitulos/04-desenvolvimento.tex:630` | "mas não por ordenar mal as janelas" | contraste pronto |
| `docs/artigo/capitulos/04-desenvolvimento.tex:674` e `:832` | "As regras são imbatíveis..." | adjetivo de efeito |
| `docs/artigo/capitulos/04-desenvolvimento.tex:836` | "degrada de forma mais suave" | adjetivo de efeito |
| `docs/artigo/capitulos/04-desenvolvimento.tex:844` | "As principais ameaças à validade são cinco." (condensado na seção 7) | enumeração anunciada |
| `docs/artigo/capitulos/05-consideracoes-finais.tex:12` | "o modelo não supera as regras sozinho, mas as complementa" | contraste pronto |
| `docs/artigo/capitulos/05-consideracoes-finais.tex:26` | "As contribuições do trabalho são cinco:" (condensado na seção 7) | enumeração anunciada |

### Texto novo desta revisão, também redigido com o assistente

Leia e reescreva com suas palavras. Mantenha os números, as remissões e as citações.

Das recomendações 3, 4 e 6:

- `docs/artigo/capitulos/04-desenvolvimento.tex:219` a `:284`: subseção "Arquitetura do ambiente
  de testes", com o Quadro 5 e a Figura 1.
- `docs/artigo/capitulos/04-desenvolvimento.tex:641` a `:665`: parágrafo do desvio-padrão, com a
  Equação 6 e os valores de cada semente.
- `docs/artigo/capitulos/02-metodologia.tex:34` a `:44`: último parágrafo, com a ferramenta de IA
  e o ambiente de testes.
- `docs/artigo/declaracoes/declaracao-uso-ia.tex`: a declaração inteira.

Da recomendação 5 (perguntas da banca):

- `docs/artigo/capitulos/03-referencial-teorico.tex:74` a `:98`: matriz de confusão, Equação 3
  (precisão, *recall* e F1) e por que F1 e não acurácia.
- `docs/artigo/capitulos/04-desenvolvimento.tex:109` a `:113`: abertura de "Modelagem e
  arquitetura" (as três partes).
- `docs/artigo/capitulos/04-desenvolvimento.tex:195` a `:217`: as seis etapas do laboratório.
- `docs/artigo/capitulos/04-desenvolvimento.tex:286` a `:317`: os cinco módulos, os comandos
  `fit` e `score`, o sentido das dependências e a Figura 2.
- `docs/artigo/capitulos/04-desenvolvimento.tex:390` a `:463`: abertura da Implementação,
  Quadro 7 (ficha técnica) e Código 1 (treino, limiar e pontuação).
- `docs/artigo/capitulos/04-desenvolvimento.tex:479` a `:493`: por que deixar o dia de fora.
- `docs/artigo/capitulos/04-desenvolvimento.tex:519` a `:565`: exemplo do log ao alerta e
  Quadro 8.
- `docs/artigo/capitulos/04-desenvolvimento.tex:633` a `:639`: o F1 da Tabela 2 calculado com os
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

O PDF tinha 49 páginas e agora tem 35. O limite foi lido como o **total do PDF**, contando as
11 páginas pré-textuais fixas do modelo e as referências. Se o limite não contar os apêndices ou
os elementos pré-textuais, parte do que saiu pode voltar: pergunte ao orientador.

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
- `docs/artigo/capitulos/04-desenvolvimento.tex:199` a `:217`: as seis etapas do laboratório,
  agora curtas.
- `docs/artigo/capitulos/04-desenvolvimento.tex:393` a `:435`: Quadro 7, com os tempos de cada
  etapa na linha "Desempenho".
- `docs/artigo/capitulos/04-desenvolvimento.tex:490` a `:491` e `:514` a `:517`: fim do dia de
  fora e da terceira decisão.
- `docs/artigo/capitulos/04-desenvolvimento.tex:667` a `:685`: desempenho por tipo, sem as figuras.
- `docs/artigo/capitulos/04-desenvolvimento.tex:686` a `:724`: sensibilidade e validação
  confirmatória, com os números da tabela que saiu.
- `docs/artigo/capitulos/04-desenvolvimento.tex:768` a `:808`: ablação e deriva, com os números
  das tabelas que saíram.
- `docs/artigo/capitulos/04-desenvolvimento.tex:809` a `:828`: relatório e ferramenta, sem as
  figuras.
- `docs/artigo/capitulos/04-desenvolvimento.tex:844` ao fim: ameaças à validade, que eram uma
  lista.
- `docs/artigo/capitulos/05-consideracoes-finais.tex:26` a `:45`: contribuições, limitações e
  trabalhos futuros.
- `docs/artigo/declaracoes/declaracao-uso-ia.tex`: a lista de etapas virou um parágrafo.

### Como manter as 35 páginas

- `python tasks.py artigo` avisa ("ATENÇÃO: N páginas, acima do limite de 35") quando o PDF
  passa do limite. Na última compilação, a página 35 tinha folga de cerca de 4 linhas.
- Reescrever um trecho com mais palavras pode empurrar o texto para a página 36. Se isso
  acontecer, encurte o mesmo trecho.
- O Overleaf usa um TeX Live mais novo que o do contêiner, e as quebras de linha podem mudar um
  pouco: confira o total de páginas lá depois de enviar o pacote.

## Overleaf

O pacote para o Overleaf é gerado de novo por `python tasks.py artigo`, em
`data/artigo/SACLA-artigo-overleaf.zip`.

- Se o projeto no Overleaf tiver edições que não estão no repositório, junte-as à mão antes de
  enviar o pacote novo.
- Senão, o pacote novo as apaga.
- Depois de enviar, confira no Overleaf se o PDF tem 35 páginas.
