# Correções pedidas pela banca

Situação de cada recomendação da banca no artigo (`docs/artigo/`), na branch
`fase-11-correcoes-banca`. O registro técnico está na D58 de `docs/decisoes.md`. Este arquivo
fica fora de `docs/artigo/` para não entrar no pacote do Overleaf.

| # | Recomendação da banca | Situação |
|---|---|---|
| 1 | Incluir termo de uso de IA conforme orientação da coordenação | **Parcial.** Declaração refeita pela orientação do modelo da UNIJUÍ (ferramenta, versão, finalidade e etapas) e incluída no sumário; a Metodologia nomeia a ferramenta. **Falta:** o modelo de termo da coordenação, se houver. |
| 2 | Rever o uso da IA em "partes" do texto | **Com você.** Os trechos estão listados abaixo. Não foram reescritos pelo assistente: o objetivo é que o texto seja seu. |
| 3 | Incorporar a arquitetura usada nos testes | **Feito.** Nova subseção "Arquitetura do ambiente de testes", com o Quadro 5 (hardware e versões) e a Figura 2 (contêineres, redes e volumes). |
| 4 | Explicar como foi calculado o desvio-padrão da Tabela 2 | **Feito.** Parágrafo após a Tabela 2, com a Equação 6, nota da tabela atualizada e Apêndice C com os valores de cada semente. |
| 5 | Incorporar as perguntas não respondidas na banca | **Feito, para revisar.** As seis perguntas da sua lista entraram no texto (seção 5 abaixo). O texto novo foi redigido com o assistente e precisa da sua reescrita. |
| 6 | Usar ABNT na formatação | **Feito no que depende do autor.** Detalhes e pendências abaixo. |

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
| `docs/artigo/capitulos/04-desenvolvimento.tex:539` | "Três decisões de implementação... A primeira... A segunda... A terceira" | enumeração anunciada |
| `docs/artigo/capitulos/04-desenvolvimento.tex:720` | "mas não por ordenar mal as janelas" | contraste pronto |
| `docs/artigo/capitulos/04-desenvolvimento.tex:765` e `:1068` | "As regras são imbatíveis..." | adjetivo de efeito |
| `docs/artigo/capitulos/04-desenvolvimento.tex:1071` | "degrada de forma mais suave" | adjetivo de efeito |
| `docs/artigo/capitulos/05-consideracoes-finais.tex:26` | "As contribuições do trabalho são cinco. A primeira... A segunda..." | enumeração anunciada |

### Texto novo desta revisão, também redigido com o assistente

Leia e reescreva com suas palavras. Mantenha os números, as remissões e as citações.

Das recomendações 3, 4 e 6:

- `docs/artigo/capitulos/04-desenvolvimento.tex:276` a `:344`: subseção "Arquitetura do ambiente de testes".
- `docs/artigo/capitulos/04-desenvolvimento.tex:731` a `:756`: parágrafo do desvio-padrão, com a Equação 6.
- `docs/artigo/apendices/apendice-c.tex`: parágrafo de abertura do Apêndice C.
- `docs/artigo/capitulos/02-metodologia.tex`, último parágrafo: a ferramenta de IA e o ambiente de testes.
- `docs/artigo/declaracoes/declaracao-uso-ia.tex`: a declaração inteira.

Da recomendação 5 (perguntas da banca):

- `docs/artigo/capitulos/03-referencial-teorico.tex:82` a `:106`: matriz de confusão, Equação 3
  (precisão, *recall* e F1) e por que F1 e não acurácia.
- `docs/artigo/capitulos/04-desenvolvimento.tex:116` a `:120`: abertura de "Modelagem e
  arquitetura" (as três partes).
- `docs/artigo/capitulos/04-desenvolvimento.tex:216` a `:274`: as seis etapas do laboratório e o
  Código 1 (processo de Poisson).
- `docs/artigo/capitulos/04-desenvolvimento.tex:348` a `:379`: os cinco módulos, os comandos
  `fit` e `score`, o sentido das dependências e a Figura 3.
- `docs/artigo/capitulos/04-desenvolvimento.tex:453` a `:537`: abertura da Implementação, Quadro 7
  (ficha técnica) e Código 2 (treino, limiar e pontuação).
- `docs/artigo/capitulos/04-desenvolvimento.tex:555` a `:570`: por que deixar o dia de fora.
- `docs/artigo/capitulos/04-desenvolvimento.tex:595` a `:644`: remissão ao Apêndice D, exemplo do
  log ao alerta e Quadro 8.
- `docs/artigo/capitulos/04-desenvolvimento.tex:723` a `:729`: o F1 da Tabela 2 calculado com os
  números da semente 0 e das regras.
- `docs/artigo/apendices/apendice-d.tex`: parágrafo de abertura e comentários dos códigos.
- `docs/artigo/main.tex`: siglas FN, FP, VN e VP.

Depois de reescrever, gere o PDF com `python tasks.py artigo` e confira os números com a
Tabela 2 e os Apêndices C e D.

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
  - Os apêndices aparecem como no texto: "APÊNDICE A – ...".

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
| Dados da ferramenta | Implementação: Quadro 7 (ficha técnica). |
| Partes do código | Códigos 1 e 2 no Desenvolvimento, Código 3 (já existia) e Apêndice D (Códigos 4 a 7). Todos são trechos reais, resumidos. |
| Como o laboratório funciona | Laboratório de simulação: as seis etapas, com os números da simulação de referência, e o Código 1. |
| Como o SACLA funciona | Arquitetura do SACLA (módulos e comandos `fit` e `score`) e Quadro 8: uma janela real do teste, do log ao alerta. |
| Arquitetura | Figura 3 (pacotes, módulos e arquivos) e o sentido das dependências; a Figura 2 já mostrava o ambiente de testes. |
| Por que um dia de fora | Implementação, parágrafo novo após a segunda decisão. |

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

## Overleaf

O pacote para o Overleaf é gerado de novo por `python tasks.py artigo`, em
`data/artigo/SACLA-artigo-overleaf.zip`.

- Se o projeto no Overleaf tiver edições que não estão no repositório, junte-as à mão antes de
  enviar o pacote novo.
- Senão, o pacote novo as apaga.
