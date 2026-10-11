# Pruebas de conformidad y releases

Dos herramientas para entregar con seguridad: pruebas que miden el **PDF terminado** contra las reglas
ABNT, y un pipeline que convierte un tag de [Git](https://git-scm.com/) en una release comprimida. Volver al
[índice](README.md).

## Por qué probar el PDF y no el código

Puedes escribir el `.tex` correcto y aun así obtener un PDF equivocado: un margen se desborda, [Ghostscript](https://www.ghostscript.com/)
borra los metadatos, un título pierde la negrita. La prueba mira lo que llega a la banca, y la misma regla
se ejecuta en cada build.

## Cuándo bloquean las pruebas y cuándo no

| Dónde | Las pruebas... | Por qué |
| --- | --- | --- |
| `make thesis:build:main`, `build:all` | no se ejecutan | compilar debe ser rápido y funcionar siempre |
| `make thesis:test:pdf` | se ejecutan y muestran el informe | tú decides cuándo verificar |
| Thesis: Build PDF ([GitHub](https://github.com/), manual o en un pull request) | se ejecutan y muestran el informe, **sin bloquear** | el PDF ya está en el artefacto; una regla fallida se vuelve una advertencia |
| Release (tag `v*`) | se ejecutan y **bloquean** | una versión publicada debe cumplir; si falla, no hay release |

## Ejecutar las pruebas

```bash
make thesis:install:test     # una vez: pytest y PyMuPDF (necesita Python)
make thesis:build:main       # compila el PDF en thesis/output/
make thesis:test:pdf         # prueba el último PDF e imprime el informe
make thesis:test:pdf PDF=thesis/output/mio.pdf
make thesis:test:examples    # solo reglas que aplican a cualquier página, sobre los ejemplos
make thesis:compose:test     # lo mismo dentro de Docker Compose, sin instalar nada
```

## El informe

El informe (Markdown) muestra una **tabla resumen por suite**, cada prueba como una frase **"dado,
cuando, entonces"** con la norma al lado, y el mensaje de fallo en una sección plegable. En GitHub aparece
en el resumen de la ejecución y, en pull requests, **como comentario**; en la release, en el texto y como
`TEST-REPORT.md`. El formato del archivo de resultados es **[CTRF](https://ctrf.io/)** (JSON simple compartido por
muchas herramientas).

## Qué se verifica

| Regla | Sección | Archivo |
| --- | --- | --- |
| Papel A4 | 2.2 | `test_layout.py` |
| Márgenes: izquierdo y superior 3 cm, derecho e inferior 2 cm | 2.2 | `test_layout.py` |
| Número de página arriba a la derecha | 2.2.2 | `test_layout.py` |
| Fuentes incrustadas; ningún texto bajo 10 pt; cuerpo en 12 pt | 2.2 | `test_layout.py` |
| Interlineado 1,5 en el texto | 2.2.1 | `test_layout.py` |
| Título y autor conservados en los metadatos | trampa de Ghostscript | `test_document.py` |
| Elementos obligatorios presentes y en orden (una plantilla puede omitir algunos, `OMITS`) | 3.1 | `test_document.py` |
| El índice es el último elemento pretextual; los resúmenes tienen palabras clave | 3.1.2.1 | `test_document.py` |
| Título sin todo en mayúsculas; texto negro | 3.1.1.1, 2.2 | `test_document.py` |
| Pretextuales contados pero sin numerar; texto numerado sin saltos | 2.2.2 | `test_document.py` |
| Los capítulos abren página en negrita y mayúsculas; numeración progresiva | 2.2.1, NBR 6024 | `test_document.py` |
| Toda figura, tabla y cuadro tiene fuente | 2.6, 2.7 | `test_document.py` |

Excepción conocida: las páginas separadoras "APÊNDICES" y "ANEXOS" no imprimen número (desviación de
2.2.2; la prueba las tolera explícitamente hasta que se corrija). Las pruebas también se prueban:
`test_checks_self.py` construye PDFs con márgenes deliberadamente erróneos y comprueba que las
verificaciones los **rechazan**.

## Las pruebas del propio toolkit (para quien mantiene)

El repositorio tiene una suite aparte en `thesis-toolkit/tests/` (`python -m pytest thesis-toolkit/tests`):
estructura de las plantillas, paridad [Python](https://www.python.org/) x shell (`setup`, `restore`, `update`, hooks), mezcla de
`.vscode`, **los scripts de instalación** (`setup-root` y `update`, en proyectos temporales: Makefile
existente, `.vscode` propio, un `thesis/` de otra cosa, sin Python, dry-run, backup), `thesis.mk` y si
**todo enlace relativo de los `.md`** apunta a un archivo que existe. El workflow
`.github/workflows/toolkit-ci.yml` (solo de este repositorio) ejecuta [ruff](https://docs.astral.sh/ruff/), [shellcheck](https://www.shellcheck.net/),
`check:versions` y esa suite en cada push y pull request.

## Releases desde un tag

```bash
git tag v1.0.0
git push origin v1.0.0
```

El mismo workflow del PDF, `thesis-build-pdf.yml`, trata el tag `v*`: se ejecuta en orden y se detiene en el primer error: **build** (PDF), **validate** (pruebas,
bloqueantes) y **release**. La release incluye `thesis-<tag>.zip` y `.tar.gz` (código versionado, vía
`git archive`), el PDF optimizado, `TEST-REPORT.md` y `ctrf.json`, y `SHA256SUMS`
(`sha256sum -c SHA256SUMS`). Un tag con guion (`v1.0.0-rc1`) se vuelve pre-release. Buenas prácticas:
ejecuta `make thesis:test:pdf` antes de etiquetar; usa versiones semánticas; nunca reutilices un tag.
