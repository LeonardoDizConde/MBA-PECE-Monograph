# Contribuir

Gracias por querer ayudar. Este repositorio es un **hub de plantillas de tesis y trabajos de conclusión de
curso** para escuelas y universidades de Brasil, y crece con las contribuciones de quienes conocen el modelo
de su propia institución. Original en portugués:
[`../../.github/CONTRIBUTING.md`](../../../../.github/CONTRIBUTING.md). Volver al [índice](README.md).

## Formas de contribuir

| Quiero... | Haz |
| --- | --- |
| Añadir la plantilla de mi universidad | [Plantilla nueva](#plantilla-nueva-de-institución) (lo más valioso) |
| Corregir o mejorar una plantilla existente | Pull request citando la **fuente** de la regla (manual de la institución, norma, trabajos aprobados) |
| Corregir la documentación o traducir | Pull request directo |
| Reportar un error o pedir algo | Abre un *issue* con el [PDF generado](#abrir-un-issue) y lo que esperabas |
| Mejorar las herramientas ([Python](https://www.python.org/), shell, pruebas) | [Código](#código) |

## Plantilla nueva de institución

Una plantilla es una capa fina sobre `abnt/generic`: sobrescribe solo lo que tu institución hace distinto de la
norma. En orden:

1. **Nombre.** El nombre es la ruta de la carpeta del curso, en minúsculas con guiones:
   `<institución principal>/<sub-institución, si existe>/<curso>`, como `pucsp/computer-science` o
   `poli-usp/pece/mba-software-engineering`. La carpeta del curso se divide por tipo de archivo:
   `tex/`, `env/`, `meta/`, `css/` y `word/`.
2. **Carpeta `thesis-toolkit/templates/<nombre>/` con `tex/template.tex`.** Copia la carpeta `pucsp/computer-science` (simple) o
   `poli-usp/pece/mba-software-engineering` (completa). Empieza con `\input{thesis-toolkit/templates/abnt/generic/tex/template}` y
   sobrescribe solo lo necesario. Los hooks están listados en `thesis-toolkit/latex/template.tex`.
3. **Punto de partida en la misma carpeta**: `main.tex` (copia del `thesis/main.tex` de la raíz con
   `\templatename` apuntando a tu plantilla) y `starter.env` (campos de la institución completados).
   Es lo que copia `make thesis:setup T=<nombre>`; la prueba `test_template_mains.py` lo verifica.
4. **Metadatos `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/meta/template.meta`** (`CLAVE=valor`): `INSTITUTION`, `COURSE`,
   `DESCRIPTION`, `BASED_ON`, `WORD_MODEL` y, si el modelo omite un elemento obligatorio, `OMITS`.
5. **Tema CSS `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/css/theme.css`**: las siete
   variables de color (copia uno existente); es el tema de los documentos Markdown a PDF.
6. **Modelo de [Word](https://www.microsoft.com/microsoft-365/word) `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/word/model.docx`**, con el mismo formato (estilos reales, índice
   automático, secciones numeradas solo en la parte de texto).
7. **Evidencia.** En el encabezado del `.tex` indica **de dónde salió cada decisión**: el manual de la
   institución (enlace o extracto), un modelo oficial o trabajos aprobados. Una decisión sin fuente no
   entra. Nunca copies texto de trabajos ajenos sin permiso; usa solo el formato.
8. **Prueba de verdad.** Compila con `make thesis:build:main` después de cambiar `\templatename` en `thesis/main.tex`,
   ejecuta `make thesis:test:pdf` y compara el PDF con el manual de la institución. Adjunta el PDF al pull request.
9. **Documentación.** Añade la institución a la tabla de plantillas de `README.md` y de
   `thesis-toolkit/docs/guides/pt/04-templates.md`.
10. **Pull request.** Usa la plantilla de PR; trae la lista de verificación.

Si la institución ya tiene una clase [LaTeX](https://www.latex-project.org/) oficial, **léela** para extraer medidas y estructura, pero
implementa sobre [abnTeX2](https://www.abntex.net.br/): este repositorio mantiene una única base.

## Lanzar una versión del toolkit (quien mantiene)

1. `main` está en verde: el workflow *Toolkit: CI* ejecuta toda la suite en cada push.
2. `git tag v1.2.0 && git push origin v1.2.0`. El **tag es la fuente de la versión**: el workflow
   *Toolkit: Release* ejecuta las pruebas, escribe `1.2.0` en `thesis-toolkit/.thesis-toolkit.version`
   (el **único** lugar donde vive la versión) en un commit `Release v1.2.0`, lleva ese commit a `main`
   y publica la release con `thesis-toolkit-v1.2.0.zip`/`.tar.gz` (ya con el archivo actualizado) y
   `SHA256SUMS`. Un tag con guion (`1.2.0-rc.1`) pasa a ser pre-release. Si `main` tiene protección de
   rama, permite el push de `github-actions[bot]` para ese workflow.
3. El `make thesis:update` de quienes usan el toolkit descarga esa versión por defecto y muestra
   `versión del toolkit: <instalada> -> <nueva>`.

`thesis-build-pdf.yml` es **otro** workflow: es el de quien *usa* el toolkit (genera el PDF de la
tesis y, en un tag, publica la release de la tesis). No lo confundas con `toolkit-release.yml`, que
solo existe en este repositorio.

## Código

- **Python** (`thesis-toolkit/tools/scripts/python/`): `make thesis:lint:py` debe pasar ([ruff](https://docs.astral.sh/ruff/) estricto). Solo biblioteca estándar en
  las herramientas; bibliotecas externas solo en las pruebas.
- **Shell** (`thesis-toolkit/tools/scripts/shell/`): `sh` POSIX puro. Todo comando existe en **ambas implementaciones** con el
  mismo nombre y salida.
- **Comandos** usan `:` para agrupar (`build:main`, `lint:md`).
- **Pruebas** (`thesis-toolkit/tests/`): nombre `test_given_..._when_..._then_...`, docstring
  `Dado ..., quando ..., então ... [Seção X].` y un caso en `test_checks_self.py`.
- Antes del pull request: `make thesis:lint`, `make thesis:test:pdf` y `make thesis:check:versions`.

## Documentación

El portugués de `thesis-toolkit/docs/guides/pt/` es la fuente; actualiza también `thesis-toolkit/docs/guides/en/` y `thesis-toolkit/docs/guides/es/` (o indica en el
pull request que falta una traducción). Tono: directo y objetivo. `make thesis:lint:md` debe pasar.

## Commits y pull requests

Un tema por pull request; commits en imperativo ("Add the UFSC template"); describe el **porqué**; no
incluyas archivos personales (`.env`, trabajos de colegas, PDFs de terceros). Usa `thesis/.local/` para borradores.

## Abrir un issue

Indica: la plantilla (`\templatename`), tu sistema, cómo compilaste ([Docker](https://www.docker.com/), nativo, Compose), la salida de
`make thesis:check` y, para problemas de formato, el PDF y la regla de la institución que incumple.

## Conducta

Al participar aceptas el [Código de Conducta](code-of-conduct.md).
