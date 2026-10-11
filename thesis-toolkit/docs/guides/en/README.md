# Documentation in English

For exchange and international students writing a thesis at a Brazilian institution. The Portuguese
guides in [`../pt/`](../pt/) are the source of truth; these pages are a faithful, slightly
condensed translation. Spanish version: [`../es/`](../es/README.md). Back to the
[main README](../../../../README.md).

## Brazilian context in two minutes

- **ABNT** (Brazilian Association of Technical Standards) publishes the norms that Brazilian
  theses must follow. The ones that matter here: **NBR 14724** (academic works), **6023**
  (references), **6024** (section numbering), **10520** (citations) and **6028** (abstracts).
- Each university or school adds its own rules on top of ABNT. This repository calls each set a
  **template** (for example `poli-usp/pece/mba-software-engineering`, `pucsp/computer-science`).
- A Brazilian thesis has **front matter** (cover, title page, acknowledgements, abstract in
  Portuguese and English, lists, table of contents), **text** (chapters) and **back matter**
  (references, glossary, appendices, annexes). The Portuguese words you will see: *capa* (cover),
  *folha de rosto* (title page), *folha de aprovação* (approval sheet), *resumo* (abstract),
  *sumário* (table of contents), *referências* (references), *apêndice/anexo* (appendix/annex).
- The text is normally written in Portuguese, but title, abstract and keywords must exist in
  **both Portuguese and English**. Ask your advisor whether you may write the body in English.

## Where to start

- **Deciding between [Word](https://www.microsoft.com/microsoft-365/word) and LaTeX?** [Why LaTeX](00-why-latex.md).
- **Evaluating the repository?** [Getting started](01-getting-started.md), [Templates](04-templates.md),
  [Structure](03-structure.md), [Build and CI](10-build-and-ci.md), [Tests and releases](16-tests-and-releases.md).
- **Ready to write?** [Tutorial](02-tutorial.md).
- **Want to add your university?** [Contributing](contributing.md).

## Guides

| No. | I want to... | Read |
| --- | --- | --- |
| 00 | Decide between Word and LaTeX | [why LaTeX](00-why-latex.md) |
| 01 | Install and build my first PDF | [getting started](01-getting-started.md) |
| 02 | Follow the whole work step by step | [tutorial](02-tutorial.md) |
| 03 | Know which file holds which part | [structure](03-structure.md) |
| 04 | Choose or create an institution template | [templates](04-templates.md) |
| 05 | Fill in name, title, advisor, version | [metadata and `.env`](05-metadata-env.md) |
| 06 | Understand cover, title page, abstract, lists | [front matter](06-front-matter.md) |
| 07 | Change fonts, margins, headings, spacing | [layout and typography](07-layout-and-typography.md) |
| 08 | Insert figures, tables, diagrams | [components](08-components.md) |
| 09 | Cite and list references | [citations and references](09-citations-and-references.md) |
| 10 | Run commands, lints, shortcuts, pipelines | [build and CI](10-build-and-ci.md) |
| 11 | Write a non-ABNT document (proposal, minutes) | [intermediate documents](11-intermediate-docs.md) |
| 12 | Export it to PDF | [Markdown PDF](12-markdown-pdf.md) |
| 13 | Learn LaTeX and [Git](https://git-scm.com/) | [learning resources](13-learning-resources.md) |
| 14 | Understand the technical terms | [glossary](14-glossary.md) |
| 15 | Understand the decisions and extend the repo | [architecture and extending](15-architecture-and-extending.md) |
| 16 | Validate the PDF and publish a release | [tests and releases](16-tests-and-releases.md) |
| 17 | Declare the use of generative AI | [generative AI](17-generative-ai.md) |
| 18 | See the toolkit layout and architecture | [architecture](18-architecture.md) |
| | Contribute | [contributing](contributing.md), [code of conduct](code-of-conduct.md) |

## Command help

```bash
make thesis:help:en     # commands in English
make thesis:help:es     # commands in Spanish
```

## Word templates

One Word model per template, with real styles and automatic fields:
[`../../templates/`](../../../templates/).
