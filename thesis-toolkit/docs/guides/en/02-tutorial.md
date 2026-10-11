# Tutorial: from installation to the delivery PDF

A walk through the whole work, in the order you do it. Each step points to the guide with details.
Back to the [index](README.md).

## Five rules that avoid 90% of problems

1. **You edit only three places:** `.env` (your data), `thesis/content/` (your text) and, now and then,
   `thesis/main.tex` (template and optional elements).
2. **Preferences do not go in `thesis-toolkit/latex/` or `thesis-toolkit/latex/components/`.** If your course wants something different, that is a
   template: see [templates](04-templates.md).
3. **Optional is commented in `thesis/main.tex`:** dedication, epigraph, lists, glossary, index. Remove
   the `%` from the `\input` to switch it on.
4. **Always build with [`make`](https://www.gnu.org/software/make/)** (or the editor shortcuts). It generates `thesis/.cache/env.tex` from
   `.env` and runs the right [BibTeX](https://ctan.org/pkg/bibtex). Calling `pdflatex` by hand skips both.
5. **The text is normally in Portuguese, in UTF-8.** Accents work everywhere, including `.bib`.

## 1. Prepare

1. Fork the repository or use it as a template. Install [Docker](https://www.docker.com/) and, if you want, Make
   ([getting started](01-getting-started.md)).
2. `make thesis:setup T=<template>` (`abnt/generic`, `poli-usp/pece/mba-software-engineering`, `pucsp/computer-science`...;
   `make thesis:template` lists them). It replaces `thesis/main.tex` with the template's and creates `.env`
   ([setup](04-templates.md#starting-point-make-setup)). By hand instead: `make thesis:env` and the
   `\newcommand{\templatename}{...}` line of `thesis/main.tex`, the only place that sets the template.
3. Fill in `.env` ([metadata](05-metadata-env.md)). `TITLE` capitalizes only the first letter,
   proper names and scientific names.
4. `make thesis:build:main`. The PDF lands in `thesis/output/Monograph_<Author>_<template>_<date-time>.pdf`.

## 2. The daily cycle

Edit `thesis/content/`, run `make thesis:build:main`, open the newest PDF in `thesis/output/`. The build repeats [LaTeX](https://www.latex-project.org/)
and BibTeX until the table of contents and references settle, so one run is enough. You do not need
to know LaTeX to start; the [learning resources](13-learning-resources.md) have short tutorials.

## 3. Front matter

| Element | File | What to do |
| --- | --- | --- |
| Cover, title page | generated from `.env` | Nothing. Check the PDF. `VERSION="Corrigida"` after the defense |
| Cataloging card and authorization | `thesis/content/front-matter/CatalogCard.tex` | Replace the placeholder with the library card |
| Approval sheet | `ApprovalSheet.tex` | Nothing. Names and date stay blank until the defense |
| Dedication, epigraph | `Dedication.tex`, `Epigraph.tex` | Optional; uncomment in `thesis/main.tex`. They have no title |
| Acknowledgements | `Acknowledgements.tex` | Mention CAPES or FAPESP if they funded you |
| Abstract (Portuguese and English) | `AbstractPortuguese.tex`, `AbstractEnglish.tex` | One paragraph, 150 to 500 words, `\palavraschave{one, two, three}` |
| Lists | `thesis/main.tex` | Switch on those with 5 or more items; edit the acronyms list |

More in [front matter](06-front-matter.md).

## 4. Chapters

They live in `thesis/content/chapters/01-introduction` to `05-final-considerations`. Content is plain LaTeX:

```latex
\section{Motivation}
\subsection{Context}
```

Numbering, table of contents and heading style are automatic. For a new chapter, create
`thesis/content/chapters/NN-name/Name.tex` starting with `\chapter{Title}` and add the `\input` to
`thesis/main.tex`. Every section needs its own text, not only its subsections.

**Section 1.5, generative AI use.** The introduction has a required section: "Uso de Inteligência
Artificial (IA) Generativa". Declare whether you used AI tools and how, or say you did not. See
[generative AI](17-generative-ai.md).

## 5. Figures, tables and boxes

Images go in `thesis/assets/`. The environments handle title, label and source:

```latex
\begin{figura}{arch}{Proposed architecture}{The author (2026).}
    \includegraphics[width=0.8\textwidth]{thesis/assets/architecture.png}
\end{figura}

As Figure~\ref{fig:arch} shows, ...
```

- Labels get prefixes: `fig:`, `tab:`, `qua:`, `alg:`.
- **End the source with a period.** It prints as `Fonte: The author (2026).` ("Fonte" means source).
- Tables use `tabela` with the same arguments. Diagrams: `\figuramermaid` and `\figurabpmn`.

## 6. Citations and references

Add entries to `thesis/content/ref.bib` (classic BibTeX, UTF-8) and cite:

```latex
According to \citeonline{silva2020}, ...      % Silva (2020)
... as shown \cite{silva2020}.                % (Silva, 2020) or (SILVA, 2020), by template
\cite[p.~12]{silva2020}                       % direct quote: the page is required
```

Delete the three demonstration entries at the top of `ref.bib`. **Keep** `thesis/content/abnt-options.bib`.
`make thesis:lint:bib` validates the file. More in [citations and references](09-citations-and-references.md).

## 7. Before delivering

1. No `[PLACEHOLDER]` left in `.env` or `thesis/content/`.
2. `make thesis:lint` passes. 3. `make thesis:test:pdf` passes ([tests](16-tests-and-releases.md)).
4. The cataloging card is in place (if your template uses one) and `VERSION` is right.
5. Deliver only the PDF. `thesis-toolkit/docs/` and `thesis-toolkit/docs/examples/` stay out.

## 8. Publish a version

```bash
git tag v1.0.0 && git push origin v1.0.0
```

The release comes out with the PDF, the compressed source and the tests already run
([tests and releases](16-tests-and-releases.md)).

## Common problems

| Symptom | Cause and fix |
| --- | --- |
| "`thesis/.cache/env.tex` not found" | You ran `pdflatex` or `latexmk` directly. Use `make` |
| "`.env` not found" or missing value | Run `make thesis:env`. Every required key needs a value |
| Build fails and `thesis/.cache/` stays | Open `thesis/.cache/main.log` and find the first line that starts with `!`. `make thesis:clean:all` resets |
| Changing the template changes nothing | It only counts in `\newcommand{\templatename}{...}` of `thesis/main.tex` |
| Blank pages in the PDF | `abnt/generic` is two-sided like a printed thesis; course templates are one-sided |
| `(?)` or `??` in a citation | Usually the first pass; `make` repeats. If it persists, the key is not in `ref.bib` |
| Strange accents in references | `.bib` must be UTF-8. The build uses `bibtexu`, which understands accents |
