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
banca). O que saiu e o que foi condensado está na seção 7. A seção 8 traz a revisão completa do
artigo, com os pontos que ainda dependem da sua redação.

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
  - Mesmo autor e mesmo ano com letra também na lista: as duas páginas da documentação do
    PostgreSQL saem como 2025a e 2025b, como nas citações.
- **Siglas (NBR 14724).** "p.p." saiu, porque não aparece no texto; PCA entrou. As que ainda
  faltam estão na seção 8, item 17.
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

## 8. Revisão completa do artigo (19/12/2026)

As 35 páginas foram relidas, os números do texto foram conferidos contra os arquivos de
`results/` e as páginas renderizadas foram vistas uma a uma. Os números estão corretos. Os
problemas são de afirmação: o texto às vezes diz mais do que os resultados sustentam, ou omite um
número que pesa contra a conclusão. É isso que a banca tende a perguntar.

### Aplicado (só forma, sem mexer na redação)

- **Referências:** letras 2025a e 2025b também na lista, no campo `year` do `referencias.bib`.
- **Siglas:** "p.p." saiu da lista, porque não aparece no texto. PCA entrou, e o Referencial
  passou a indicar "(PCA)" ao lado de "análise de componentes principais"
  (`docs/artigo/capitulos/03-referencial-teorico.tex:122`).
- **ABSTRACT:** o título não fica mais sozinho no pé da página 10; o *abstract* inteiro está na
  página 11. O total continua em 35 páginas.
- **Equação 4:** "max(1,4826 · MAD; 1)", com ponto e vírgula entre os argumentos.

O registro técnico está no item 8 da D58, em `docs/decisoes.md`.

### Para você resolver

Os caminhos abaixo são relativos a `docs/artigo/capitulos/`. "Custo" é a estimativa de linhas a
mais no PDF. A folga da página 35 é de cerca de 4 linhas: quem acrescenta texto precisa cortar em
outro lugar (seção 7).

#### Importantes

- [ ] **1. Resposta ao problema de pesquisa.**
  - **Onde:** `05-consideracoes-finais.tex:12` responde "sim" a "desempenho comparável ao de
    regras".
  - **Problema:** o IF sozinho fica 12 pontos abaixo: F1 de 68,1 contra 80,2; na validação
    confirmatória, −12,8 [−16,2; −9,3]. O desempenho só é comparável na combinação (H2: 79,0
    × 79,1).
  - **Sugestão:** a resposta honesta é "sozinho, não; combinado com as regras, sim".
  - **Custo:** 0 a 1 linha.
- [ ] **2. "Teste usado uma vez".**
  - **Onde:** `01-introducao.tex:49`, `02-metodologia.tex:26` e `05-consideracoes-finais.tex:32`.
  - **Problema:** a seção de sensibilidade (`04-desenvolvimento.tex:703`) admite que a v2 usou o
    teste da simulação de referência pela segunda vez.
  - **Sugestão:** "uma vez por versão, com a confirmação em cinco simulações novas".
  - **Custo:** 0 a 1 linha em cada lugar.
- [ ] **3. A interpretabilidade é afirmada, mas não foi medida.**
  - **Problema:** o problema de pesquisa pergunta se os alertas são interpretáveis por um
    analista, e a conclusão diz que sim. A evidência é um exemplo (Quadro 8) e o caso do lote
    noturno; nenhum analista avaliou as explicações.
  - **Sugestão:** pôr como limitação. Um número descritivo ajuda: 280 dos 295 alertas do teste
    (94,9%) citam ao menos um atributo raro na explicação; só 15 recebem a mensagem genérica de
    "combinação incomum" (`relatorio/alertas.csv` do experimento).
  - **Custo:** 1 a 2 linhas.
- [ ] **4. Deriva: a combinação também perde.**
  - **Onde:** `04-desenvolvimento.tex:792` a `:799` mostra só o IF e as regras, e a Discussão
    recomenda combinar os dois.
  - **Problema:** com as mudanças de rotina, o F1 da combinação cai de 79,6 para 65,3 (−14,2
    [−21,5; −7,0]), e a precisão, de 79,2 para 56,7 (`results/deriva/.../deriva.md`).
  - **Sugestão:** dar o número; ele reforça o trabalho futuro de reaprender as regras de horário.
  - **Custo:** 1 a 2 linhas.
