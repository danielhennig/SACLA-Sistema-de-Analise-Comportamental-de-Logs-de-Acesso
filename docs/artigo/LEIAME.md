# Artigo do TCC (modelo LaTeX da UNIJUÍ)

Projeto LaTeX do trabalho em formato de artigo, a partir do modelo do curso
([dornelles/tcc-artigo-template-latex](https://github.com/dornelles/tcc-artigo-template-latex),
*commit* `b4f7dce`, de 17/08/2026). Os arquivos `unijui.sty`, `abntex2cite.sty` e
`figuras/00-capa/logo_unijui.png` são do modelo, sem alterações de conteúdo (o repositório guarda
os `.sty` com fim de linha LF, e o original usa CRLF), com uma exceção: duas linhas do
`abntex2cite.sty` voltaram ao original do abnTeX2 para as citações entre parênteses seguirem a
NBR 10520:2023 (ver Convenções e a D58 de `docs/decisoes.md`). O conteúdo é o mesmo da monografia (`docs/monografia/`), condensado.

## Compilar

- **No Overleaf:** em *New Project > Upload Project*, envie `data/artigo/SACLA-artigo-overleaf.zip`
  (gerado por `python tasks.py artigo`) ou um .zip desta pasta. O compilador é o padrão
  (pdfLaTeX), com `main.tex` como documento principal.
- **Localmente:** `python tasks.py artigo` compila numa cópia temporária, no contêiner `latex`
  (pdflatex, bibtex, pdflatex duas vezes), e gera em `data/artigo/` o `SACLA-artigo.pdf` e o
  `SACLA-artigo-overleaf.zip`. O único aviso esperado é uma caixa 12 pt larga demais na capa,
  que também aparece no modelo original.
- **Avisos esperados no Overleaf**, todos do modelo ou da classe: babel `brazil` obsoleto (vem
  do `abntex2.cls`), `\settocpreprocessor` obsoleto (abnTeX2/memoir) e `subfig` antigo
  (carregado pelo `main.tex` do modelo).

## Estrutura

| Arquivo | Conteúdo |
|---|---|
| `main.tex` | dados do trabalho, resumo, abstract, siglas e a ordem dos capítulos |
| `capitulos/01-introducao.tex` a `05-consideracoes-finais.tex` | texto, na estrutura do modelo |
| `apendices/apendice-a.tex` a `apendice-d.tex` | configuração de log, reprodução do experimento, resultados por semente e trechos do código do SACLA; **fora do PDF desta versão** (ver Limite de páginas) |
| `declaracoes/declaracao-uso-ia.tex` | declaração sobre o uso de IA generativa |
| `referencias.bib` | 29 referências, conferidas na fonte, e a opção de citação `sacla-cite-style`; 27 citadas no texto. `goldstein2016` (sem citação desde o corte da D58) e `le2021` (conferida, mas não coube) ficam fora da lista, porque o BibTeX só lista as citadas |
| `figuras/04-desenvolvimento/` | figuras do Desenvolvimento, copiadas de `results/` e de `docs/monografia/figuras/`; o texto usa só `arquitetura_testes.png` e `arquitetura_sacla.png`, e as outras ficam para recolocar |

Os números do texto vêm de `results/` (os mesmos da monografia).

## Limite de páginas

O artigo deve ter **no máximo 35 páginas** (orientação recebida na Fase 11; D58 de
`docs/decisoes.md`). O limite foi lido como o total do PDF, com os elementos pré-textuais
(11 páginas fixas do modelo) e as referências.
- Para caber, saíram os quatro apêndices (com os códigos do Apêndice D), oito figuras, três
  tabelas e o código do processo de Poisson, e o texto foi condensado. Tudo continua no
  repositório; a lista está em `docs/REVISAO-BANCA.md`.
- `python tasks.py artigo` avisa ("ATENÇÃO: N páginas") quando o PDF passa de 35. Na última
  compilação (item 9 da D58), a última página tinha folga de cerca de 44 pt: 2 linhas de texto
  ou 3 de referência.
- O Overleaf usa um TeX Live mais novo que o do contêiner (2022), e as quebras de linha podem
  mudar um pouco: confira o total de páginas lá depois de enviar o .zip e depois de cada
  reescrita.
- **Para recolocar um apêndice** (se o limite não contar os pós-textuais): descomente, no
  `main.tex`, o bloco `apendicesenv` e a linha do apêndice; as remissões a ele no texto também
  precisam voltar.

## O que falta preencher

Os campos entre colchetes são do autor e não estão no repositório:

- `main.tex`:
  - `\orientador`, o segundo nome em `\autoresartigo` e a titulação do(a) orientador(a);
  - os e-mails institucionais;
  - `\professordabanca` e `\datadabanca`.
- `main.tex`, texto de apresentação: conferir com o(a) orientador(a).
- `declaracoes/declaracao-uso-ia.tex`: conferir se a descrição corresponde ao uso feito e, se
  a coordenação tiver um modelo próprio de termo, usá-lo (recomendação da banca).
- Correções da banca ainda abertas: `docs/REVISAO-BANCA.md`.

## Convenções

- Seções e subseções não são numeradas no modelo; as remissões no texto são pelo nome da seção.
- Figuras, tabelas e quadros seguem os exemplos do modelo: minipage, `\legend{Fonte: ...}` e
  `\legend{Nota: ...}`.
- Tabelas de dados numéricos usam booktabs, sem bordas laterais; quadros, de conteúdo textual,
  têm todas as bordas. As colunas de texto dos quadros usam o tipo `L{largura}`, alinhado à
  esquerda, definido em `main.tex`.
- Figuras em PNG **RGB, sem transparência**. Com canal alfa (RGBA, o padrão do matplotlib), o
  pdfTeX recomprime cada imagem em toda passada: as figuras RGBA quase dobravam o tempo de
  compilação e faziam o Overleaf gratuito estourar o tempo. Para converter uma figura nova:
  `Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")` (Pillow).
- Códigos (`lstlisting`) com o título na própria listagem ("Código N", acima) e
  `\legend{Fonte: ...}` abaixo, dentro do float `blococodigo` (definido em `main.tex` com o
  `\newfloat` do memoir), para a listagem e a fonte não se separarem entre páginas. Esse float
  não leva `\caption`. No Apêndice D (fora do PDF desta versão), sem texto corrido entre os
  códigos, cada um fica numa `minipage`. Linhas de código com até cerca de 64 caracteres, para
  não quebrarem.
- Códigos em `\ttfamily\footnotesize`, o mesmo corpo da fonte reduzida dos quadros e tabelas.
- Lista de siglas com 0,1 cm entre os itens, para as 31 caberem em uma página. A lista
  `symbols` do memoir copia `\parsep` para `\parskip`; por isso os dois são definidos dentro
  dela, no `main.tex`.
- `\@secpenalty=0` no `main.tex`: sem isso, o LaTeX prefere quebrar a página antes de um título
  e deixa em branco o fim da página anterior.
- O endereço do repositório, na Apresentação, usa `\href` com `\allowbreak`: dentro do argumento
  de `\textoapresentacao`, o `\url` não quebra a linha.
- `\iforest` escreve *Isolation Forest* em itálico.
- Autores institucionais no `.bib` usam `{\relax Nome}`, que deixa a referência em maiúsculas e
  a citação em caixa mista (NBR 6023 e NBR 10520).
- Citações conforme a NBR 10520:2023: `\cite` dá "(Bertino; Sandhu, 2005)" e `\citeonline`,
  "Bertino e Sandhu (2005)". Para isso:
  - o `main.tex` passa a opção `sacla-cite-style` ao `abntex2cite`;
  - essa opção é uma entrada `@ABNT-options` do `referencias.bib`, que liga o estilo
    `(Author, YEAR)` do `abntex2-alf.bst`;
  - a entrada pronta do abnTeX2 (`abnt-cite-style=AuthorYEAR`) não serve: o BibTeX a recusa
    como repetição de `abnt-cite-style=AUTHORYEAR`, porque compara chaves sem distinguir
    maiúsculas;
  - no `abntex2cite.sty`, o `\cite` voltou a usar o rótulo IMPL ("Autor; Autor"), que o modelo
    tinha trocado pelo EXPL ("Autor e Autor").
- Referências conforme a NBR 6023:2018: sem o pacote backref ("Citado na página...") e com o
  endereço eletrônico sem `< >`. Os eventos usam `organization`, `conference-number`,
  `conference-year` e `conference-location`, e o `booktitle` é "Proceedings [\ldots]". Quando
  não há lugar de publicação, o campo `address` leva `[S. l.]`.
