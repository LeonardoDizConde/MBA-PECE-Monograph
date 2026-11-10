# Getting started

Goal: install the minimum and build the first PDF. Then read the [tutorial](02-tutorial.md).
Unsure about a term (Docker, container, PATH, build)? See the [glossary](14-glossary.md). Still
choosing between [Word](https://www.microsoft.com/microsoft-365/word) and LaTeX? Read [why LaTeX](00-why-latex.md). Back to the [index](README.md).

## What to install

You need two things, and a third if you want.

1. **Docker.** It runs LaTeX inside a container (an isolated box), so you install neither LaTeX
   nor MiKTeX. Install [Docker Desktop](https://docs.docker.com/desktop/) (Windows, macOS) or
   [Docker Engine](https://docs.docker.com/engine/install/) (Linux). Open Docker and test with
   `docker run hello-world`. On Linux, add your user to the `docker` group
   ([steps](https://docs.docker.com/engine/install/linux-postinstall/)) so [`make`](https://www.gnu.org/software/make/) does not ask for
   `sudo`.
2. **[Python](https://www.python.org/) or a shell.** The two languages the commands are written in, with the same result.
   Pick one:
   - **shell** (`thesis-toolkit/tools/scripts/shell`): for those who do not want to download Python. Needs a POSIX shell
     (Linux, macOS, [WSL](https://learn.microsoft.com/windows/wsl/), or [Git Bash](https://gitforwindows.org/) on Windows) and nothing else. It is the fastest to set up and
     the one the [GitHub](https://github.com/) pipeline uses;
   - **Python** (`thesis-toolkit/tools/scripts/python`, the `make` default): standard library only, version 3.9 or
     newer. The suggested version is in [`.tool-versions`](../../../../.tool-versions).
3. **GNU Make (optional).** A shortcut so you type `make thesis:build:main` instead of a long command.
   macOS and Linux usually have it. Windows: `choco install make`, `scoop install make` or
   `winget install ezwinports.make`. Without Make, use `sh thesis-toolkit/tools/scripts/dev <command>`.

Check everything with `make thesis:check` (or `sh thesis-toolkit/tools/scripts/dev check`). On Windows,
`scripts\windows-check.bat` does the same without needing any language.

## Choose shell or Python

```bash
make IMPL=shell thesis:build:main   # shell, no Python
export DEV_IMPL=shell        # fixes the choice in this terminal and in the git hook
make thesis:build:main
```

Without the variable, `make` uses Python. `sh thesis-toolkit/tools/scripts/dev` uses Python if present, otherwise shell.

## Without Docker: TeX Live on your computer

If you already have [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), `chktex`, `biber` and `latexindent`:

```bash
make thesis:native:build:main       # or --runner native, or DEV_RUNNER=native
make thesis:native:check            # lists what is missing
```

## Docker Compose only

If you have Docker and want nothing else:

```bash
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm main       # builds the PDF
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm test       # ABNT conformity tests
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm shell      # bash inside the container
make thesis:compose:main                                         # same, with Make
```

## Installing the toolkit

The toolkit is the `thesis-toolkit/` folder. The work folder, `thesis/`, **is born from it**, and
the few files tools and IDEs require at the root (`.vscode/`, `Makefile`...) are installed by
`setup-root`. There are two scenarios.

### In a brand-new project

1. Create the repository from this one (GitHub's *Use this template* button), fork it or clone it.
2. At the root, run `setup-root` (once):

   ```bash
   sh thesis-toolkit/tools/scripts/setup-root.sh        # Linux, macOS, Git Bash
   thesis-toolkit\tools\scripts\setup-root.bat          # Windows (or setup-root.ps1, in PowerShell)
   ```

   It installs `.github/workflows/`, `.vscode/`, `.idea/runConfigurations/`, `Makefile`,
   `.tool-versions` and `.vfox.toml` at the root, and creates `thesis/` (`content/`, `assets/`,
   `.env.example`, `.gitignore` and the `abnt/generic` template's `main.tex`). Python is not required:
   without it the script uses Docker, and without both it only skips merging files that already
   exist.
3. Pick the template and fill in your data: `make thesis:setup T=<template>`, edit `thesis/.env` and run
   `make thesis:build:main` ([first build](#first-build)).

### In an existing project

For people who already have a repository (code, other documents, maybe their own `Makefile`,
`.vscode/` and `.idea/`) and want to add the thesis to it.

1. **Bring the `thesis-toolkit/` folder** to your repository root. Three ways:
   - copy the folder (download the ZIP of a release or of the repository);
   - `git subtree add --prefix=thesis-toolkit <toolkit-url> main --squash` (update later with
     `git subtree pull`);
   - submodule: `git submodule add <toolkit-url> thesis-toolkit`.
2. **See what would happen, without writing anything:**

   ```bash
   sh thesis-toolkit/tools/scripts/setup-root.sh --dry-run     # Windows: setup-root.ps1 -DryRun
   ```

3. **Run it without `--dry-run`.** Nothing you already have is overwritten:

   | What already exists at the root | What `setup-root` does |
   | --- | --- |
   | `Makefile` (or `GNUmakefile`) | **Not overwritten.** It only gets one line at the end: `-include thesis-toolkit/tools/make/thesis.mk`. The toolkit's commands have the `thesis:` prefix (`make thesis:build:main`), so they do not collide with your targets, and your default target does not change |
   | `.vscode/settings.json`, `launch.json`, `extensions.json` | **Merges**: adds only the keys, configurations (by `name`) and extensions that are missing. Your values and comments stay |
   | `.idea/` | Only adds the new `runConfigurations/` (named `thesis_*.xml`, so they do not collide with yours). A same-name file with different content is **kept** without asking; no other `.idea/` file is touched |
   | `.gitignore`, `.gitattributes` | **Not touched.** The toolkit's rules live in their own files, which [Git](https://git-scm.com/) reads per folder: `thesis-toolkit/.gitignore`, `thesis-toolkit/.gitattributes` and `thesis/.gitignore` |
   | `.tool-versions`, `.vfox.toml`, `.github/workflows/` | If absent, installs. If present and different, **asks** (without a terminal, keeps yours) |
   | `thesis/` | Creates only what is missing; no existing file is overwritten. If `thesis/` already exists and does **not** look like a thesis of this toolkit (it has files, but neither `main.tex` nor `.env.example`), it **asks** before creating anything in it; without a terminal it creates nothing (`--force` creates) |

   `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` and the pull request template belong to this repository
   only and are **not** installed.

   **No Python?** Merging the `.vscode/*.json` files runs inside Docker (the `python:3.13-alpine`
   image from `thesis-toolkit/tools/scripts/tools.env`): the container runs **without network** and without privileges, sees the root **read-only**
   and only hands back the result, which the script writes to the target file. With neither Python
   nor Docker, the file is kept as it is (the script warns) and you combine it by hand.

   With `--force` (`-Force`), everything that differs is overwritten, **except your Makefile**: use
   it only to refresh what came from the toolkit.
4. **Do not want to edit your Makefile?** Use the toolkit's without including it:
   `make -f thesis-toolkit/tools/make/thesis.mk thesis:build:main`. Every command also exists
   without Make: `sh thesis-toolkit/tools/scripts/dev build:main`.
5. **Already have a LaTeX thesis?** Copy the chapters to `thesis/content/chapters/`, the
   bibliography to `thesis/content/ref.bib` and the figures to `thesis/assets/`; then
   `make thesis:setup T=<template>` and adjust the `\input`s in `thesis/main.tex`.
6. **Updating the toolkit:** `make thesis:update` (or `make thesis:update REF=<release|branch|commit>`;
   without `REF` it uses the **latest release**). It shows what changes, **asks for confirmation**
   (`YES=1` or `--yes` skips it; mandatory without a terminal), saves the replaced files in
   `thesis/.local/backup/toolkit-<YYYYMMDDHHMM>/` and downloads the toolkit from the repository in `TOOLKIT_REPOSITORY`
   (`thesis-toolkit/tools/scripts/tools.env`; `--repo OWNER/REPO` or `THESIS_TOOLKIT_REPOSITORY` override it),
   copies it over `thesis-toolkit/` (templates that only exist in yours stay), runs `setup-root` in
   safe mode and **does not touch your `thesis/`**. It refuses if `thesis-toolkit/` has uncommitted
   changes; preview with `DEV_DRY_RUN=1 make thesis:update`. Without Make:
   `sh thesis-toolkit/tools/scripts/update.sh` (Windows: `update.ps1`).
7. **Removing:** delete `thesis-toolkit/` and the files `--dry-run` listed as `[novo]`; from your
   Makefile, delete the `-include thesis-toolkit/...` line (`-include` does not break `make` if
   the folder disappears). In `.vscode/` merges, the toolkit's configurations have a numeric
   `name` prefix (`1.` to `13.`).

> **Every toolkit command carries the `thesis:` prefix** (`make thesis:help`, `make thesis:build:main`,
> `make thesis:update`...), in a brand-new project or not: nothing collides with what your project
> already has. `make thesis:help` lists the commands.

## First build

```bash
sh thesis-toolkit/tools/scripts/setup-root.sh   # once: root files and the thesis/ folder (Windows: thesis-toolkit\tools\scripts\setup-root.bat)
make thesis:setup T=pucsp/computer-science   # replaces thesis/main.tex with the template's and creates .env
# edit .env with your data (see 05-metadata-env.md)
make thesis:build:main                 # produces thesis/output/Monograph_<Author>_<template>_<date-time>.pdf
```

`make thesis:setup` without `T=` lists the templates. It **overwrites `thesis/main.tex`** (the previous one is
kept in `thesis/.local/backup/<YYYYMMDDHHMM>/`, see `make thesis:restore`) and creates `.env` already filled with the institution's data; an
existing `.env` is never touched. Prefer doing it by hand? `make thesis:env` creates `.env` from
`.env.example` and you pick the template in `\newcommand{\templatename}{...}` in `thesis/main.tex`
([setup and example mains](04-templates.md#starting-point-make-setup)).

The first run downloads the Docker image (a few GB); later runs use the cache. Write the text in
`thesis/content/` ([structure](03-structure.md)).

## Windows

| Message | Cause and fix |
| --- | --- |
| "the command 'docker' was not found" | Docker not installed or not in `PATH`. Install it and reopen the terminal |
| "Cannot connect to the Docker daemon" or pipe not found | Docker Desktop is closed. Open it and retry |
| "could not be found in this WSL 2 distro" | WSL integration off. Docker Desktop, Settings, Resources, WSL Integration, enable the distro |
| Make not found | Optional. Use `python thesis-toolkit/tools/scripts/python/dev.py <command>` |

## Before delivering

- Fill in every `[PLACEHOLDER IN BRACKETS]` in `.env`. `TITLE` capitalizes only the first letter,
  proper names and scientific names.
- To hide `\pendencia{}` notes, change the `todonotes` line in `thesis-toolkit/latex/packages.tex` to
  `\usepackage[disable]{todonotes}`.
- Set `VERSION="Corrigida"` in `.env` if it is the post-defense version.
- Ask your faculty library for the *cataloging card* (ficha catalográfica) and replace the
  placeholder in `thesis/content/front-matter/CatalogCard.tex` (some templates do not use one).
- Write section 1.5 of the introduction (generative AI use), even if only to say you did not use any.
- Run `make thesis:test:pdf` to check the PDF against the ABNT rules ([tests](16-tests-and-releases.md)).
- `thesis-toolkit/docs/` and `thesis-toolkit/docs/examples/` are not part of the thesis: do not deliver them.