- [ ] **5. Os 2,13% do "uso real sem rótulos" vieram de rótulos.**
  - **Onde:** `04-desenvolvimento.tex:465` a `:468` e o Quadro 7.
  - **Problema:** pela D40, esse valor é a fração do treino acima do limiar escolhido na validação
    rotulada (semente 0), e o texto o apresenta como um uso sem rótulos.
  - **Sugestão:** dizer de onde vem o valor, e que em outro ambiente ele é um orçamento de
    alertas escolhido pelo analista. A instalação sem rótulos se parece mais com o "IF sem
    rótulos" da Tabela 2 (F1 de 39,3%).
  - **Custo:** 1 linha.

#### Números e definições

- [ ] **6. Duas definições de "detectado" na validação confirmatória.**
  - **Onde:** `04-desenvolvimento.tex:711` e `:712`, a Tabela 3 e `:757` a `:764`.
  - **Problema:** o texto define "detectado pelo IF" pela maioria das dez sementes, que é o que
    os testes usam. Os valores A e B da Tabela 3, porém, são a média nas dez sementes. Por isso
    a conta não fecha:
    - em H1, 87/780 = 11,2, e a tabela diz 10,9;
    - em H3, (20 − 15)/60 = 8,3, e a tabela diz 9,0.

    O `hypotheses.csv` confirma: `value_a` = 0,8440 é a média, e `only_a` = 87 vem da maioria.
  - **Sugestão:** uma frase na nota da Tabela 3.
  - **Custo:** 1 linha.
- [ ] **7. Custo do `auto_explain`.**
  - **Onde:** `04-desenvolvimento.tex:780` atribui ao `auto_explain` "cerca de 10% de latência".
  - **Problema:** os 9,5% são o custo total do registro, de 790,3 para 865,2 µs. O `auto_explain`
    sozinho acrescenta 5,3%, de 821,9 para 865,2 µs. O custo grande dele é o volume de log: de
    539 para 10.079 bytes por comando, 19 vezes mais
    (`results/ambiente/bench_auto_explain__n1000x5_seed20260302.md`).
  - **Custo:** 0.
- [ ] **8. O p95 da latência ficou de fora.**
  - **Onde:** `04-desenvolvimento.tex:98`, que cita só a mediana.
  - **Problema:** na configuração adotada, o p95 sobe 34%, de 2.235,6 para 2.995,4 µs, e a média
    sobe 19,5%, de 900,7 para 1.076,4 µs.
  - **Custo:** 0 a 1 linha.
- [ ] **9. Tamanho da janela.**
  - **Onde:** `04-desenvolvimento.tex:690` a `:693`.
  - **Problema:** na validação, a janela de 15 minutos teve F1 maior que a de 5 (68,8 contra
    61,0; sensibilidade da v2 em `docs/decisoes.md`), e o texto não menciona isso.
  - **Sugestão:** explicar que o F1 por janela não é comparável entre tamanhos de janela, porque
    a unidade e a prevalência mudam.
  - **Custo:** 1 linha.
- [ ] **10. Média de três simulações × agregado.**
  - **Problema:** os dois aparecem rotulados, mas é fácil confundir:
    - 67,2 ± 1,6 é a média das três simulações (`:694`), e 67,3% é o agregado das janelas
      (`:719`);
    - na cobertura da combinação, 86,2% é só a simulação de referência, e 85,9% é o agregado
      (`:721`).
  - **Custo:** 0.
- [ ] **11. "Oito simulações" sem explicação.**
  - **Onde:** `04-desenvolvimento.tex:772`.
  - **Problema:** são as 3 de desenvolvimento mais as 5 confirmatórias, e o texto não diz.
  - **Custo:** 0.
