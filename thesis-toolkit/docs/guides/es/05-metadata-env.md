# Metadatos (`.env`)

Autor, año, título, universidad, escuela, programa, orientador, área, ciudad y versión aparecen en muchos
lugares del documento. En vez de escribirlos en cada uno, los escribes una vez en `thesis/.env`.
Alimentan el documento y el nombre del PDF. Volver al [índice](README.md).

```bash
make thesis:env   # copia .env.example a .env; nunca sobrescribe uno existente
```

`.env` queda fuera de [Git](https://git-scm.com/) (cada persona tiene el suyo). Es un archivo simple, una línea `CLAVE="valor"`
por campo.

| Clave | Obligatoria | Notas |
| --- | --- | --- |
| `AUTHOR`, `YEAR`, `TITLE`, `UNIVERSITY`, `SCHOOL`, `PROGRAM`, `ADVISOR`, `AREA`, `LOCAL` | sí | `TITLE` con mayúscula solo en la primera letra |
| `VERSION` | no (`Original`) | `Original` o `Corrigida` (corregida); se imprime como "Versão ..." en la hoja de rostro |

La **plantilla no está aquí**. Se define solo en `thesis/main.tex` ([plantillas](04-templates.md)).

El archivo **no se ejecuta como shell**: las herramientas solo lo leen. Dentro de comillas dobles,
escribe `\\`, `\"`, `\$` y `` \` `` para barra invertida, comilla, dólar y acento grave.

## Variables de entorno (pipeline)

Toda clave también puede venir de una variable de entorno con el mismo nombre, y gana sobre `.env`. Así
recibe los datos el [pipeline de GitHub](10-build-and-ci.md#github-pipeline). Los valores vacíos se
ignoran. Prioridad, de menor a mayor: el valor por defecto de la clave opcional (`VERSION`); `.env` (en
el pipeline, `.env.example` si `.env` no existe); variables de entorno. Prueba rápida sin tocar el
archivo: `VERSION=Corrigida make thesis:build:main`.

## Qué pasa durante el build

Todo comando que necesita los datos ejecuta primero las herramientas de `thesis-toolkit/tools/scripts/` ([Python](https://www.python.org/) o shell), que
leen las capas anteriores y escriben en `thesis/.cache/`: `env.tex`, con `\newcommand{\envAuthor}{...}` y los
demás (ya escapados para [LaTeX](https://www.latex-project.org/)), y el nombre del autor sin espacios ni acentos (`Maria da Silva` pasa a
ser `Maria-Da-Silva`) para el nombre del PDF. Si falta `.env` o una clave obligatoria está vacía, la
herramienta se detiene con un mensaje claro. Para generar solo `env.tex`: `make thesis:env:tex` o
`sh thesis-toolkit/tools/scripts/dev env:tex`.
