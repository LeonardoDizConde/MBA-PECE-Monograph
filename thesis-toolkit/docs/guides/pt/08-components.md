# Componentes (`thesis-toolkit/latex/components/`)

Componentes são atalhos que escondem o código repetitivo da ABNT: você escreve
`\begin{figura}` e o título, o rótulo e a fonte saem no lugar certo. Os nomes e os
rótulos impressos ficam em português de propósito, porque é isso que se digita e que
aparece na tese. Cada componente tem uma demonstração em `thesis-toolkit/docs/examples/<nome>/`
(`make thesis:build:examples`). Voltar ao [índice](README.md).

Cada componente é um arquivo em `thesis-toolkit/latex/components/` (`figura.tex`, `tabela.tex`,
`diagrama.tex`...). O `thesis-toolkit/latex/components.tex` só os liga com `\input`. Para desligar um,
comente a linha. Para criar o seu, escreva `thesis-toolkit/latex/components/<assunto>/<nome>.tex` e acrescente o
`\input` (a ordem importa: o `diagram` usa o `figure`).

## Figura, tabela, quadro e algoritmo

```latex
\begin{figura}{rótulo}{título}{fonte}      ... \end{figura}
\begin{tabela}{rótulo}{título}{fonte}      ... \end{tabela}
\begin{quadro}{rótulo}{título}{fonte}      ... \end{quadro}
\begin{algoritmo}{rótulo}{título}{fonte}   ... \end{algoritmo}
```

- O título vai acima e a "Fonte:" abaixo (seções 2.6 e 2.7). Referencie com
  `Figura~\ref{fig:rotulo}`, `Tabela~\ref{tab:rotulo}`, `Quadro~\ref{qua:rotulo}` e
  `Algoritmo~\ref{alg:rotulo}`.
- **`[legenda]` opcional no fim**, `\begin{figura}{rótulo}{título}{fonte}[legenda]`,
  imprime uma nota explicativa entre o conteúdo e a "Fonte:", em fonte reduzida. É o
  sentido literal de "legenda" na seção 2.6 (o bloco de baixo), por isso o texto de cima
  se chama sempre "título" aqui.
- **Termine a fonte com ponto**: `{O autor (2025).}`. Os modelos das Diretrizes fecham a
  linha com ponto e a macro não o acrescenta. "Fonte:" e "Legenda:" saem em 10 pt.
- `quadro` é o Quadro da ABNT: conteúdo textual ou comparativo, com numeração própria,
  distinto da Tabela. Pela 2.6 é ilustração, então o título vai **acima**. A lista é
  `\listadequadros` (comentada no `thesis/main.tex`).