- [ ] **12. Limiar por semente.**
  - **Onde:** `04-desenvolvimento.tex:585`.
  - **Problema:** o texto diz que cada semente "usa o limiar escolhido na validação", como se
    houvesse um só. O parágrafo do desvio-padrão diz que cada semente tem o seu.
  - **Custo:** 0.
- [ ] **13. Regra da explicação.**
  - **Onde:** `04-desenvolvimento.tex:378`, que diz "fração abaixo de 5%".
  - **Problema:** o código usa "no máximo 5%" e exige também valor acima da mediana do
    histórico do usuário (`src/sacla/explain.py:92` a `:95`). O Quadro 7 está certo.
  - **Custo:** 0.
- [ ] **14. "Os resultados aparecem na ordem em que foram obtidos".**
  - **Onde:** `04-desenvolvimento.tex:573`.
  - **Problema:** não é verdade: a v1, mais antiga, aparece depois da v2.
  - **Sugestão:** remover a frase.
  - **Custo:** libera 1 linha.
- [ ] **15. Deriva: o pico de movimento ficou de fora.**
  - **Onde:** `04-desenvolvimento.tex:801` a `:807`, que dá as taxas de alarme falso das outras
    mudanças.
  - **Problema:** falta a do pico de movimento. É a maior taxa do IF (11,0%) e a segunda das
    regras (10,0%, depois dos 32,5% da troca de turno); na combinação, 14,9%.
  - **Também:** o catálogo tem sete mudanças, mas as férias não geram janelas, porque o usuário
    não acessa o banco.
  - **Custo:** 1 linha.
- [ ] **16. "Cerca de 11 pontos a mais".**
  - **Onde:** `05-consideracoes-finais.tex:21`.
  - **Problema:** 11 pontos é o ganho da validação confirmatória (+10,9). Na simulação de
    referência, o ganho foi de 13,1 pontos (86,2 contra 73,1).
  - **Sugestão:** "de 11 a 13 pontos".
  - **Custo:** 0.

#### ABNT e diagramação (pendentes)

- [ ] **17. Siglas que ainda faltam na lista.**
  - **Quais:** UTC, CERT, HTML, CSV, YAML, WSL, RAM, SSD e NVMe, todas usadas no texto.
  - **Limite:** a página de siglas comporta mais 4 itens. Com 5, a lista passa para uma segunda
    página, e o PDF fica com 36 (teste numa cópia, com duas passadas do pdflatex).
  - **Escolha, com o orientador:**
    - as 4 mais importantes (sugestão: UTC e CERT, que o leitor pode não conhecer, e YAML e
      CSV);
    - escrever por extenso as outras no texto, sem sigla;
    - ou reduzir o espaço entre os itens da lista, o que mexe no modelo.
- [ ] **18. Folha de aprovação:** faltam o nome do membro da banca e a data
  (`docs/artigo/main.tex:147` e `:148`).
- [ ] **19. Saito e Rehmsmeier (2015):** o `.bib` tem `pages = {e0118432}`, que sai como "p.
  e0118432". Os outros artigos com número de artigo usam "art." no campo `number`, como diz o
  cabeçalho do `.bib`.
- [ ] **20. Declaração de IA:** a linha 19 diz "pelo autor" e a 27, "pelos autores". Pode ser
  de propósito (as decisões são suas; a responsabilidade é dos dois autores do artigo): confira.
- [ ] **21. Lugar:** a nota de rodapé do autor escreve "Santa Rosa-RS" (`docs/artigo/main.tex:138`);
  a capa, "Santa Rosa/RS".

#### Pontos de melhoria

- [ ] **22. Endereço do repositório.**
  - **Problema:** o texto manda o leitor ao repositório umas seis vezes, mas nunca dá o
    endereço. Sem ele, não dá para verificar a reprodutibilidade.
  - **Sugestão:** o remoto configurado é `github.com/danielhennig/TCC-0.1`. Se ele for público,
    uma linha na Apresentação resolve.
  - **Custo:** nenhum no total, porque a Apresentação tem página própria.
