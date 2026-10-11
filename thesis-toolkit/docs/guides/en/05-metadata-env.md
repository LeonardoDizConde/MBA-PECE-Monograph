# Metadata (`.env`)

Author, year, title, university, school, program, advisor, area, city and version appear in many
places of the document. Instead of typing them in each, you write them once in `thesis/.env`.
They feed the document and the PDF name. Back to the [index](README.md).

```bash
make thesis:env   # copies .env.example to .env; never overwrites an existing one
```

`.env` stays out of [Git](https://git-scm.com/) (each person has their own). It is a simple file, one `KEY="value"` line per
field.

| Key | Required | Notes |
| --- | --- | --- |
| `AUTHOR`, `YEAR`, `TITLE`, `UNIVERSITY`, `SCHOOL`, `PROGRAM`, `ADVISOR`, `AREA`, `LOCAL` | yes | `TITLE` with only the first letter capitalized |
| `VERSION` | no (`Original`) | `Original` or `Corrigida` (corrected); prints as "Versão ..." on the title page |

The **template is not here**. It is set only in `thesis/main.tex` ([templates](04-templates.md)).

The file is **not run as shell**: the tools only read it. Inside double quotes, write `\\`, `\"`,
`\$` and `` \` `` for backslash, quote, dollar and backtick.

## Environment variables (pipeline)

Every key can also come from an environment variable with the same name, and it wins over `.env`.
This is how the [GitHub pipeline](10-build-and-ci.md#github-pipeline) receives the data. Empty values
are ignored. Priority, lowest to highest: the optional key default (`VERSION`); `.env` (in the
pipeline, `.env.example` if `.env` does not exist); environment variables. Quick test without
touching the file: `VERSION=Corrigida make thesis:build:main`.

## What happens during the build

Every command that needs the data first runs the tools in `thesis-toolkit/tools/scripts/` ([Python](https://www.python.org/) or shell), which read the
layers above and write to `thesis/.cache/`: `env.tex`, with `\newcommand{\envAuthor}{...}` and the others
(already LaTeX-escaped), and the author name without spaces or accents (`Maria da Silva` becomes
`Maria-Da-Silva`) for the PDF name. If `.env` is missing or a required key is empty, the tool stops
with a clear message. To generate only `env.tex`: `make thesis:env:tex` or `sh thesis-toolkit/tools/scripts/dev env:tex`.
