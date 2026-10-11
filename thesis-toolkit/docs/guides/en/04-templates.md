# Templates

A base (ABNT) and a thin layer per institution. This repository is a **hub**: each school or
university enters with its own template, and you are welcome to add yours
([how to contribute](contributing.md)). Back to the [index](README.md).

## Available templates

`make thesis:template` lists templates with institution, course and description (from the `.meta` files).

| Template | Institution and course | [Word](https://www.microsoft.com/microsoft-365/word) model |
| --- | --- | --- |
| `abnt/generic` | any institution (the base) | [`model.docx`](../../../templates/abnt/generic/word/model.docx) |
| `poli-usp/pece/mba-software-engineering` | USP, Escola Politécnica, PECE, MBA in Software Engineering | [`model.docx`](../../../templates/poli-usp/pece/mba-software-engineering/word/model.docx) |
| `pucsp/computer-science` | PUC-SP, Faculty of Exact Sciences and Technology, Computer Science final project (TCC) | [`model.docx`](../../../templates/pucsp/computer-science/word/model.docx) |

A template's **name** is the path of the course folder inside `thesis-toolkit/templates/`:

```text
<main institution>/<sub-institution, if any>/<course>/<file type>/
  e.g.: poli-usp/pece/mba-software-engineering/tex/template.tex
```

All lowercase, with hyphens, and the course folder is split by **file type**: `tex/`
(`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) and `word/`
(`model.docx`, the Word model). The name goes into `\templatename`, `make thesis:setup T=...` and the PDF
name (slashes become hyphens).

## How to choose

Choose **only in `thesis/main.tex`**, on this line:

```latex
\newcommand{\templatename}{poli-usp/pece/mba-software-engineering}   % or: abnt, pucsp/computer-science
```

No `.env`, environment variable or pipeline option changes the template. What is in `thesis/main.tex`
holds on every machine and on [GitHub](https://github.com/). `make thesis:template` lists templates and marks the one in use.

## Starting point: `make thesis:setup`

Each template has, in `thesis-toolkit/templates/<name>/tex/`, an **example main** (`main.tex`, equal to
`thesis/main.tex` with the `\templatename` line pointing to it) and a **starting `.env`** (`starter.env`, with
university, school, program, area and city already filled in).

```bash
make thesis:setup                       # without T=: menu, pick with ↑ ↓ and Enter
make thesis:setup T=pucsp/computer-science    # or: sh thesis-toolkit/tools/scripts/dev setup pucsp/computer-science
```

- **Without `T=` it opens a menu**: ↑ ↓ (or `j`/`k`, or the number) choose, Enter confirms, `q`
  cancels. Without an interactive terminal (pipeline, redirection) it only lists the templates.
- It **overwrites `thesis/main.tex`** with the template's. If yours was different, a copy stays in
  `thesis/.local/backup/<YYYYMMDDHHMM>/main.tex` (year, month, day, hour and minute; [Git](https://git-scm.com/) ignores it).
- It **swaps the theme** (`thesis/theme.css`, used by `.vscode/settings.json` for the Markdown to
  PDF documents) for the template's `css/theme.css`; the previous one goes to the same backup.
- **Creates `.env`** from the template's `.env`. If `.env` already exists it is kept: it holds
  your data. To start over, delete it and run again.
- Same in [Python](https://www.python.org/) and shell. It builds nothing; the next step is `make thesis:build:main`.

### Going back: `make thesis:restore`

```bash
make thesis:restore                     # without B=: menu of backups, ↑ ↓ and Enter
make thesis:restore B=202610062251      # or: sh thesis-toolkit/tools/scripts/dev restore 202610062251
```

Each menu line shows the id, a readable date and the template of that `thesis/main.tex`. `restore` also
saves the previous `thesis/main.tex` as a new backup, so restoring never loses anything (you can go back
and forth). If the current `thesis/main.tex` already equals the backup, it does nothing. Two backups in
the same minute get a suffix (`202610062251-2`). Backups only hold `thesis/main.tex`; `.env` is never
touched by `setup` or `restore`.

Example mains differ from `thesis/main.tex` only in the template line; a test
(`thesis-toolkit/tests/test_template_mains.py`) enforces that. When you change `thesis/main.tex`, copy
the change to `thesis-toolkit/templates/**/tex/main.tex`.

## `abnt/generic`: the base

File `thesis-toolkit/templates/abnt/generic/tex/template.tex`. Implements ABNT (NBR 14724, 6023, 6024, 10520 and 6028), using the
*USP Guidelines for Presenting Dissertations and Theses*, 5th edition (2024), as the detailed
reference that lists every rule. The other templates inherit from it: print layout (`twoside`,
`openright`), chapters in capitals, keywords separated by periods, abstract preceded by the document
reference, title page with version and concentration area, author-date citations in mixed case,
`(Silva, 2020)`, and a footnote citing NBR 6023 on the References title.

## `poli-usp/pece/mba-software-engineering`: the course layer

Loads `abnt/generic` and changes only what the course *Model* and most previous theses do differently: one-sided
without blank pages, chapter number with a dot (`1. INTRODUÇÃO`), page number at 12 pt, paragraphs
without indent and a blank line between them, tables with full grid, bullets instead of `a)`,
keywords separated by commas, citations `(SILVA, 2020)`, abstract without reference.

## `pucsp/computer-science`: PUC-SP final project

Loads `abnt/generic`. Choices come from the course's old [LaTeX](https://www.latex-project.org/) thesis and the [Overleaf](https://www.overleaf.com/) "Modelo TCC PUCSP
(Computação)" (class `abntpuc`, by João Fouyer, CC BY 4.0).

| Setting | `abnt/generic` | `pucsp/computer-science` |
| --- | --- | --- |
| Pages | two-sided | `oneside`, `openany` |
| Font | Helvetica | Times (`mathptmx`) |
| Cover | abntex2's | university, faculty and course on top, bold capital title, authors at right, city and year |
| Title page | `thesis-toolkit/latex/components/front-matter/front-page.tex` | authors, title, nature of the work in the right half, advisor |
| Cataloging card | yes | **no** (`\tplcatalogfalse`) |
| Approval sheet | yes | **no** (`\tplapprovalfalse`) |
| Abstract | with document reference | without |
| Keywords | separated by periods | separated by commas |
| Citations | `(Silva, 2020)` | `(SILVA, 2020)` |

Per-work data comes from `.env`: `UNIVERSITY`, `SCHOOL`, `PROGRAM`, `ADVISOR`. Several authors: write
the names separated by commas in `AUTHOR`. Captions stay **above** figures and tables, as ABNT requires.
The PDF tests skip the approval sheet for this template (`OMITS` in `.meta`).

## Hooks available to a template

| Hook | Purpose |
| --- | --- |
| `\templateclassoptions` | class options (`oneside`, `openany`, `chapter=TITLE`) |
| `\templatecitestyle` | surname case in citations |
| `\templatekeywords` | PDF metadata keywords |
| `\templatework` | kind of work (`Monografia`, `Trabalho de Conclusão de Curso`) |
| `\templatepreamble` | nature of the work on the title page |
| `\templatecover`, `\templatetitlepage` | own cover and title page |
| `\iftplcatalog`, `\iftplapproval` | switch the cataloging card and approval sheet |
| `\templatesetup` | font, spacing, lists, tables |

## Create your template

1. Copy the folder `thesis-toolkit/templates/pucsp/computer-science/` (simple) or `thesis-toolkit/templates/poli-usp/pece/mba-software-engineering/`
   (complete) to `thesis-toolkit/templates/<institution>/[<sub>/]<course>/` (the sub-institution only if it exists)
   and rename what you need; each file type stays in its own subfolder (`tex/`, `env/`, `meta/`, `css/`, `word/`).
2. Keep `\input{thesis-toolkit/templates/abnt/generic/tex/template}` at the top to inherit from it.
3. Override only the hooks you need.
4. Change `\templatename` in `thesis/main.tex` to the file name and build.
5. Create `thesis-toolkit/templates/<institution>/[<sub>/]<course>/tex/main.tex` (a copy of `thesis/main.tex` with your `\templatename`) and
   `thesis-toolkit/templates/<institution>/[<sub>/]<course>/env/starter.env` (the institution's fields), so `make thesis:setup T=<name>` works.
6. Create the color theme in `thesis-toolkit/templates/<institution>/[<sub>/]<course>/css/theme.css`
   (copy an existing one and tune the seven variables): it is what `make thesis:setup` copies to
   `thesis/theme.css`.
7. Make the Word model in `thesis-toolkit/templates/<institution>/[<sub>/]<course>/word/model.docx` and open a pull request
   ([contributing](contributing.md)).
