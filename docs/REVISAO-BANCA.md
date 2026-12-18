# Correções pedidas pela banca

Situação de cada recomendação da banca no artigo (`docs/artigo/`), na branch
`fase-11-correcoes-banca`. O registro técnico está na D58 de `docs/decisoes.md`. Este arquivo
fica fora de `docs/artigo/` para não entrar no pacote do Overleaf.

| # | Recomendação da banca | Situação |
|---|---|---|
| 1 | Incluir termo de uso de IA conforme orientação da coordenação | **Parcial.** Declaração refeita pela orientação do modelo da UNIJUÍ (ferramenta, versão, finalidade e etapas) e incluída no sumário; a Metodologia nomeia a ferramenta. **Falta:** o modelo de termo da coordenação, se houver. |
| 2 | Rever o uso da IA em "partes" do texto | **Com você.** Os trechos estão listados abaixo. Não foram reescritos pelo assistente: o objetivo é que o texto seja seu. |
| 3 | Incorporar a arquitetura usada nos testes | **Feito.** Nova subseção "Arquitetura do ambiente de testes", com o Quadro 5 (hardware e versões) e a Figura 2 (contêineres, redes e volumes). |
| 4 | Explicar como foi calculado o desvio-padrão da Tabela 2 | **Feito.** Parágrafo após a Tabela 2, com a Equação 5, nota da tabela atualizada e Apêndice C com os valores de cada semente. |
| 5 | Incorporar as perguntas não respondidas na banca | **Falta a lista.** Só você sabe quais perguntas ficaram sem resposta. Com a lista, as respostas entram no texto. |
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
| `docs/artigo/main.tex:182` (resumo) e o *abstract* | "Conclui-se que o modelo não substitui regras simples, mas as complementa e degrada de forma mais suave" | contraste pronto e adjetivo de efeito |
| `docs/artigo/capitulos/01-introducao.tex:16` | "Esse limite importa porque..." | abertura retórica |
| `docs/artigo/capitulos/01-introducao.tex:26` | "não prova um ataque, mas é o tipo de sinal que merece a atenção" | contraste pronto |
| `docs/artigo/capitulos/01-introducao.tex:42` | "Ele **auxilia** a identificação...: um alerta indica..." | dois-pontos com a conclusão |
| `docs/artigo/capitulos/01-introducao.tex:54` | "O diferencial do trabalho está na combinação de três elementos:" | enumeração anunciada |
| `docs/artigo/capitulos/04-desenvolvimento.tex:378` | "Três decisões de implementação... A primeira... A segunda... A terceira" | enumeração anunciada |
| `docs/artigo/capitulos/04-desenvolvimento.tex:493` | "mas não por ordenar mal as janelas" | contraste pronto |
| `docs/artigo/capitulos/04-desenvolvimento.tex:530` e `:833` | "As regras são imbatíveis..." | adjetivo de efeito |
| `docs/artigo/capitulos/04-desenvolvimento.tex:837` | "degrada de forma mais suave" | adjetivo de efeito |
| `docs/artigo/capitulos/05-consideracoes-finais.tex:26` | "As contribuições do trabalho são cinco. A primeira... A segunda..." | enumeração anunciada |

### Texto novo desta revisão, também redigido com o assistente

Leia e reescreva com suas palavras. Mantenha os números, as remissões e as citações.

- `docs/artigo/capitulos/04-desenvolvimento.tex:224` a `:292`: subseção "Arquitetura do ambiente de testes".
- `docs/artigo/capitulos/04-desenvolvimento.tex:496` a `:522`: parágrafo do desvio-padrão, com a Equação 5.
- `docs/artigo/apendices/apendice-c.tex`: parágrafo de abertura do Apêndice C.
- `docs/artigo/capitulos/02-metodologia.tex`, último parágrafo: a ferramenta de IA e o ambiente de testes.
- `docs/artigo/declaracoes/declaracao-uso-ia.tex`: a declaração inteira.

Depois de reescrever, gere o PDF com `python tasks.py artigo` e confira os números com a
Tabela 2 e o Apêndice C.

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
- **Código 1 (NBR 14724).** Título acima e fonte abaixo, como nas outras ilustrações.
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

*[Liste aqui as perguntas da banca que ficaram sem resposta. Para cada uma, diga também em que
parte do texto a resposta deve entrar.]*

## Overleaf

O pacote para o Overleaf é gerado de novo por `python tasks.py artigo`, em
`data/artigo/SACLA-artigo-overleaf.zip`.

- Se o projeto no Overleaf tiver edições que não estão no repositório, junte-as à mão antes de
  enviar o pacote novo.
- Senão, o pacote novo as apaga.
