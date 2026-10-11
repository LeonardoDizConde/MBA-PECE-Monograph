# Plantillas

Una base (ABNT) y una capa fina por institución. Este repositorio es un **hub**: cada escuela o
universidad entra con su propia plantilla, y eres bienvenido a añadir la tuya
([cómo contribuir](contributing.md)). Volver al [índice](README.md).

## Plantillas disponibles

`make thesis:template` lista las plantillas con institución, curso y descripción (desde los archivos `.meta`).

| Plantilla | Institución y curso | Modelo de [Word](https://www.microsoft.com/microsoft-365/word) |
| --- | --- | --- |
| `abnt/generic` | cualquier institución (la base) | [`model.docx`](../../../templates/abnt/generic/word/model.docx) |
| `poli-usp/pece/mba-software-engineering` | USP, Escola Politécnica, PECE, MBA en Ingeniería de Software | [`model.docx`](../../../templates/poli-usp/pece/mba-software-engineering/word/model.docx) |
| `pucsp/computer-science` | PUC-SP, Facultad de Ciencias Exactas y Tecnología, Trabajo de Conclusión de Curso (TCC) de Computación | [`model.docx`](../../../templates/pucsp/computer-science/word/model.docx) |

El **nombre** de una plantilla es la ruta de la carpeta del curso dentro de `thesis-toolkit/templates/`:

```text
<institución principal>/<sub-institución, si existe>/<curso>/<tipo de archivo>/
  ej.: poli-usp/pece/mba-software-engineering/tex/template.tex
```

Todo en minúsculas, con guiones, y la carpeta del curso se divide por **tipo de archivo**: `tex/`
(`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) y `word/`
(`model.docx`, el modelo de Word). El nombre va en `\templatename`, en `make thesis:setup T=...` y en el
nombre del PDF (las barras pasan a guiones).

## Cómo elegir

Elige **solo en `thesis/main.tex`**, en esta línea:

```latex
\newcommand{\templatename}{poli-usp/pece/mba-software-engineering}   % o: abnt, pucsp/computer-science
```

Ningún `.env`, variable de entorno u opción del pipeline cambia la plantilla. Lo que está en `thesis/main.tex`
vale en todas las máquinas y en [GitHub](https://github.com/). `make thesis:template` lista las plantillas y marca la que está en uso.

## Punto de partida: `make thesis:setup`

Cada plantilla tiene en `thesis-toolkit/templates/<nombre>/tex/` un **main de ejemplo** (`main.tex`, igual al
`thesis/main.tex` de la raíz con la línea `\templatename` apuntando a ella) y un **`.env` de partida**
(`starter.env`, con universidad, facultad, programa, área y ciudad ya completados).

```bash
make thesis:setup                       # sin T=: menú, elige con ↑ ↓ y Enter
make thesis:setup T=pucsp/computer-science    # o: sh thesis-toolkit/tools/scripts/dev setup pucsp/computer-science
```

- **Sin `T=` abre un menú**: ↑ ↓ (o `j`/`k`, o el número) eligen, Enter confirma, `q` cancela.
  Sin terminal interactivo (pipeline, redirección) solo lista las plantillas.
- **Sobrescribe `thesis/main.tex`** con el de la plantilla. Si el tuyo era distinto, queda una copia en
  `thesis/.local/backup/<AAAAMMDDHHMM>/main.tex` (año, mes, día, hora y minuto; [Git](https://git-scm.com/) la ignora).
- **Cambia el tema** (`thesis/theme.css`, usado por `.vscode/settings.json` en los documentos
  Markdown a PDF) por el `css/theme.css` de la plantilla; el anterior va al mismo backup.
- **Crea el `.env`** a partir del `.env` de la plantilla. Si `.env` ya existe, se mantiene: tiene tus
  datos. Para empezar de nuevo, bórralo y vuelve a ejecutar.
- Igual en [Python](https://www.python.org/) y en shell. No compila nada; el siguiente paso es `make thesis:build:main`.

### Volver atrás: `make thesis:restore`

```bash
make thesis:restore                     # sin B=: menú de backups, ↑ ↓ y Enter
make thesis:restore B=202610062251      # o: sh thesis-toolkit/tools/scripts/dev restore 202610062251
```

Cada línea del menú muestra el id, una fecha legible y la plantilla de ese `thesis/main.tex`. `restore`
también guarda el `thesis/main.tex` anterior en un backup nuevo, así que restaurar nunca pierde nada (se
puede ir y volver). Si el `thesis/main.tex` actual ya es igual al backup, no hace nada. Dos backups en el
mismo minuto reciben un sufijo (`202610062251-2`). Los backups solo guardan `thesis/main.tex`; `setup` y
`restore` nunca tocan `.env`.

Los mains de ejemplo solo difieren de `thesis/main.tex` en la línea de la plantilla; una prueba
(`thesis-toolkit/tests/test_template_mains.py`) lo garantiza. Al cambiar `thesis/main.tex`, copia el
cambio a `thesis-toolkit/templates/**/tex/main.tex`.

## `abnt/generic`: la base

Archivo `thesis-toolkit/templates/abnt/generic/tex/template.tex`. Implementa la ABNT (NBR 14724, 6023, 6024, 10520 y 6028), usando
las *Directrices de la USP para la presentación de disertaciones y tesis*, 5.ª edición (2024), como
referencia detallada que lista cada regla. Las demás plantillas heredan de ella: diseño de impresión
(`twoside`, `openright`), capítulos en mayúsculas, palabras clave separadas por puntos, resumen precedido
por la referencia del documento, hoja de rostro con versión y área de concentración, citas autor-fecha
en mayúsculas y minúsculas, `(Silva, 2020)`, y una nota al pie que cita la NBR 6023 en el título
Referencias.

## `poli-usp/pece/mba-software-engineering`: la capa del curso

Carga `abnt/generic` y cambia solo lo que el *Modelo* del curso y la mayoría de las tesis anteriores hacen distinto: una
cara sin páginas en blanco, número de capítulo con punto (`1. INTRODUÇÃO`), número de página en 12 pt,
párrafos sin sangría y con una línea en blanco entre ellos, tablas con cuadrícula completa, viñetas en
vez de `a)`, palabras clave separadas por comas, citas `(SILVA, 2020)`, resumen sin referencia.

## `pucsp/computer-science`: trabajo de conclusión de curso de la PUC-SP

Carga `abnt/generic`. Las decisiones vienen de la antigua tesis en [LaTeX](https://www.latex-project.org/) del curso y del "Modelo TCC PUCSP
(Computação)" de [Overleaf](https://www.overleaf.com/) (clase `abntpuc`, de João Fouyer, CC BY 4.0).

| Ajuste | `abnt/generic` | `pucsp/computer-science` |
| --- | --- | --- |
| Páginas | a doble cara | `oneside`, `openany` |
| Fuente | Helvetica | Times (`mathptmx`) |
| Portada | la de abntex2 | universidad, facultad y curso arriba, título en negrita y mayúsculas, autores a la derecha, ciudad y año |
| Hoja de rostro | `thesis-toolkit/latex/components/front-matter/front-page.tex` | autores, título, naturaleza del trabajo en la mitad derecha, orientador |
| Ficha catalográfica | sí | **no** (`\tplcatalogfalse`) |
| Hoja de aprobación | sí | **no** (`\tplapprovalfalse`) |
| Resumen | con referencia del documento | sin ella |
| Palabras clave | separadas por puntos | separadas por comas |
| Citas | `(Silva, 2020)` | `(SILVA, 2020)` |

Los datos de cada trabajo vienen de `.env`: `UNIVERSITY`, `SCHOOL`, `PROGRAM`, `ADVISOR`. Varios
autores: escribe los nombres separados por comas en `AUTHOR`. Las leyendas se quedan **encima** de
figuras y tablas, como exige la ABNT. Las pruebas del PDF omiten la hoja de aprobación para esta
plantilla (`OMITS` en `.meta`).

## Hooks disponibles para una plantilla

| Hook | Propósito |
| --- | --- |
| `\templateclassoptions` | opciones de la clase (`oneside`, `openany`, `chapter=TITLE`) |
| `\templatecitestyle` | mayúsculas del apellido en las citas |
| `\templatekeywords` | palabras clave de los metadatos del PDF |
| `\templatework` | tipo de trabajo (`Monografia`, `Trabalho de Conclusão de Curso`) |
| `\templatepreamble` | naturaleza del trabajo en la hoja de rostro |
| `\templatecover`, `\templatetitlepage` | portada y hoja de rostro propias |
| `\iftplcatalog`, `\iftplapproval` | activar o desactivar la ficha catalográfica y la hoja de aprobación |
| `\templatesetup` | fuente, espaciado, listas, tablas |

## Crea tu plantilla

1. Copia la carpeta `thesis-toolkit/templates/pucsp/computer-science/` (simple) o `thesis-toolkit/templates/poli-usp/pece/mba-software-engineering/`
   (completa) a `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/` (la sub-institución solo si existe)
   y renombra lo necesario; cada tipo de archivo queda en su subcarpeta (`tex/`, `env/`, `meta/`, `css/`, `word/`).
2. Mantén `\input{thesis-toolkit/templates/abnt/generic/tex/template}` al inicio para heredar de ella.
3. Sobrescribe solo los hooks que necesites.
4. Cambia `\templatename` en `thesis/main.tex` al nombre del archivo y compila.
5. Crea `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/tex/main.tex` (copia de `thesis/main.tex` con tu `\templatename`) y
   `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/env/starter.env` (campos de la institución), para que `make thesis:setup T=<nombre>` funcione.
6. Crea el tema de colores en `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/css/theme.css`
   (copia uno existente y ajusta las siete variables): es lo que `make thesis:setup` copia a
   `thesis/theme.css`.
7. Haz el modelo de Word en `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/word/model.docx` y abre un pull request
   ([contribuir](contributing.md)).
