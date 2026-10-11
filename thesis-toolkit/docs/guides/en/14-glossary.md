# Technical glossary

What each term means in this repository, in a few words. Use Ctrl+F. Back to the [index](README.md).

## Everyday

| Term | Meaning |
| --- | --- |
| **Build** | Turn the source (`.tex`, `.bib`, `.env`) into the PDF. In [Word](https://www.microsoft.com/microsoft-365/word) you see the result while typing (WYSIWYG); in LaTeX you write commands and the compiler assembles the document. Here: `make thesis:build:main` |
| **Lint** | A program that **reads** files without running them and flags form problems or likely errors. `make thesis:lint` runs Markdown, LaTeX, bibliography and [Python](https://www.python.org/) linters |
| **Fix** | Some linters repair what they flag (`make thesis:lint:md:fix`). It edits files, so it is separate from `lint` |
| **Format** | Tidy spaces and indentation without changing meaning (`make thesis:format:tex`) |
| **Test** | An automatic check with pass or fail. `make thesis:test:pdf` measures the finished PDF against ABNT rules |
| **Optimize PDF** | Recompress the PDF with [Ghostscript](https://www.ghostscript.com/) to make it smaller (`make thesis:optimize`) |
| **Placeholder** | Provisional text in brackets (`[AUTHOR FULL NAME]`) that you replace |

## Command line

| Term | Meaning |
| --- | --- |
| **Terminal and shell** | The window where you type commands, and the program that interprets them |
| **PATH** | List of folders where the system looks for programs |
| **Make and Makefile** | Make runs recipes from the `Makefile`. Each recipe is a target: `make thesis:build:main` runs `build:main`. Optional shortcut |
| **Implementation** (`python`, `shell`) | The tools exist in two languages with the same commands. Pick with `make IMPL=shell thesis:build:main` or `DEV_IMPL` |
| **Exit code** | Number a program returns when finishing: 0 worked, anything else failed |
| **Version pin** | Writing the exact version (`ruff==0.16.10`) so results are reproducible |
| **`DEV_DRY_RUN`** | Variable that makes the tools only print the commands |

## Docker and modes

| Term | Meaning |
| --- | --- |
| **[Docker](https://www.docker.com/)** | Runs programs in isolated, identical environments on any computer |
| **Image** | The ready-made package of an environment (`texlive/texlive` carries all of [TeX Live](https://www.tug.org/texlive/)) |
| **Container** | A disposable run of an image |
| **Volume** (`-v`) | Shares a folder of your computer with the container |
| **Dockerfile** | Recipe that builds an image (`thesis-toolkit/tools/docker/Dockerfile`) |
| **[Docker Compose](https://docs.docker.com/compose/)** | A file (`thesis-toolkit/tools/docker/compose.yaml`) describing ready commands, one per service (`main`, `test`, `shell`) |
| **Docker mode / native mode** | Tools run in containers / tools installed on your computer (`--runner native`) |

## LaTeX and the document

| Term | Meaning |
| --- | --- |
| **LaTeX** | A system where you describe structure in text and it handles typography ([why LaTeX](00-why-latex.md)) |
| **TeX Live** | The distribution bundling LaTeX and thousands of packages |
| **Class** (`abntex2`) | Defines the document type and layout; [abnTeX2](https://www.abntex.net.br/) implements the ABNT norms |
| **Package** (`\usepackage`) | Extension that adds features. All used ones are in `thesis-toolkit/latex/packages.tex` |
| **Macro** | A command that starts with a backslash (`\chapter`, `\cite`) |
| **Component** | Ready macros and environments for ABNT elements, one file each in `thesis-toolkit/latex/components/` |
| **Template** | A set of formatting choices over the base: `abnt/generic`, `poli-usp/pece/mba-software-engineering`, `pucsp/computer-science`. Set only in `thesis/main.tex` |
| **[BibTeX](https://ctan.org/pkg/bibtex), `bibtexu`** | Programs that build the reference list from `ref.bib` (`bibtexu` understands accents) |
| **[Mermaid](https://mermaid.js.org/), [BPMN](https://www.bpmn.org/)** | Text notation for diagrams / standard notation for business processes (`.bpmn` XML) |
| **UTF-8** | Encoding that stores accents correctly; every file in the project uses it |

## Word

| Term | Meaning |
| --- | --- |
| **Style** | A named set of formatting ("Heading 1"). Applying styles, instead of formatting by hand, enables automatic tables of contents and numbering |
| **Field** | A Word fragment that recalculates (contents, page number, cross-reference). Update with F9 |
| **Caption and SEQ** | The caption numbers figures and tables with a SEQ field; figure and table lists build from it |
| **Section** | A stretch with its own header and numbering: the front matter prints no number, the text does |
| **Tracked changes** | Word feature that records every edit for the advisor to accept or reject |

## Git, quality and automation

| Term | Meaning |
| --- | --- |
| **[Git](https://git-scm.com/) and repository** | System that keeps version history; the repository is the versioned folder |
| **Fork, commit, tag** | Your copy of someone else's repository / a saved point in history / a fixed name for a commit (`v1.0.0`) |
| **Release** | A [GitHub](https://github.com/) publication with files to download: PDF, compressed source and `SHA256SUMS` |
| **SHA256SUMS** | List of file fingerprints, to check that a download was not altered |
| **Git hook / pre-commit** | Script Git runs before each commit and that cancels the commit if it fails |
| **Pipeline, CI, workflow** | Automatic sequence of steps on a server ([GitHub Actions](https://docs.github.com/actions)) and the file that describes it |
| **[pytest](https://docs.pytest.org/), [PyMuPDF](https://pymupdf.readthedocs.io/), [ruff](https://docs.astral.sh/ruff/)** | Test runner, the library that reads the PDF to measure it, and the Python linter |
| **[CTRF](https://ctrf.io/)** | Common Test Report Format: simple JSON shared by many test tools |
| **Given, when, then** | Writing a test as a sentence: given a situation, when something happens, then this is the result |

## Standards and academic writing

| Term | Meaning |
| --- | --- |
| **ABNT and NBR** | Brazilian Association of Technical Standards and its norms (NBR 6023 references, 10520 citations, 14724 academic works) |
| **USP Guidelines** | The detailed document the base template uses as reference |
| **Front matter, text, back matter** | Pre-textual, textual and post-textual elements |
| **Author-date** | Citation `(Silva, 2020)`, as opposed to numeric |
| **Direct, indirect citation, *apud*** | Literal quotation, paraphrase, and citing an author through another |
| **Generative AI** | Tools that produce text, code or images from instructions; declare their use in section 1.5 ([generative AI](17-generative-ai.md)) |
