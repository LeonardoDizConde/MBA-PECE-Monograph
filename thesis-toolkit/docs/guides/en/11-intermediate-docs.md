# Intermediate documents (Markdown to PDF, no ABNT)

The thesis is [LaTeX](https://www.latex-project.org/). What surrounds it (proposal, meeting minutes with the advisor, sketches,
progress reports) is an *intermediate deliverable* and does **not** need to follow ABNT. Write them in
Markdown inside `thesis-toolkit/docs/` and export to PDF with the [VS Code](https://code.visualstudio.com/) **Markdown PDF** extension
([Markdown PDF](12-markdown-pdf.md)). Back to the [index](README.md).

Do not put these documents in `thesis/content/` (that is the thesis) nor apply ABNT formatting to them.

## What is already configured (`.vscode/settings.json`)

| Setting | Value | Purpose |
| --- | --- | --- |
| `markdown-pdf.styles` | `thesis-toolkit/docs/templates/base.css` and `thesis/theme.css` (the institution theme) | base layout, theme colors |
| `displayHeaderFooter` | `true` | needed for header and footer |
| `headerTemplate` | file name (left), generation date (right) | says which document and when; the title is the **file name** |
| `footerTemplate` | "Entrega intermediária" and `page / total` | makes clear it is not the thesis |
| `margin.*` | 1.8 cm top and bottom, 2 cm sides | room for header and footer |

## Styles and themes

`thesis-toolkit/docs/templates/base.css` is the layout (typography, headings, tables, code, quotes,
`.note` and `.warning` boxes, `.page-break`); only the colors are variables. **There is one theme
per institution**, in `thesis-toolkit/templates/<...>/css/theme.css`: `abnt/generic` (neutral
gray), `poli-usp/pece/mba-software-engineering` (Poli-USP blue and gold) and
`pucsp/computer-science` (blue and gold of the university crest). `thesis/theme.css` is the theme **in
use**: `make thesis:setup T=<template>` copies the chosen template's `css/theme.css` into it (the
previous one goes to the backup, together with `main.tex`), and `.vscode/settings.json` already
points to that file. Edit `thesis/theme.css` to tune the colors without touching the toolkit. To
create a theme, copy a `theme.css` and define the seven variables (`--accent`, `--accent-strong`,
`--highlight`, `--text`, `--muted-bg`, `--border`, `--note-bg`). `thesis-toolkit/docs/templates/proposal.md` is a thesis-proposal skeleton.
Personal documents can stay in `thesis/.local/`, which [Git](https://git-scm.com/) ignores. `make thesis:lint:md` also checks these files.
