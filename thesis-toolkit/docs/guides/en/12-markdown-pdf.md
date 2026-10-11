# Using the Markdown PDF extension

How to turn a Markdown file in `thesis-toolkit/docs/` (proposal, minutes, report) into PDF with the [VS Code](https://code.visualstudio.com/) extension
[`yzane.markdown-pdf`](https://marketplace.visualstudio.com/items?itemName=yzane.markdown-pdf). It is
for *intermediate deliverables* without ABNT; the thesis is built with [LaTeX](https://www.latex-project.org/). See
[intermediate documents](11-intermediate-docs.md). Back to the [index](README.md).

## 1. Install

Open the project in VS Code and accept the recommended extensions (`.vscode/extensions.json`), or
install by hand: Extensions (Ctrl+Shift+X), search `markdown-pdf`, author **yzane**. The first export
downloads a [Chromium](https://www.chromium.org/) (needs internet once); the extension prefers an installed Chrome, Edge or
Chromium. If the download is blocked, install Chrome and set `markdown-pdf.executablePath`.

## 2. Export

Open the `.md`, press Ctrl+Shift+P, type **Markdown PDF: Export (pdf)** and Enter. The PDF appears
next to the Markdown file. To export on every save: `"markdown-pdf.convertOnSave": true`. To shrink
the PDF afterwards run `make thesis:optimize`.

## 3. What the project configures (`.vscode/settings.json`)

`markdown-pdf.styles` (`base.css` and a theme), `displayHeaderFooter` (`true`), `headerTemplate`
(file name and date), `footerTemplate` ("Entrega intermediária" and page numbers), margins, format A4,
quality 100 and `mermaidServer` (draws [Mermaid](https://mermaid.js.org/); needs internet). Header and footer templates are HTML
strings with `<span class='title'></span>` (the **file name**), `<span class='date'></span>`,
`<span class='pageNumber'></span>`, `<span class='totalPages'></span>`.

## 4. Writing tips

Page break: `<div class="page"></div>` or `<div class="page-break"></div>`. Boxes:
`<div class="note">...</div>` and `<div class="warning">...</div>`. A block with the language
`mermaid` is drawn as a diagram. Math: `$a^2 + b^2 = c^2$`; `$$ ... $$` for display.

## 5. Problems

| Symptom | Cause and fix |
| --- | --- |
| Export hangs the first time | Chromium is downloading or blocked. Check connection and proxy, or install Chrome and set `executablePath` |
| No header or footer | `displayHeaderFooter` must be `true` and margins must leave room |
| Mermaid shows as code | No internet for `mermaidServer` |
| Wrong header title | It is the file name. Rename the file |
