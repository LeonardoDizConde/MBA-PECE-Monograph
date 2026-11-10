# Primeros pasos

Objetivo: instalar lo mínimo y generar el primer PDF. Luego lee el [tutorial](02-tutorial.md).
¿Dudas con un término (Docker, contenedor, PATH, build)? Mira el [glosario](14-glossary.md). ¿Aún eliges
entre [Word](https://www.microsoft.com/microsoft-365/word) y LaTeX? Lee [por qué LaTeX](00-why-latex.md). Volver al [índice](README.md).

## Qué instalar

Necesitas dos cosas, y una tercera si quieres.

1. **Docker.** Ejecuta LaTeX dentro de un contenedor (una caja aislada), así que no instalas ni LaTeX ni
   MiKTeX. Instala [Docker Desktop](https://docs.docker.com/desktop/) (Windows, macOS) o
   [Docker Engine](https://docs.docker.com/engine/install/) (Linux). Abre Docker y prueba con
   `docker run hello-world`. En Linux, añade tu usuario al grupo `docker`
   ([pasos](https://docs.docker.com/engine/install/linux-postinstall/)) para que [`make`](https://www.gnu.org/software/make/) no pida `sudo`.
2. **[Python](https://www.python.org/) o un shell.** Los dos lenguajes en que están escritos los comandos, con el mismo resultado.
   Elige uno:
   - **shell** (`thesis-toolkit/tools/scripts/shell`): para quien no quiere descargar Python. Necesita un shell POSIX (Linux,
     macOS, [WSL](https://learn.microsoft.com/windows/wsl/) o [Git Bash](https://gitforwindows.org/) en Windows) y nada más. Es el más rápido de configurar y el que usa el
     pipeline de [GitHub](https://github.com/);
   - **Python** (`thesis-toolkit/tools/scripts/python`, el predeterminado de `make`): solo biblioteca estándar, versión 3.9 o
     superior. La versión sugerida está en [`.tool-versions`](../../../../.tool-versions).
3. **GNU Make (opcional).** Un atajo para escribir `make thesis:build:main` en vez de un comando largo. macOS
   y Linux suelen tenerlo. Windows: `choco install make`, `scoop install make` o
   `winget install ezwinports.make`. Sin Make, usa `sh thesis-toolkit/tools/scripts/dev <comando>`.

Verifica todo con `make thesis:check` (o `sh thesis-toolkit/tools/scripts/dev check`). En Windows, `scripts\windows-check.bat` hace
lo mismo sin necesitar ningún lenguaje.

## Elegir shell o Python

```bash
make IMPL=shell thesis:build:main   # shell, sin Python
export DEV_IMPL=shell        # fija la elección en esta terminal y en el git hook
make thesis:build:main
```

Sin la variable, `make` usa Python. `sh thesis-toolkit/tools/scripts/dev` usa Python si existe; si no, shell.

## Sin Docker: TeX Live en tu computador

Si ya tienes [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), `chktex`, `biber` y `latexindent`:

```bash
make thesis:native:build:main       # o --runner native, o DEV_RUNNER=native
make thesis:native:check            # lista lo que falta
```

## Solo Docker Compose

Si tienes Docker y no quieres nada más:

```bash
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm main       # genera el PDF
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm test       # pruebas de conformidad ABNT
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm shell      # bash dentro del contenedor
make thesis:compose:main                                         # igual, con Make
```

## Instalar el toolkit

El toolkit es la carpeta `thesis-toolkit/`. La carpeta del trabajo, `thesis/`, **nace de él**, y
los pocos archivos que herramientas e IDE exigen en la raíz (`.vscode/`, `Makefile`...) los instala
`setup-root`. Hay dos escenarios.

### En un proyecto nuevo

1. Crea el repositorio a partir de este (botón *Use this template* de GitHub), haz un fork o clónalo.
2. En la raíz, ejecuta `setup-root` (una vez):

   ```bash
   sh thesis-toolkit/tools/scripts/setup-root.sh        # Linux, macOS, Git Bash
   thesis-toolkit\tools\scripts\setup-root.bat          # Windows (o setup-root.ps1, en PowerShell)
   ```

   Instala en la raíz `.github/workflows/`, `.vscode/`, `.idea/runConfigurations/`, `Makefile`,
   `.tool-versions` y `.vfox.toml`, y crea `thesis/` (`content/`, `assets/`, `.env.example`,
   `.gitignore` y el `main.tex` de la plantilla `abnt/generic`). No necesita Python: sin él el script usa
   Docker, y sin ambos solo deja de mezclar archivos que ya existen.
3. Elige la plantilla y completa tus datos: `make thesis:setup T=<plantilla>`, edita `thesis/.env` y
   ejecuta `make thesis:build:main` ([primer build](#primer-build)).

### En un proyecto que ya existe

Para quien ya tiene un repositorio (código, otros documentos, quizá su propio `Makefile`,
`.vscode/` e `.idea/`) y quiere añadirle la tesis.

1. **Lleva la carpeta `thesis-toolkit/`** a la raíz de tu repositorio. Tres formas:
   - copiar la carpeta (descarga el ZIP de una *release* o del repositorio);
   - `git subtree add --prefix=thesis-toolkit <url-del-toolkit> main --squash` (actualiza después
     con `git subtree pull`);
   - submódulo: `git submodule add <url-del-toolkit> thesis-toolkit`.
2. **Mira qué pasaría, sin escribir nada:**

   ```bash
   sh thesis-toolkit/tools/scripts/setup-root.sh --dry-run     # Windows: setup-root.ps1 -DryRun
   ```

3. **Ejecútalo sin `--dry-run`.** Nada de lo que ya tienes se sobrescribe:

   | Qué ya existe en la raíz | Qué hace `setup-root` |
   | --- | --- |
   | `Makefile` (o `GNUmakefile`) | **No se sobrescribe.** Solo gana una línea al final: `-include thesis-toolkit/tools/make/thesis.mk`. Los comandos del toolkit llevan el prefijo `thesis:` (`make thesis:build:main`), así que no chocan con tus objetivos, y tu objetivo por defecto no cambia |
   | `.vscode/settings.json`, `launch.json`, `extensions.json` | **Mezcla**: añade solo las claves, configuraciones (por `name`) y extensiones que faltan. Tus valores y comentarios se quedan |
   | `.idea/` | Solo añade los `runConfigurations/` nuevos (nombres `thesis_*.xml`, para no chocar con los tuyos). Un archivo del mismo nombre y contenido distinto se **conserva** sin preguntar; ningún otro archivo de `.idea/` se toca |
   | `.gitignore`, `.gitattributes` | **No se tocan.** Las reglas del toolkit viven en archivos propios, que [Git](https://git-scm.com/) lee por carpeta: `thesis-toolkit/.gitignore`, `thesis-toolkit/.gitattributes` y `thesis/.gitignore` |
   | `.tool-versions`, `.vfox.toml`, `.github/workflows/` | Si no existe, lo instala. Si existe y difiere, **pregunta** (sin terminal, conserva el tuyo) |
   | `thesis/` | Crea solo lo que falta; ningún archivo existente se sobrescribe. Si `thesis/` ya existe y **no** parece una tesis de este toolkit (tiene archivos, pero ni `main.tex` ni `.env.example`), **pregunta** antes de crear nada en ella; sin terminal no crea nada (`--force` crea) |

   `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` y la plantilla de pull request son solo de este
   repositorio y **no** se instalan.

   **¿Sin Python?** La mezcla de los `.vscode/*.json` corre dentro de Docker (imagen
   `python:3.13-alpine` de `thesis-toolkit/tools/scripts/tools.env`): el contenedor corre **sin red** y sin privilegios, ve la raíz
   **solo lectura** y solo devuelve el resultado, que el script graba en el archivo de destino. Sin
   Python y sin Docker, el archivo se conserva tal cual (el script avisa) y lo unes a mano.

   Con `--force` (`-Force`), todo lo que difiere se sobrescribe, **excepto tu Makefile**: úsalo
   solo para refrescar lo que vino del toolkit.
4. **¿No quieres editar tu Makefile?** Usa el del toolkit sin incluirlo:
   `make -f thesis-toolkit/tools/make/thesis.mk thesis:build:main`. Todos los comandos existen
   también sin Make: `sh thesis-toolkit/tools/scripts/dev build:main`.
5. **¿Ya tienes una tesis en LaTeX?** Copia los capítulos a `thesis/content/chapters/`, la
   bibliografía a `thesis/content/ref.bib` y las figuras a `thesis/assets/`; después
   `make thesis:setup T=<plantilla>` y ajusta los `\input` de `thesis/main.tex`.
6. **Actualizar el toolkit:** `make thesis:update` (o `make thesis:update REF=<release|rama|commit>`;
   sin `REF` usa la **última release**). Muestra qué cambia, **pide confirmación** (`YES=1` o
   `--yes` la omite; obligatorio sin terminal), guarda los archivos reemplazados en
   `thesis/.local/backup/toolkit-<AAAAMMDDHHMM>/` y descarga el toolkit del repositorio de `TOOLKIT_REPOSITORY`
   (`thesis-toolkit/tools/scripts/tools.env`; `--repo DUEÑO/REPO` o `THESIS_TOOLKIT_REPOSITORY` lo cambian),
   lo copia sobre `thesis-toolkit/` (las plantillas que solo existen en el tuyo se quedan), ejecuta
   `setup-root` en modo seguro y **no toca tu `thesis/`**. Se niega si `thesis-toolkit/` tiene
   cambios sin commitear; míralo antes con `DEV_DRY_RUN=1 make thesis:update`. Sin Make:
   `sh thesis-toolkit/tools/scripts/update.sh` (Windows: `update.ps1`).
7. **Quitar:** borra `thesis-toolkit/` y los archivos que `--dry-run` listó como `[novo]`; de tu
   Makefile, borra la línea `-include thesis-toolkit/...` (`-include` no rompe `make` si la carpeta
   desaparece). En las mezclas de `.vscode/`, las configuraciones del toolkit tienen `name` con
   prefijo numérico (`1.` a `13.`).

> **Todos los comandos del toolkit llevan el prefijo `thesis:`** (`make thesis:help`,
> `make thesis:build:main`, `make thesis:update`...), en un proyecto nuevo o no: nada choca con lo
> que tu proyecto ya tiene. `make thesis:help` lista los comandos.

## Primer build

```bash
sh thesis-toolkit/tools/scripts/setup-root.sh   # una vez: raíz y carpeta thesis/ (Windows: thesis-toolkit\tools\scripts\setup-root.bat)
make thesis:setup T=pucsp/computer-science   # reemplaza thesis/main.tex por el de la plantilla y crea .env
# edita .env con tus datos (ver 05-metadata-env.md)
make thesis:build:main                 # produce thesis/output/Monograph_<Autor>_<plantilla>_<fecha-hora>.pdf
```

`make thesis:setup` sin `T=` lista las plantillas. **Sobrescribe `thesis/main.tex`** (el anterior queda en
`thesis/.local/backup/<AAAAMMDDHHMM>/`, ver `make thesis:restore`) y crea `.env` ya con los datos de la institución; un `.env` existente
nunca se toca. ¿Prefieres hacerlo a mano? `make thesis:env` crea `.env` a partir de `.env.example` y
eliges la plantilla en `\newcommand{\templatename}{...}` de `thesis/main.tex`
([setup y mains de ejemplo](04-templates.md#punto-de-partida-make-setup)).

La primera ejecución descarga la imagen de Docker (algunos GB); las siguientes usan la caché. Escribe el
texto en `thesis/content/` ([estructura](03-structure.md)).

## Windows

| Mensaje | Causa y solución |
| --- | --- |
| "the command 'docker' was not found" | Docker no instalado o fuera del `PATH`. Instálalo y reabre la terminal |
| "Cannot connect to the Docker daemon" o pipe no encontrado | Docker Desktop está cerrado. Ábrelo y reintenta |
| "could not be found in this WSL 2 distro" | Integración con WSL desactivada. Docker Desktop, Settings, Resources, WSL Integration, activa la distro |
| Make no encontrado | Opcional. Usa `python thesis-toolkit/tools/scripts/python/dev.py <comando>` |

## Antes de entregar

- Completa cada `[MARCADOR ENTRE CORCHETES]` en `.env`. `TITLE` lleva mayúscula solo en la primera
  letra, los nombres propios y los nombres científicos.
- Para ocultar las notas `\pendencia{}`, cambia la línea `todonotes` de `thesis-toolkit/latex/packages.tex` a
  `\usepackage[disable]{todonotes}`.
- Pon `VERSION="Corrigida"` en `.env` si es la versión posterior a la defensa.
- Pide a la biblioteca de tu facultad la *ficha catalográfica* (ficha de catalogación) y reemplaza el
  marcador en `thesis/content/front-matter/CatalogCard.tex` (algunas plantillas no la usan).
- Escribe la sección 1.5 de la introducción (uso de IA generativa), aunque sea para decir que no usaste.
- Ejecuta `make thesis:test:pdf` para verificar el PDF contra las reglas ABNT ([pruebas](16-tests-and-releases.md)).
- `thesis-toolkit/docs/` y `thesis-toolkit/docs/examples/` no son parte de la tesis: no los entregues.
