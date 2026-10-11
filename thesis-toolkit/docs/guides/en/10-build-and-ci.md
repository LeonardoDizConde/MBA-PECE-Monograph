# Build, quality and CI

How to run commands, lints, the commit hook and the [GitHub](https://github.com/) pipeline. Back to the [index](README.md).
Installation: [getting started](01-getting-started.md). Terms: [glossary](14-glossary.md).

## Two independent choices

Each task exists in **two implementations** with the same commands and result, and runs in **two
modes**. Whoever runs decides.

| Implementation | Where | How to choose | Needs |
| --- | --- | --- | --- |
| **[Python](https://www.python.org/)** (default) | `thesis-toolkit/tools/scripts/python/` | `make <command>` or `python thesis-toolkit/tools/scripts/python/dev.py <command>` | Python 3.9+ |
| **Shell** | `thesis-toolkit/tools/scripts/shell/dev.sh` | `make IMPL=shell <command>` or `sh thesis-toolkit/tools/scripts/shell/dev.sh <command>` | POSIX shell. For those who do not want to download Python |

| Mode | How | Needs |
| --- | --- | --- |
| **[Docker](https://www.docker.com/)** (default) | `make <command>` | Docker; no [LaTeX](https://www.latex-project.org/) installed |
| **Native** | `make thesis:native:<command>`, `--runner native` or `DEV_RUNNER=native` | [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), `chktex`, `biber`, `latexindent`; **no Docker** |

`DEV_IMPL=shell` fixes the choice. `make thesis:check` shows what is missing. `DEV_DRY_RUN=1` shows the
commands without running them. Both implementations read the same images and versions from
[`thesis-toolkit/tools/scripts/tools.env`](../../../tools/scripts/tools.env).

## Commands

`make thesis:help` **lists the commands** (`make thesis:help:en` in English, `make thesis:help:es` in
Spanish). Names use `:` to group (`build:main`, `lint:md`).

**Every command carries the `thesis:` prefix** (`make thesis:build:main`, `make thesis:lint`,
`make thesis:update`...) and lives in `thesis-toolkit/tools/make/thesis.mk`. No unprefixed name
exists (no `make build:main`), so nothing collides with what your project already has.
`setup-root` installs a `Makefile` containing only `-include thesis-toolkit/tools/make/thesis.mk`,
or appends that line to yours. Arguments (`T=`, `B=`, `F=`, `O=`, `PDF=`, `REF=`, `IMPL=`) only
count when passed on the command line: same-named variables in your Makefile are ignored. Without
touching a Makefile: `make -f thesis-toolkit/tools/make/thesis.mk thesis:build:main`. Without
Make: `sh thesis-toolkit/tools/scripts/dev <command>`. Without Python installed, Make picks the
shell implementation on its own (or force it with `make IMPL=shell thesis:build:main`).

| Command | What it does |
| --- | --- |
| `make thesis:env` | Create `.env` from `.env.example` (never overwrites) |
| `make thesis:setup T=<template>` | Replace `thesis/main.tex` with the template's (`thesis-toolkit/templates/`) and create `.env` if missing. Without `T=`, opens an arrow-key menu. The previous `thesis/main.tex` goes to `thesis/.local/backup/<YYYYMMDDHHMM>/` |
| `make thesis:restore B=<id>` | Bring back `thesis/main.tex` from a backup (the current one is backed up too). Without `B=`, opens an arrow-key menu |
| `make thesis:update [REF=<ref>]` | Update `thesis-toolkit/` from the repository in `TOOLKIT_REPOSITORY` in `tools.env` (any fork or name): downloads the branch, tag or commit (default `main`), copies it over yours (things only you have, like your own templates, stay), merges the root and creates what is missing in `thesis/`, which is **never** overwritten. Refuses if `thesis-toolkit/` has uncommitted changes ([install](01-getting-started.md#installing-the-toolkit)) |
| `make thesis:template` | List templates and mark the one in `thesis/main.tex` |
| `make thesis:build:main` | Build `thesis/main.tex`: `latexmk` and Ghostscript in one container; copies to `thesis/output/` |
| `make thesis:build:examples` | Build `thesis-toolkit/docs/examples/<name>/example.pdf` |
| `make thesis:build:all` | Build `thesis/main.tex` and then the examples |
| `make thesis:build:diagrams` | Convert `.mmd` ([Mermaid](https://mermaid.js.org/)) and `.bpmn` to PDF |
| `make thesis:optimize [F=<pdf> [O=<out>]]` | Shrink PDFs with Ghostscript: without `F`, every PDF in `thesis-toolkit/docs/` in place |
| `make thesis:test:pdf` | Test the PDF against ABNT rules and show the report ([tests](16-tests-and-releases.md)) |
| `make thesis:test:examples` | The same tests that apply to any page, on the example PDFs |
| `make thesis:lint` | `lint:md`, `lint:tex`, `lint:bib`, `lint:py`, `lint:sh` and `lint:ps1` |
| `make thesis:lint:sh` | `shellcheck` on the shell scripts (`.sh`, `dev`, hook), in a container |
| `make thesis:lint:ps1` | PSScriptAnalyzer on the `.ps1` files; only runs with `pwsh` and the module (otherwise warns and goes on) |
| `make thesis:lint:md`, `lint:md:fix`, `lint:tex`, `lint:bib`, `lint:py` | Individual lints (`:fix` edits files) |
| `make thesis:format:tex` | Reformat `.tex` with `latexindent` |
| `make thesis:clean`, `make thesis:clean:all` | Remove LaTeX auxiliaries / also `thesis/.cache/` |
| `make thesis:shell` | Interactive shell in the container (Docker only) |
| `make thesis:check`, `make thesis:check:versions` | Check requirements / that tool versions agree |
| `make thesis:install:hooks`, `install:test`, `install:lint` | Enable the [git](https://git-scm.com/) hook (only if `core.hooksPath` is not set yet; otherwise it shows how to call the toolkit hook from yours) / install [pytest](https://docs.pytest.org/) and [PyMuPDF](https://pymupdf.readthedocs.io/) / install [ruff](https://docs.astral.sh/ruff/) |
| `make thesis:compose:<service>` | [Docker Compose](https://docs.docker.com/compose/): `main`, `examples`, `all`, `optimize`, `test`, `lint`, `shell` |

The tools' Docker images (TeX Live, [markdownlint](https://github.com/DavidAnson/markdownlint), [shellcheck](https://www.shellcheck.net/), Python) live in
`thesis-toolkit/tools/scripts/tools.env` pinned by **tag and digest** (`name:tag@sha256:...`): the
same `.tex` always produces the same PDF, and a tag moved in the registry does not change what
runs. To update, change the tag and the digest together; in the toolkit repository [Renovate](https://docs.renovatebot.com/) opens
the PR by itself.

## Docker Compose

```bash
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm main        # builds thesis/main.tex
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm test        # ABNT conformity tests
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm shell       # bash in the container
```

The [`thesis-toolkit/tools/docker/`](../../../tools/docker/README.md) folder has the `Dockerfile` (two-stage, unprivileged image),
`compose.yaml` (a service per task, read-only root, no extra capabilities, **no network**), a
`.env.example`, a hadolint config and a README. Limit: Compose does not render Mermaid (`.mmd`),
which needs Node and [Chromium](https://www.chromium.org/); [BPMN](https://www.bpmn.org/) works.

## Editor shortcuts

**[VS Code](https://code.visualstudio.com/):** `.vscode/launch.json` becomes Run and Debug configurations (Ctrl+Shift+D); tasks ask for
implementation and mode. **JetBrains IDEs:** `.idea/runConfigurations/` has one run configuration per
task (separate ones for Python or shell, Docker or native).

## PDF size (Ghostscript)

`build:main` recompresses the `latexmk` output with Ghostscript. For text-only documents the cut is
about 65%. A subtle point: Ghostscript 10 drops the `/Info` dictionary (title, author) by default;
both implementations force `-dCompatibilityLevel=1.4` to keep it, and a test checks it. **Every PDF the
tools generate already comes out optimized.** For the others in `thesis-toolkit/docs/` run `make thesis:optimize`: it
optimizes them **in place** and replaces the original only if the result is smaller.

## GitHub pipeline

| Workflow | When | Conformity tests |
| --- | --- | --- |
| `thesis-build-pdf.yml` | Manual (Actions, Thesis: Build PDF), a **pull request from the repository owner** touching text, `thesis-toolkit/latex/`, `templates/`, `tools/` or `tests/`, or a tag you push. **Not** on push to `main`/merge | Manual runs show the report **without blocking**. On the PR (report as a PR comment) and on tags they **block**. The `template` field only accepts names of templates that exist |
| `thesis-build-pdf.yml` (tag `v*`) | You push a tag `v*` (`git tag v1.0.0 && git push origin v1.0.0`) | Builds the template in `thesis/main.tex`, **blocks** if any test fails and, if they pass, publishes the release of **your thesis** (zip, tar.gz, PDF, report and `SHA256SUMS`; [tests and releases](16-tests-and-releases.md)) |
| `toolkit-release.yml` | Toolkit repository only: tag `v*` | Runs the toolkit suite and publishes the **toolkit** release (`thesis-toolkit-<tag>.zip/.tar.gz` + `SHA256SUMS`). It is the "latest release" `make thesis:update` downloads. **Not distributed** |

For `thesis-build-pdf.yml`, create repository Variables with the `.env.example` names (`AUTHOR`, `TITLE`,
...); run Actions, Thesis: Build PDF, Run workflow; download the PDF from Artifacts (kept one day). Pull
owner pull requests and tags build **only** the template in `thesis/main.tex` (the toolkit
default is `abnt/generic`); a manual run can also ask for `all` or a template name.

**Why it is fast:** the pipeline runs **native, without Docker** (`DEV_RUNNER=native`): TeX Live and
Ghostscript from `apt`, Mermaid CLI from `npm` (the version of the `MERMAID_IMAGE` tag in
`tools.env`); shell without `setup-*`; no cache cleanup on CI; uncompressed artifact; tests outside
the critical path. The tools' full output goes to `thesis/.local/logs/` (artifact
`build-log-<template>`); the terminal shows only the steps and, on failure, the end of the log.
