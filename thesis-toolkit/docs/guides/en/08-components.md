# Components (`thesis-toolkit/latex/components/`)

Components are shortcuts that hide repetitive ABNT code: you write `\begin{figura}` and the title,
label and source come out in the right place. Names and printed labels stay in Portuguese on purpose,
because that is what you type and what appears in a Portuguese thesis. Each component has a demo in
`thesis-toolkit/docs/examples/<name>/` (`make thesis:build:examples`). Back to the [index](README.md).

Each component is a file in `thesis-toolkit/latex/components/`. `thesis-toolkit/latex/components.tex` only switches them on with
`\input`. To turn one off, comment its line. To create your own, write
`thesis-toolkit/latex/components/<subject>/<name>.tex` and add the `\input` (order matters: `diagram` uses `figure`).

## Figure, table, box and algorithm

```latex
\begin{figura}{label}{title}{source}      ... \end{figura}
\begin{tabela}{label}{title}{source}      ... \end{tabela}
\begin{quadro}{label}{title}{source}      ... \end{quadro}
\begin{algoritmo}{label}{title}{source}   ... \end{algoritmo}
```

- Title above and "Fonte:" (source) below. Reference with `Figura~\ref{fig:label}`,
  `Tabela~\ref{tab:label}`, `Quadro~\ref{qua:label}` and `Algoritmo~\ref{alg:label}`.
- **Optional `[legend]` at the end** prints an explanatory note between the content and the source.
- **End the source with a period**: `{The author (2025).}`.
- `quadro` is the ABNT "box": textual or comparative content with its own numbering, distinct from
  a table. Title goes **above**. List: `\listadequadros`.
- Tables follow IBGE: no vertical rules, stronger horizontal rules around the header (`booktabs`).
  The course template draws a grid.
- Tables crossing pages use `longtable`; copy `thesis-toolkit/docs/examples/long-table/`.
- Long quote: `\begin{citacao}` gives exactly a 4 cm indent.

## Mermaid diagrams

```latex
\figuramermaid{label}{title}{source}{file-name}[optional legend]
```

[LaTeX](https://www.latex-project.org/) does not understand [Mermaid](https://mermaid.js.org/). Write `thesis/assets/diagrams/file-name.mmd`
(example: `thesis-toolkit/docs/examples/mermaid/example-flow.mmd`). Before each build the tools convert every `.mmd` to
`thesis/.cache/diagrams/file-name.pdf` with `mmdc`; `\figuramermaid` inserts it in an ABNT figure. With no
`.mmd`, nothing happens. Standalone conversion: `make thesis:build:diagrams`.

## BPMN diagrams

```latex
\figurabpmn{label}{title}{source}{file-name}[optional legend]
```

[BPMN 2.0](https://www.omg.org/spec/BPMN/2.0/) is the standard for business processes. Draw in
[Camunda Modeler](https://camunda.com/download/modeler/), [bpmn.io](https://demo.bpmn.io/), Bizagi or
draw.io (exporting BPMN) and save to `thesis/assets/diagrams/file-name.bpmn` (example:
`thesis-toolkit/docs/examples/bpmn/example-process.bpmn`). The file needs the graphic part (`bpmndi:BPMNDiagram`),
which modelers already write. Before each build, `thesis-toolkit/tools/scripts/python/devtools/adapters/bpmn_render.py` reads the
XML and draws the PDF in **pure [Python](https://www.python.org/), standard library only**: no Node, no browser, no internet.

**Covered:** events (start, end, intermediate, boundary, with message, timer, signal and terminate
markers), tasks and subprocesses, gateways (exclusive, parallel, inclusive, event-based), pools and
lanes, sequence and message flows, associations, text annotations, data objects. **Not drawn:** task
type icons (user, service), loop markers and some event markers (error, escalation). Check the result
in `thesis-toolkit/docs/examples/bpmn/example.pdf` before delivering.

## Draft notes, keywords, lists

`\pendencia{text}` creates a highlighted note (hide all by setting `todonotes` to `[disable]` in
`thesis-toolkit/latex/packages.tex`). `\palavraschave{one, two, three}` prints the keywords separated by `\kwdelim`
(a period by default; a template may change it with `\renewcommand{\kwdelim}{, }`). `alineas` and
`subalineas` give `a)` items ending in `;` (the last in `.`).

## More rules with examples

`thesis-toolkit/docs/examples/` also covers section numbering, acronyms (first mention in full, then the acronym in
parentheses), equations, footnotes, citations (short and long direct, indirect, *apud*) and charts.