- `algoritmo` embrulha o `algorithm2e`, para protocolos e pseudocódigo.
- Tabelas seguem o IBGE: sem traços verticais, com traços horizontais mais fortes em
  volta do cabeçalho (`booktabs`: `\toprule`, `\midrule`, `\bottomrule`). O template do
  curso desenha grade ([templates](04-templates.md#tabelas-com-grade-sem-digitar-)).
- Tabela que atravessa páginas (2.7-e: cabeçalho repetido e "continua", "continuação",
  "conclusão") usa `longtable`. Ele não vem embrulhado, porque `\endfirsthead`,
  `\endhead`, `\endfoot` e `\endlastfoot` precisam ficar dentro do corpo. Copie
  `thesis-toolkit/docs/examples/long-table/`.
- Citação longa: `\begin{citacao}` (em `components/quotation.tex`) dá exatamente 4 cm de
  recuo; o abntex2 sozinho soma cerca de 1 cm a mais.

## Diagramas Mermaid

```latex
\figuramermaid{rótulo}{título}{fonte}{nome-do-arquivo}[legenda opcional]
```

O [LaTeX](https://www.latex-project.org/) não entende [Mermaid](https://mermaid.js.org/). A ponte tem duas etapas:

1. Escreva `thesis/assets/diagrams/nome-do-arquivo.mmd` (veja
   `thesis-toolkit/docs/examples/mermaid/example-flow.mmd`). Antes de cada compilação, as ferramentas
   de `thesis-toolkit/tools/scripts/` convertem todo `.mmd` em `thesis/.cache/diagrams/nome-do-arquivo.pdf` com o
   `mmdc` (mermaid-cli, no [Docker](https://www.docker.com/) ou instalado). Sem nenhum `.mmd`, nada acontece e a
   imagem do mermaid-cli nem é baixada.
2. `\figuramermaid` insere esse PDF numa `figura` ABNT.

Se o PDF não existir (por exemplo, você chamou o `pdflatex` direto), aparece um aviso na
página em vez de a compilação quebrar. A conversão avulsa é `make thesis:build:diagrams`. O mesmo
`.mmd` funciona em documentos Markdown ([Markdown PDF](12-markdown-pdf.md)).

## Diagramas BPMN

```latex
\figurabpmn{rótulo}{título}{fonte}{nome-do-arquivo}[legenda opcional]
```

[BPMN 2.0](https://www.omg.org/spec/BPMN/2.0/) é o padrão (OMG, ISO/IEC 19510) para
processos de negócio. Funciona como o Mermaid, mas a fonte é o arquivo `.bpmn` (XML) que
os modeladores gravam.

1. Desenhe no [Camunda Modeler](https://camunda.com/download/modeler/), no
   [bpmn.io](https://demo.bpmn.io/), no Bizagi ou no draw.io (exportando BPMN) e salve em
   `thesis/assets/diagrams/nome-do-arquivo.bpmn` (exemplo:
   `thesis-toolkit/docs/examples/bpmn/example-process.bpmn`). O arquivo precisa da parte gráfica
   (`bpmndi:BPMNDiagram`), que os modeladores já gravam.
2. Antes de cada compilação, o `thesis-toolkit/tools/scripts/python/devtools/adapters/bpmn_render.py` lê o XML (o
   modelo e a posição de cada elemento) e desenha o PDF, vetorial e ajustado ao
   tamanho do diagrama. É **[Python](https://www.python.org/) puro, só com a biblioteca padrão**: sem Node, sem
   navegador e sem internet. Com Docker, roda no `python3` do container do [TeX Live](https://www.tug.org/texlive/)
   (o computador não precisa de Python se você usa o shell); no modo nativo, usa o
   `python3` instalado.
3. `\figurabpmn` insere o PDF numa `figura` ABNT. É o mesmo comando do `\figuramermaid`;
   só o nome documenta a fonte.

O nome do arquivo deve ser único entre `.mmd` e `.bpmn`, pois os dois geram
`thesis/.cache/diagrams/<nome>.pdf`.

**O que o desenhista cobre:** eventos (início, fim, intermediários e de borda, com
marcadores de mensagem, temporizador, sinal e término), tarefas e subprocessos,
gateways (exclusivo, paralelo, inclusivo e baseado em evento), piscinas e raias, fluxos
de sequência e de mensagem, associações, anotações de texto e objetos de dados. **O que
não desenha:** ícones de tipo de tarefa (usuário, serviço), marcadores de repetição e
alguns marcadores de evento (erro, escalonamento). O nome e o tipo continuam no
diagrama. O desenho segue a posição gravada pelo modelador, então confira o resultado no
`thesis-toolkit/docs/examples/bpmn/example.pdf` antes de entregar.

## Notas de rascunho

`\pendencia{texto}` cria uma nota destacada. Para escondê-las todas na versão final,
troque a linha do `todonotes` em `thesis-toolkit/latex/packages.tex` por
`\usepackage[disable]{todonotes}`.

## Palavras-chave

`\palavraschave{um, dois, três}` imprime os termos separados por `\kwdelim` (ponto, por
padrão) e termina com ponto. Um template troca o separador com
`\renewcommand{\kwdelim}{, }`.

## Alíneas (2.3.1 e 2.3.2)

`alineas` e `subalineas` vêm do abntex2: itens `a)` terminados em `;` (o último em `.`) e
subitens com traço. O template do curso só troca o rótulo por um marcador.

## Outras regras com exemplos

`thesis-toolkit/docs/examples/` também cobre numeração de seções, abreviaturas (primeira menção por
extenso, depois a sigla entre parênteses, 2.4), equações (centralizadas e numeradas,
2.5), destaques e notas de rodapé, citações (direta curta e longa, indireta, *apud*) e
gráficos. Para citações, veja [citações e referências](09-citations-and-references.md).
