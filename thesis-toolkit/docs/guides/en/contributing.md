# Contributing

Thank you for wanting to help. This repository is a **hub of thesis and final-project templates** for
Brazilian schools and universities, and it grows with contributions from people who know their own
institution's model. Portuguese original: [`../../.github/CONTRIBUTING.md`](../../../../.github/CONTRIBUTING.md).
Back to the [index](README.md).

## Ways to contribute

| I want to... | Do |
| --- | --- |
| Add my university's template | [New template](#new-institution-template) (the most valuable) |
| Fix or improve an existing template | Pull request citing the **source** of the rule (institution manual, norm, approved works) |
| Fix docs or translate | Direct pull request |
| Report a bug or request something | Open an *issue* with the [generated PDF](#opening-an-issue) and what you expected |
| Improve the tools ([Python](https://www.python.org/), shell, tests) | [Code](#code) |

## New institution template

A template is a thin layer over `abnt/generic`: it overrides only what your institution does differently from
the norm. In order:

1. **Name.** The name is the path of the course folder, lowercase with hyphens:
   `<main institution>/<sub-institution, if any>/<course>`, such as `pucsp/computer-science` or
   `poli-usp/pece/mba-software-engineering`. The course folder is split by file type: `tex/`,
   `env/`, `meta/`, `css/` and `word/`.
2. **Folder `thesis-toolkit/templates/<name>/` with `tex/template.tex`.** Copy the `pucsp/computer-science` folder (simple) or
   `poli-usp/pece/mba-software-engineering` (complete). Start with `\input{thesis-toolkit/templates/abnt/generic/tex/template}` and
   override only what is needed. Hooks are listed in `thesis-toolkit/latex/template.tex`.
3. **Starting point in the same folder**: `main.tex` (a copy of `thesis/main.tex` with
   `\templatename` pointing to your template) and `starter.env` (the institution's fields filled in).
   It is what `make thesis:setup T=<name>` copies; the `test_template_mains.py` test checks it.
4. **Metadata `thesis-toolkit/templates/<institution>/[<sub>/]<course>/meta/template.meta`** (`KEY=value`): `INSTITUTION`, `COURSE`, `DESCRIPTION`,
   `BASED_ON`, `WORD_MODEL` and, if the model omits a required element, `OMITS`.
5. **CSS theme `thesis-toolkit/templates/<institution>/[<sub>/]<course>/css/theme.css`**: the seven color
   variables (copy an existing one); it is the theme of the Markdown to PDF documents.
6. **[Word](https://www.microsoft.com/microsoft-365/word) model `thesis-toolkit/templates/<institution>/[<sub>/]<course>/word/model.docx`**, with the same formatting (real styles, automatic
   table of contents, sections numbered only in the text part).
7. **Evidence.** In the `.tex` header say **where each choice came from**: the institution manual
   (link or excerpt), an official model or approved works. A choice without a source does not get in.
   Never copy text from third-party works without permission; use only the formatting.
8. **Test for real.** Build with `make thesis:build:main` after changing `\templatename` in `thesis/main.tex`, run
   `make thesis:test:pdf` and check the PDF against the institution manual. Attach the PDF to the pull request.
9. **Docs.** Add the institution to the templates table in `README.md` and `thesis-toolkit/docs/guides/pt/04-templates.md`.
10. **Pull request.** Use the PR template; it has the checklist.

If the institution already has an official [LaTeX](https://www.latex-project.org/) class, **read** it to extract measures and structure,
but implement on top of [abnTeX2](https://www.abntex.net.br/): this repository keeps a single base.

## Releasing a toolkit version (maintainers)

1. `main` is green: the *Toolkit: CI* workflow runs the whole suite on every push.
2. `git tag v1.2.0 && git push origin v1.2.0`. The **tag is the source of the version**: the
   *Toolkit: Release* workflow runs the tests, writes `1.2.0` to `thesis-toolkit/.thesis-toolkit.version`
   (the **only** place the version lives) in a `Release v1.2.0` commit, brings that commit to `main`
   and publishes the release with `thesis-toolkit-v1.2.0.zip`/`.tar.gz` (already carrying the updated
   file) and `SHA256SUMS`. A tag with a hyphen (`1.2.0-rc.1`) becomes a pre-release. If `main` has
   branch protection, allow `github-actions[bot]` to push for that workflow.
3. The `make thesis:update` of toolkit users downloads that version by default and prints
   `toolkit version: <installed> -> <new>`.

`thesis-build-pdf.yml` is a **different** workflow: it is for people who *use* the toolkit (it builds
the thesis PDF and, on a tag, publishes the thesis release). Do not confuse it with
`toolkit-release.yml`, which only exists in this repository.

## Code

- **Python** (`thesis-toolkit/tools/scripts/python/`): `make thesis:lint:py` must pass (strict [ruff](https://docs.astral.sh/ruff/)). Standard library only in the
  tools; external libraries only in the tests.
- **Shell** (`thesis-toolkit/tools/scripts/shell/`): pure POSIX `sh`. Every command exists in **both implementations** with
  the same name and output.
- **Commands** use `:` to group (`build:main`, `lint:md`).
- **Tests** (`thesis-toolkit/tests/`): name `test_given_..._when_..._then_...`, docstring
  `Dado ..., quando ..., então ... [Seção X].` and a case in `test_checks_self.py`.
- Before the pull request: `make thesis:lint`, `make thesis:test:pdf` and `make thesis:check:versions`.

## Documentation

Portuguese in `thesis-toolkit/docs/guides/pt/` is the source; update `thesis-toolkit/docs/guides/en/` and `thesis-toolkit/docs/guides/es/` too (or say in the pull
request that a translation is missing). Tone: direct and objective. `make thesis:lint:md` must pass.

## Commits and pull requests

One subject per pull request; imperative commits ("Add the UFSC template"); describe the **why**; do
not include personal files (`.env`, colleagues' works, third-party PDFs). Use `thesis/.local/` for drafts.

## Opening an issue

Say: the template (`\templatename`), your system, how you built ([Docker](https://www.docker.com/), native, Compose), the
`make thesis:check` output and, for formatting, the PDF and the institution rule it violates.

## Conduct

By participating you agree to the [Code of Conduct](code-of-conduct.md).
