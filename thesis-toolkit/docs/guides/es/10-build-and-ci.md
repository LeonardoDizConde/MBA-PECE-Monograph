# Build, calidad y CI

Cómo ejecutar comandos, lints, el hook de commit y el pipeline de [GitHub](https://github.com/). Volver al [índice](README.md).
Instalación: [primeros pasos](01-getting-started.md). Términos: [glosario](14-glossary.md).

## Dos elecciones independientes

Cada tarea existe en **dos implementaciones** con los mismos comandos y resultado, y se ejecuta en **dos
modos**. Decide quien ejecuta.

| Implementación | Dónde | Cómo elegir | Necesita |
| --- | --- | --- | --- |
| **[Python](https://www.python.org/)** (predeterminada) | `thesis-toolkit/tools/scripts/python/` | `make <comando>` o `python thesis-toolkit/tools/scripts/python/dev.py <comando>` | Python 3.9+ |
| **Shell** | `thesis-toolkit/tools/scripts/shell/dev.sh` | `make IMPL=shell <comando>` o `sh thesis-toolkit/tools/scripts/shell/dev.sh <comando>` | Shell POSIX. Para quien no quiere descargar Python |

| Modo | Cómo | Necesita |
| --- | --- | --- |
| **[Docker](https://www.docker.com/)** (predeterminado) | `make <comando>` | Docker; sin [LaTeX](https://www.latex-project.org/) instalado |
| **Nativo** | `make thesis:native:<comando>`, `--runner native` o `DEV_RUNNER=native` | [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), `chktex`, `biber`, `latexindent`; **sin Docker** |

`DEV_IMPL=shell` fija la elección. `make thesis:check` muestra lo que falta. `DEV_DRY_RUN=1` muestra los
comandos sin ejecutarlos. Ambas implementaciones leen las mismas imágenes y versiones de
[`thesis-toolkit/tools/scripts/tools.env`](../../../tools/scripts/tools.env).

## Comandos

`make thesis:help` **lista los comandos** (`make thesis:help:es` en español, `make thesis:help:en` en inglés). Los
nombres usan `:` para agrupar (`build:main`, `lint:md`).

**Todos los comandos llevan el prefijo `thesis:`** (`make thesis:build:main`, `make thesis:lint`,
`make thesis:update`...) y viven en `thesis-toolkit/tools/make/thesis.mk`. No existe ningún nombre
sin prefijo (nada de `make build:main`), así que nada choca con lo que tu proyecto ya tiene.
`setup-root` instala un `Makefile` con solo `-include thesis-toolkit/tools/make/thesis.mk`, o añade
esa línea al tuyo. Los argumentos (`T=`, `B=`, `F=`, `O=`, `PDF=`, `REF=`, `IMPL=`) solo cuentan
cuando se pasan en la línea de comandos: las variables del mismo nombre de tu Makefile se ignoran.
Sin tocar ningún Makefile: `make -f thesis-toolkit/tools/make/thesis.mk thesis:build:main`. Sin
Make: `sh thesis-toolkit/tools/scripts/dev <comando>`. Sin Python instalado, Make elige solo la
implementación en shell (o fuérzala con `make IMPL=shell thesis:build:main`).

| Comando | Qué hace |
| --- | --- |
| `make thesis:env` | Crea `.env` desde `.env.example` (nunca sobrescribe) |
| `make thesis:setup T=<plantilla>` | Reemplaza `thesis/main.tex` por el de la plantilla (`thesis-toolkit/templates/`) y crea `.env` si falta. Sin `T=`, abre un menú con flechas. El `thesis/main.tex` anterior va a `thesis/.local/backup/<AAAAMMDDHHMM>/` |
| `make thesis:restore B=<id>` | Vuelve `thesis/main.tex` de un backup (el actual también recibe backup). Sin `B=`, abre un menú con flechas |
| `make thesis:update [REF=<ref>]` | Actualiza `thesis-toolkit/` desde el repositorio de `TOOLKIT_REPOSITORY` en `tools.env` (cualquier fork o nombre): descarga la rama, el tag o el commit (por defecto `main`), lo copia sobre el tuyo (lo que solo tú tienes, como plantillas propias, se queda), mezcla la raíz y crea lo que falte en `thesis/`, que **nunca** se sobrescribe. Se niega si `thesis-toolkit/` tiene cambios sin commitear ([instalar](01-getting-started.md#instalar-el-toolkit)) |
| `make thesis:template` | Lista las plantillas y marca la de `thesis/main.tex` |
| `make thesis:build:main` | Compila `thesis/main.tex`: `latexmk` y Ghostscript en un contenedor; copia a `thesis/output/` |
| `make thesis:build:examples` | Compila `thesis-toolkit/docs/examples/<nombre>/example.pdf` |
| `make thesis:build:all` | Compila `thesis/main.tex` y luego los ejemplos |
| `make thesis:build:diagrams` | Convierte `.mmd` ([Mermaid](https://mermaid.js.org/)) y `.bpmn` a PDF |
| `make thesis:optimize [F=<pdf> [O=<salida>]]` | Reduce PDFs con Ghostscript: sin `F`, todos los PDF de `thesis-toolkit/docs/` en el lugar |
| `make thesis:test:pdf` | Prueba el PDF contra las reglas ABNT y muestra el informe ([pruebas](16-tests-and-releases.md)) |
| `make thesis:test:examples` | Las mismas pruebas que aplican a cualquier página, sobre los PDF de ejemplo |
| `make thesis:lint` | `lint:md`, `lint:tex`, `lint:bib`, `lint:py`, `lint:sh` y `lint:ps1` |
| `make thesis:lint:sh` | `shellcheck` en los scripts de shell (`.sh`, `dev`, hook), en un contenedor |
| `make thesis:lint:ps1` | PSScriptAnalyzer en los `.ps1`; solo corre con `pwsh` y el módulo (si no, avisa y sigue) |
| `make thesis:lint:md`, `lint:md:fix`, `lint:tex`, `lint:bib`, `lint:py` | Lints individuales (`:fix` edita archivos) |
| `make thesis:format:tex` | Reformatea `.tex` con `latexindent` |
| `make thesis:clean`, `make thesis:clean:all` | Elimina auxiliares de LaTeX / además `thesis/.cache/` |
| `make thesis:shell` | Shell interactivo en el contenedor (solo Docker) |
| `make thesis:check`, `make thesis:check:versions` | Verifica requisitos / que las versiones de las herramientas coincidan |
| `make thesis:install:hooks`, `install:test`, `install:lint` | Activa el [git](https://git-scm.com/) hook (solo si `core.hooksPath` aún no está definido; si no, muestra cómo llamar al hook del toolkit desde el tuyo) / instala [pytest](https://docs.pytest.org/) y [PyMuPDF](https://pymupdf.readthedocs.io/) / instala [ruff](https://docs.astral.sh/ruff/) |
| `make thesis:compose:<servicio>` | [Docker Compose](https://docs.docker.com/compose/): `main`, `examples`, `all`, `optimize`, `test`, `lint`, `shell` |

Las imágenes Docker de las herramientas (TeX Live, [markdownlint](https://github.com/DavidAnson/markdownlint), [shellcheck](https://www.shellcheck.net/), Python) están en
`thesis-toolkit/tools/scripts/tools.env` fijadas por **tag y digest** (`nombre:tag@sha256:...`): el
mismo `.tex` produce siempre el mismo PDF, y un tag movido en el registro no cambia lo que corre.
Para actualizar, cambia el tag y el digest juntos; en el repositorio del toolkit [Renovate](https://docs.renovatebot.com/) abre el PR
solo.

## Docker Compose

```bash
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm main        # compila thesis/main.tex
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm test        # pruebas de conformidad ABNT
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm shell       # bash en el contenedor
```

La carpeta [`thesis-toolkit/tools/docker/`](../../../tools/docker/README.md) tiene el `Dockerfile` (dos etapas, imagen sin
privilegios), `compose.yaml` (un servicio por tarea, raíz de solo lectura, sin capacidades extra, **sin
red**), un `.env.example`, una configuración de hadolint y un README. Límite: Compose no renderiza
Mermaid (`.mmd`), que necesita Node y [Chromium](https://www.chromium.org/); [BPMN](https://www.bpmn.org/) funciona.

## Atajos del editor

**[VS Code](https://code.visualstudio.com/):** `.vscode/launch.json` se convierte en configuraciones de Ejecutar y Depurar (Ctrl+Shift+D);
las tareas preguntan implementación y modo. **IDEs de JetBrains:** `.idea/runConfigurations/` tiene una
configuración de ejecución por tarea (separadas para Python o shell, Docker o nativo).

## Tamaño del PDF (Ghostscript)

`build:main` recomprime la salida de `latexmk` con Ghostscript. Para documentos solo de texto el recorte
es de alrededor del 65%. Un punto sutil: Ghostscript 10 descarta por defecto el diccionario `/Info`
(título, autor); ambas implementaciones fuerzan `-dCompatibilityLevel=1.4` para conservarlo, y una prueba
lo verifica. **Todo PDF que generan las herramientas ya sale optimizado.** Para los demás de `thesis-toolkit/docs/`
ejecuta `make thesis:optimize`: los optimiza **en el lugar** y reemplaza el original solo si el resultado es
menor.

## Pipeline de GitHub

| Workflow | Cuándo | Pruebas de conformidad |
| --- | --- | --- |
| `thesis-build-pdf.yml` | Manual (Actions, Thesis: Build PDF), un **pull request del dueño del repositorio** que toca texto, `thesis-toolkit/latex/`, `templates/`, `tools/` o `tests/`, o un tag que envías. **No** corre en push a `main`/merge | En ejecución manual muestran el informe **sin bloquear**. En el PR (informe como comentario) y en tags **bloquean**. El campo `template` solo acepta nombres de plantillas que existen |
| `thesis-build-pdf.yml` (tag `v*`) | Haces push de un tag `v*` (`git tag v1.0.0 && git push origin v1.0.0`) | Compila la plantilla de `thesis/main.tex`, **bloquea** si alguna prueba falla y, si pasan, publica la release de **tu tesis** (zip, tar.gz, PDF, informe y `SHA256SUMS`; [pruebas y releases](16-tests-and-releases.md)) |
| `toolkit-release.yml` | Solo en el repositorio del toolkit: tag `v*` | Ejecuta la suite del toolkit y publica la release del **toolkit** (`thesis-toolkit-<tag>.zip/.tar.gz` + `SHA256SUMS`). Es la "última release" que descarga `make thesis:update`. **No se distribuye** |

Para `thesis-build-pdf.yml`, crea Variables del repositorio con los nombres de `.env.example` (`AUTHOR`,
`TITLE`, ...); ejecuta Actions, Thesis: Build PDF, Run workflow; descarga el PDF desde Artifacts (se conserva un
día). Los pull requests del dueño y los tags compilan **solo** la plantilla de `thesis/main.tex` (la
por defecto del toolkit es `abnt/generic`); una ejecución manual también puede pedir `all` o un nombre.

**Por qué es rápido:** el pipeline corre **nativo, sin Docker** (`DEV_RUNNER=native`): TeX Live y
Ghostscript desde `apt`, Mermaid CLI desde `npm` (la versión de la etiqueta `MERMAID_IMAGE` en
`tools.env`); shell sin `setup-*`; sin limpieza de caché en CI; artefacto sin comprimir; pruebas
fuera de la ruta crítica. La salida completa de las herramientas va a `thesis/.local/logs/` (artefacto
`build-log-<template>`); la terminal muestra solo los pasos y, si falla, el final del log.
