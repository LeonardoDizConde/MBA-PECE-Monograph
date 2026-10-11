# Project structure

Where everything lives. Back to the [index](README.md). Step by step: [tutorial](02-tutorial.md).

## Rule of thumb

- **Everything that is yours lives in `thesis/`**: your text (`thesis/content/`), your data
  (`thesis/.env`), the chosen template (`thesis/main.tex`), images (`thesis/assets/`) and generated
  PDFs (`thesis/output/`).
- **Everything that belongs to the toolkit lives in `thesis-toolkit/`**: shared [LaTeX](https://www.latex-project.org/), templates,
  tools, tests and documentation. You touch it only to change the repository's behavior.
- **The root holds only those two folders** plus the files [Git](https://git-scm.com/), IDEs and [`make`](https://www.gnu.org/software/make/) require
  (installed by `setup-root`, see below).

## Folders

| Path | What it is |
| --- | --- |
| `thesis/main.tex` | Entry point. Loads `thesis-toolkit/latex/`, sets the template and orders the elements |
| `thesis/.env` | Your data. Kept out of Git ([metadata](05-metadata-env.md)) |
| `thesis/content/` | **What you write**: chapters, front matter, back matter and `ref.bib` |
| `thesis/assets/` | Images and diagrams (`thesis/assets/diagrams/`: `.mmd` [Mermaid](https://mermaid.js.org/) and `.bpmn` [BPMN](https://www.bpmn.org/)) |
| `thesis/output/` | Final PDFs. Out of Git |
| `thesis-toolkit/latex/` | The shared LaTeX: packages, page, metadata, template selector and `components/` (figure, table, citation...) |
| `thesis-toolkit/templates/` | One template per institution, with its own `main.tex` and starting `.env` ([templates](04-templates.md)) |
| `thesis-toolkit/tools/scripts/` | The tools behind the commands: `python/` (`devtools/` package) and `shell/` (`dev.sh` and `lib/`), same commands, organized in use cases, ports and adapters; `help/`, `hooks/`, `tools.env`, the `dev` launcher and `setup-root` |
| `thesis-toolkit/tools/docker/` | `Dockerfile` and `compose.yaml`: build and test with [Docker](https://www.docker.com/) only |
| `thesis-toolkit/tools/config/` | Tool configuration: `latexmkrc`, `latexindent.yaml`, `markdownlint-cli2.jsonc` |
| `thesis-toolkit/tests/` | Conformance tests for the PDF (ABNT) and for the tools ([tests](16-tests-and-releases.md)) |
| `thesis-toolkit/docs/` | Documentation: guides in `pt/` (source), `en/` and `es/` (same numbering), `reference/` (guidelines and evidence), `templates/` ([Word](https://www.microsoft.com/microsoft-365/word) models and CSS) and `examples/`, a compilable demo per component (`make thesis:build:examples`) |
| `thesis-toolkit/starter/` | Mold of the `thesis/` folder (`content/`, `assets/`, `.env.example`). `setup-root`, `make thesis:setup` and `make thesis:env` create `thesis/` from it, never overwriting anything |
| `thesis-toolkit/repo-files/` | Source of the root files (`.github/workflows/`, `.vscode/`, `.idea/`, `Makefile`, `.tool-versions`, `.vfox.toml`; no `.gitignore`/`.gitattributes`: the rules live in `thesis-toolkit/` and `thesis/`), installed at the root by `setup-root.sh` (Linux/macOS) or `setup-root.ps1`/`.bat` (Windows) |
| `thesis-toolkit/LICENSE` | The toolkit's license (0BSD: free editing and redistribution, no commitment from the author). It is not the license of your work |
| `.github/workflows/` | Workflows (build, release), `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, PR template |
| `.vscode/`, `.idea/runConfigurations/` | Run shortcuts for [VS Code](https://code.visualstudio.com/) and JetBrains IDEs |

The root files (`Makefile`, `.tool-versions`, `.github/` and the rest) come from
`thesis-toolkit/repo-files/`. Run `sh thesis-toolkit/tools/scripts/setup-root.sh` once (or
`thesis-toolkit\tools\scripts\setup-root.bat` on Windows); the same script creates `thesis/`.
The template for your data is [`thesis/.env.example`](../../../../thesis/.env.example).

## `thesis-toolkit/latex/` and `thesis-toolkit/templates/`

The toolkit's LaTeX lives in `latex/`: preamble files at the top of the folder and components in
`latex/components/`, grouped by subject ([architecture](18-architecture.md)).

| Folder or file | Role |
| --- | --- |
| `thesis-toolkit/latex/packages.tex` | Every `\usepackage` in one place |
| `thesis-toolkit/latex/page-template.tex` | Fonts, headings, captions, spacing ([layout](07-layout-and-typography.md)) |
| `thesis-toolkit/latex/components.tex` | Only wires, with `\input`, the components in `components/` |
| `thesis-toolkit/latex/template.tex` | Template selector and the hooks a template may override |
| `thesis-toolkit/latex/env.tex`, `thesis-toolkit/latex/metadata.tex` | Bridge from `.env` to [abnTeX2](https://www.abntex.net.br/) |
| `thesis-toolkit/latex/components/front-matter/` | Title page (`front-page.tex`) and keywords (`keywords.tex`) ([front matter](06-front-matter.md)) |
| `thesis-toolkit/latex/components/illustrations/` | Figure, table, box, algorithm, diagram (Mermaid and BPMN) and grid table (`grid.tex`) ([components](08-components.md)) |
| `thesis-toolkit/latex/components/citations-and-references/` | Block quotation (`quotation.tex`) and the reference list (`references.tex`) ([citations](09-citations-and-references.md)) |
| `thesis-toolkit/latex/components/todo.tex` | Draft notes (`\todo`) |
| `thesis-toolkit/templates/<institution>/[<sub>/]<course>/` | One course per folder, split by file type: `tex/` (`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) and `word/` (`model.docx`) |

## `thesis/content/` and the ABNT elements

| Element | Portuguese name | File |
| --- | --- | --- |
| Cover | capa | generated by abntex2 from the metadata |
| Title page | folha de rosto | generated (`thesis-toolkit/latex/components/front-matter/front-page.tex`) |
| Cataloging card | ficha catalográfica | `front-matter/CatalogCard.tex` |
| Errata (optional) | errata | `front-matter/Errata.tex` |
| Approval sheet | folha de aprovação | `front-matter/ApprovalSheet.tex` |
| Dedication (no title) | dedicatória | `front-matter/Dedication.tex` |
| Acknowledgements | agradecimentos | `front-matter/Acknowledgements.tex` |
| Epigraph (no title) | epígrafe | `front-matter/Epigraph.tex` |
| Abstract (Portuguese, English) | resumo, abstract | `front-matter/AbstractPortuguese.tex`, `AbstractEnglish.tex` |
| Lists and table of contents | listas, sumário | `thesis/main.tex` |
| Chapters | capítulos | `chapters/01-introduction` to `05-final-considerations` |
| References | referências | `ref.bib` |
| Glossary | glossário | `back-matter/Glossary.tex` |
| Appendix and annex | apêndice, anexo | `back-matter/Appendix.tex`, `Annex.tex` |
| Index | índice | `back-matter/Index.tex` |

The introduction has six sections: 1.1 Motivation, 1.2 Objective, 1.3 Justification, 1.4 Research
method, **1.5 Use of generative AI** and 1.6 Structure of the work ([generative AI](17-generative-ai.md)).
