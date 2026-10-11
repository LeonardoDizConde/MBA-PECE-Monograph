# Architecture and extending

The map of the repository's decisions and recipes for changing it: create a component, a template, a
diagram, a test or a command. Back to the [index](README.md).

## Decisions in one table

| Topic | Decision |
| --- | --- |
| Template | Set only in `thesis/main.tex` (`\templatename`); no `.env`, environment variable or pipeline changes it |
| Components | One file per component in `thesis-toolkit/latex/components/`; `components.tex` only switches them on |
| Diagrams | [Mermaid](https://mermaid.js.org/) and [BPMN](https://www.bpmn.org/) 2.0 become PDF before the build; BPMN is drawn in **pure [Python](https://www.python.org/)**, no JavaScript |
| Language | **Python**: the most used in teaching and research, readable, no dependencies to build |
| Tools | Python and shell, same commands, same split into libraries by subject (`devtools/*.py`, `lib/*.sh`) |
| Mode | [Docker](https://www.docker.com/) (default) or native [TeX Live](https://www.tug.org/texlive/) |
| Images and versions | One file: `thesis-toolkit/tools/scripts/tools.env` |
| PDFs | Every generated PDF goes through [Ghostscript](https://www.ghostscript.com/); `make thesis:optimize` covers those in `thesis-toolkit/docs/` |
| Quality | Tests as "given, when, then" sentences measure the finished PDF and write a report; they do not block the PDF, they block the release |
| Releases | A `v*` tag builds, validates and publishes compressed packages |
| Docker | `thesis-toolkit/tools/docker/Dockerfile` and `compose.yaml`: build and test with Docker only |
| [Word](https://www.microsoft.com/microsoft-365/word) | One model per template, with real styles and fields |
| Generative AI | Section 1.5 of the introduction, in [LaTeX](https://www.latex-project.org/) and Word |

## Why Python and not Go, Node or another language

Python won for six reasons, all serving people starting in IT and an academic setting: it is the
language of teaching and research; it keeps continuity with the work (`pandas`, `numpy`,
`matplotlib`, Jupyter; the template does not use them, the tone leaves them at hand); it is readable;
the tools need **zero dependencies** (standard library only); the TeX Live container already ships
`python3`; and it runs the same on Windows, macOS and Linux.

| Alternative | What it would gain | Why not |
| --- | --- | --- |
| **Go** | Single fast binary | Less common among beginners and academics; needs compilation; speed is irrelevant since the time is LaTeX's |
| **Node and TypeScript** | Web ecosystem | Needs `npm` and dependencies; doubles the languages the reader must read |
| **Shell** | Exists on every Unix machine | Fragile for logic. **Kept as the alternative** for those who do not want Python |
| **Plain Make** | Already the entry point | Great for chaining tasks, poor for logic |

The real cost of Python is having the interpreter installed. Whoever does not want that uses the shell
implementation or [Docker Compose](https://docs.docker.com/compose/).

## How `make` reaches the PDF

```text
make thesis:build:main
  Makefile picks the implementation (IMPL or DEV_IMPL) and the mode (native:)
  build:  .env and thesis/main.tex        -> thesis/.cache/env.tex          (metadata and template)
          .mmd and .bpmn           -> thesis/.cache/diagrams/*.pdf   (in parallel)
          latexmk and Ghostscript  -> thesis/output/Monograph_<...>.pdf  (one container)
```

## Recipes

**Create a LaTeX component.** Write `thesis-toolkit/latex/components/<subject>/<name>.tex`; add the `\input` to
`thesis-toolkit/latex/components.tex` (order matters); put package dependencies in `thesis-toolkit/latex/packages.tex`; create
`thesis-toolkit/docs/examples/<name>/` with `example.tex` and `snippet.tex`; document it in [components](08-components.md).

**Create a template.** a folder `thesis-toolkit/templates/<institution>/[<sub>/]<course>/` with `tex/` (`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) and `word/` (`model.docx`, the Word model)
([templates](04-templates.md), [contributing](contributing.md)).

**Add a diagram.** Put `.mmd` or `.bpmn` in `thesis/assets/diagrams/` with a unique name and use
`\figuramermaid` or `\figurabpmn`.

**Add a conformity test.** See [tests and releases](16-tests-and-releases.md). Every new test comes
with a case in `test_checks_self.py` proving it rejects a bad PDF.

**Add a command.** It must exist in **both implementations**, with the same name, output and exit
code: a `command_<name>` function in the right module of `thesis-toolkit/tools/scripts/python/devtools/use_cases/` and a line in
`SIMPLE_COMMANDS` (`adapters/cli.py`); a `command_<name>` function in the right library of `thesis-toolkit/tools/scripts/shell/lib/use_cases/`, a line
in `usage` and one in the final `case`; a Makefile target. New images and versions go in
`thesis-toolkit/tools/scripts/tools.env`. Check parity with `DEV_DRY_RUN=1`.

## Known pitfalls

Ghostscript 10 drops title and author unless `-dCompatibilityLevel=1.4`; files created in the
container belong to root; the BPMN renderer is not bpmn-js (check the PDF); the `.env` does not set
the template, on purpose; the "APÊNDICES" and "ANEXOS" divider pages print no number (a known
deviation); a `.docx` open in Word is locked on Windows.

## Implementation notes

The **why** of decisions that used to live as long comments in the files. The files keep only the essentials and point here.

### `thesis/main.tex`

Follows the norm's order: front matter, text, back matter. `% Seção X.Y` comments point to the USP
Guidelines. `\templatename`, `thesis-toolkit/latex/env` and `thesis-toolkit/latex/template` come before `\documentclass` because
the template defines class options; `\templatesetup` runs last so it can override `thesis-toolkit/latex/*.tex`. The
Errata is replaced by the "Corrected version" when that is adopted (do not use both). The list of
symbols is built by hand (abntex2 has no environment for it).

### Template hooks

A template overrides only what its institution does differently: `\templateclassoptions`,
`\templatecitestyle`, `\templatekeywords`, `\templatework`, `\templatepreamble`, `\templatecover`,
`\templatetitlepage`, `\iftplcatalog`, `\iftplapproval`, `\templatesetup` (see [templates](04-templates.md)).
`thesis/main.tex` never names a template; each template has a `.meta` file that `make thesis:template` shows and the
PDF tests read.

### `chktex` warnings silenced

Numbers 1, 6, 8, 12, 26, 27 and 36 are muted (`CHKTEX_MUTED_WARNING_NUMBERS`): mostly false positives
of macros followed by blank lines, `\itshape` used as a font declaration, Portuguese dash convention,
file names with dots in text, and a file literally named `#3` inside `\examplepage`.

### From `.env` to LaTeX

Values become `\envAuthor` and friends in `thesis/.cache/env.tex`, with special characters escaped in **one
pass** (escaping `\` and then `{` in two passes would break what the first inserted). [Python](https://www.python.org/) and shell
produce the same file.

### Makefile

Targets with `:` need a backslash in the definition (`build\:main:`); the `native\:%` pattern forwards
everything after the first `:` to the command. `make thesis:help` is ASCII-only because [`make`](https://www.gnu.org/software/make/) prints bytes
as they are and the Windows cmd and [PowerShell](https://learn.microsoft.com/powershell/) use code page 850; the English and Spanish help come
from the tools, which switch the console to UTF-8.

### Shell tools

Pure POSIX (no arrays, `[[ ]]`, `local`); tested on `dash`, `bash --posix` and `sh`. On Windows they
switch the code page to UTF-8 (`chcp.com 65001`) when output is a terminal. File-name accent removal is
done letter by letter because `iconv //TRANSLIT` depends on the locale.

### BPMN renderer

`bpmn_render.py` reads the XML and writes a one-page PDF in Helvetica (a standard PDF font, nothing to
embed), with widths from the AFM table. Scale 0.75 (CSS pixel to point). Scope: the core of the
notation.

### Pipelines and Docker

`thesis-build-pdf.yml`: manual and on pull requests; `validate` runs after `build` with `continue-on-error`.
`thesis-build-pdf.yml` on a `v*` tag: `build`, blocking `validate`, then `release` from `git archive`. [Docker](https://www.docker.com/): two stages,
unprivileged user, read-only root, no network, no extra capabilities
([`thesis-toolkit/tools/docker/README.md`](../../../tools/docker/README.md)).

### Comment convention

A comment explains the **why** in one or two lines; history and trade-offs live here; a file header
says what the file is and points to the guide.
