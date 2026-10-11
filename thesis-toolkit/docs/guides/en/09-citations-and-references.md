# Citations and references

Sections 4 to 7 of the guidelines. The system is author-date ("alphabetic", 5.1), through
`abntex2cite` in `[alf]` mode and the `abntex2-alf` style (classic [BibTeX](https://ctan.org/pkg/bibtex), not [Biber](https://github.com/plk/biber)). References live
in `thesis/content/ref.bib`. Back to the [index](README.md).

## How to cite

| You want | Write | Result |
| --- | --- | --- |
| In parentheses | `\cite{key}` | `(Silva, 2020)` or `(SILVA, 2020)`, by template |
| In the flow of text | `\citeonline{key}` | `Silva (2020)` |
| With page (direct quote requires it) | `\cite[p.~12]{key}` | `(Silva, 2020, p. 12)` |
| Short quote (up to 3 lines) | inside the paragraph, double quotes | |
| Long quote | `\begin{citacao}...\end{citacao}` | 4 cm indent, smaller font, no quotes |
| *Apud* | see `thesis-toolkit/docs/examples/citations/` | |
| Latin expressions (`ibid.`, `op. cit.`) | footnotes only; avoid | 4.8 |

Every cited work must be in the references, and vice versa.

### Author name case

The 5th-edition examples use mixed case: `(Cervo; Bervian; Da Silva, 2007, p. 32)`. The older NBR 10520
style uses capitals: `(SILVA, 2020)`. The template chooses (`\templatecitestyle`): `abnt/generic` uses mixed
case; the course templates, capitals. Technically, the style option `abnt-cite-style` has two values
whose keys differ only in case, which BibTeX cannot tell apart; so the package loads with
`no-abnt-option-file` and both options live in `thesis/content/abnt-options.bib`. **Keep that file.** It is
separate from `ref.bib` because `make thesis:lint:bib` rejects keys containing `=`.

## The reference list

Title `REFERÊNCIAS` (references), centered, unnumbered; alphabetical, single spacing, blank line
between entries, left-aligned; surnames in capitals and title in **bold**. A footnote on the title
cites the norm (`thesis-toolkit/latex/components/citations-and-references/references.tex`). Online document: `Disponível em: <URL>. Acesso
em: 8 abr. 2013.` ("Available at ... Accessed on ...").

### Entry types in `ref.bib`

Use classic BibTeX types (`book`, `article`, `inproceedings`, `phdthesis`, `mastersthesis`,
`techreport`, `misc`, `manual`) with `address` (not `location`) and `year`. **Do not** run
`biber --tool` to "clean" the file: it renames fields to [BibLaTeX](https://ctan.org/pkg/biblatex) names and deletes all comments.
`make thesis:lint:bib` only validates. Delete the three demonstration entries at the top.

### Accents, institutional authors, engine

- **Accents work.** `thesis-toolkit/tools/config/latexmkrc` runs `bibtexu` (UTF-8 BibTeX). Classic `bibtex` cuts strings in
  the middle of accented letters. Write in UTF-8.
- **Institutional author:** capitals and double braces,
  `author = {{INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA}}`.
- **Same author and year** gets `a`, `b` automatically; **no author** cites the first word of the
  title; **four or more authors** use `et al.`