- [ ] **23. Por que o Isolation Forest.**
  - **Problema:** no corte para 35 páginas saiu a frase sobre Goldstein e Uchida (2016), a única
    justificativa comparativa da escolha do algoritmo (está em `git show 32e73e9`).
  - **Sugestão:** voltar com ela; a referência volta sozinha à lista quando for citada.
  - **Custo:** cerca de 2 linhas.
- [ ] **24. Trabalhos relacionados param em 2017.**
  - **Problema:** a banca pode perguntar o que mudou desde então.
  - **Sugestão:** acrescentar um ou dois trabalhos de 2019 a 2025.
  - **Custo:** 2 a 4 linhas, mais as referências.
- [ ] **25. Modelo de ameaça.**
  - **Problema:** o texto não diz que o SACLA supõe que o log é íntegro. Um superusuário pode
    mudar a configuração de log ou apagar os arquivos.
  - **Sugestão:** uma frase nas ameaças à validade.
  - **Custo:** 1 linha.
- [ ] **26. LGPD do próprio log.**
  - **Problema:** com todos os comandos registrados, o jsonlog guarda o texto completo de cada
    comando, inclusive dados pessoais escritos nele, e o SACLA processa o comportamento dos
    funcionários. A Introdução usa a LGPD como motivação, e o assunto fica aberto.
  - **Sugestão:** uma frase sobre retenção e acesso ao log.
  - **Custo:** 1 linha.
- [ ] **27. Prevalência.**
  - **Problema:** o teste tem 7,2% de janelas anômalas; na prática, a proporção é muito menor.
  - **Estimativa do assistente, que não está nos resultados:** com o *recall* e a taxa de alarmes
    falsos médios da Tabela 2 e prevalência de 0,72%, a precisão do IF cairia de 76,5% para
    cerca de 23%, e a das regras, de 96,7% para cerca de 73%.
  - **Sugestão:** é um argumento forte a favor das regras e da triagem humana. Se for usar,
    gere o número com um script versionado.
  - **Custo:** 1 a 2 linhas.
- [ ] **28. Imagem pgvector sem explicação.**
  - **Problema:** ela aparece no Quadro 5, num trabalho que diz não usar extensões.
  - **Explicação:** pela D1, ela só existe porque o schema da Pagila cria a extensão `vector`;
    o SACLA não a usa.
  - **Custo:** 0 a 1 linha.
- [ ] **29. Nome do contêiner.**
  - **Onde:** `04-desenvolvimento.tex:266`.
  - **Problema:** o contêiner `sacla` executa o simulador, e o SACLA roda no `analise`. Isso
    confunde quem lê.
  - **Custo:** 0.
- [ ] **30. A ferramenta não implementa a configuração recomendada.**
  - **Problema:** a Discussão recomenda IF ∪ regras, mas as regras existem só na avaliação.
  - **Sugestão:** dizer isso com clareza, nas limitações ou nos trabalhos futuros.
  - **Custo:** 1 linha.
- [ ] **31. Classificação da pesquisa.**
  - **Problema:** com hipóteses pré-registradas e testes estatísticos, a pesquisa não é só
    "exploratória e descritiva".
  - **Custo:** 0.
- [ ] **32. Volume de log.**
  - **Problema:** o benchmark dá cerca de 10 KB por comando, mas a simulação gerou 427 MB para
    107.909 comandos, cerca de 4 KB por comando.
  - **Sugestão:** mostrar o número real ou explicar a diferença.
  - **Custo:** 0 a 1 linha.

Os itens 14, 16 e os de custo 0 podem ser feitos sem risco para o limite de páginas. Os itens 1,
2, 4, 5 e 6 são os que mais importam para a banca, e cada um acrescenta uma ou duas linhas.

## Overleaf

O pacote para o Overleaf é gerado de novo por `python tasks.py artigo`, em
`data/artigo/SACLA-artigo-overleaf.zip`.

- Se o projeto no Overleaf tiver edições que não estão no repositório, junte-as à mão antes de
  enviar o pacote novo.
- Senão, o pacote novo as apaga.
- Depois de enviar, confira no Overleaf se o PDF tem 35 páginas.
