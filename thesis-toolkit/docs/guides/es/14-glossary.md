# Glosario técnico

Qué significa cada término en este repositorio, en pocas palabras. Usa Ctrl+F. Volver al
[índice](README.md).

## Cotidiano

| Término | Significado |
| --- | --- |
| **Build** (compilar) | Convertir el código fuente (`.tex`, `.bib`, `.env`) en el PDF. En [Word](https://www.microsoft.com/microsoft-365/word) ves el resultado mientras escribes (WYSIWYG); en LaTeX escribes comandos y el compilador arma el documento. Aquí: `make thesis:build:main` |
| **Lint** | Programa que **lee** archivos sin ejecutarlos y señala problemas de forma o errores probables. `make thesis:lint` ejecuta los linters de Markdown, LaTeX, bibliografía y [Python](https://www.python.org/) |
| **Fix** (corregir) | Algunos linters reparan lo que señalan (`make thesis:lint:md:fix`). Edita archivos, por eso está separado de `lint` |
| **Format** (formatear) | Ordenar espacios e indentación sin cambiar el significado (`make thesis:format:tex`) |
| **Test** (prueba) | Una verificación automática con resultado aprobado o fallido. `make thesis:test:pdf` mide el PDF terminado contra las reglas ABNT |
| **Optimizar PDF** | Recomprimir el PDF con [Ghostscript](https://www.ghostscript.com/) para que pese menos (`make thesis:optimize`) |
| **Placeholder** (marcador) | Texto provisional entre corchetes (`[NOMBRE COMPLETO DEL AUTOR]`) que reemplazas |

## Línea de comandos

| Término | Significado |
| --- | --- |
| **Terminal y shell** | La ventana donde escribes comandos, y el programa que los interpreta |
| **PATH** | Lista de carpetas donde el sistema busca programas |
| **Make y Makefile** | Make ejecuta recetas del `Makefile`. Cada receta es un objetivo (*target*): `make thesis:build:main` ejecuta `build:main`. Atajo opcional |
| **Implementación** (`python`, `shell`) | Las herramientas existen en dos lenguajes con los mismos comandos. Se elige con `make IMPL=shell thesis:build:main` o `DEV_IMPL` |
| **Código de salida** | Número que devuelve un programa al terminar: 0 funcionó, cualquier otro falló |
| **Fijar versión** (*pin*) | Escribir la versión exacta (`ruff==0.16.10`) para que los resultados sean reproducibles |
| **`DEV_DRY_RUN`** | Variable que hace que las herramientas solo impriman los comandos |

## Docker y modos

| Término | Significado |
| --- | --- |
| **[Docker](https://www.docker.com/)** | Ejecuta programas en entornos aislados e idénticos en cualquier computador |
| **Imagen** | El paquete listo de un entorno (`texlive/texlive` trae todo [TeX Live](https://www.tug.org/texlive/)) |
| **Contenedor** | Una ejecución desechable de una imagen |
| **Volumen** (`-v`) | Comparte una carpeta de tu computador con el contenedor |
| **Dockerfile** | Receta que construye una imagen (`thesis-toolkit/tools/docker/Dockerfile`) |
| **[Docker Compose](https://docs.docker.com/compose/)** | Un archivo (`thesis-toolkit/tools/docker/compose.yaml`) que describe comandos listos, uno por servicio (`main`, `test`, `shell`) |
| **Modo Docker / modo nativo** | Las herramientas corren en contenedores / las herramientas instaladas en tu computador (`--runner native`) |

## LaTeX y el documento

| Término | Significado |
| --- | --- |
| **LaTeX** | Sistema donde describes la estructura en texto y él se ocupa de la tipografía ([por qué LaTeX](00-why-latex.md)) |
| **TeX Live** | La distribución que reúne LaTeX y miles de paquetes |
| **Clase** (`abntex2`) | Define el tipo de documento y el diseño; [abnTeX2](https://www.abntex.net.br/) implementa las normas ABNT |
| **Paquete** (`\usepackage`) | Extensión que añade funciones. Todos los usados están en `thesis-toolkit/latex/packages.tex` |
| **Macro** | Un comando que empieza con barra invertida (`\chapter`, `\cite`) |
| **Componente** | Macros y entornos listos para elementos ABNT, un archivo cada uno en `thesis-toolkit/latex/components/` |
| **Plantilla** (*template*) | Un conjunto de decisiones de formato sobre la base: `abnt/generic`, `poli-usp/pece/mba-software-engineering`, `pucsp/computer-science`. Se define solo en `thesis/main.tex` |
| **[BibTeX](https://ctan.org/pkg/bibtex), `bibtexu`** | Programas que construyen la lista de referencias desde `ref.bib` (`bibtexu` entiende acentos) |
| **[Mermaid](https://mermaid.js.org/), [BPMN](https://www.bpmn.org/)** | Notación de texto para diagramas / notación estándar para procesos de negocio (XML `.bpmn`) |
| **UTF-8** | Codificación que guarda bien los acentos; todo archivo del proyecto la usa |

## Word

| Término | Significado |
| --- | --- |
| **Estilo** | Un conjunto de formato con nombre ("Título 1"). Aplicar estilos, en vez de formatear a mano, permite índices y numeración automáticos |
| **Campo** | Un fragmento de Word que se recalcula (índice, número de página, referencia cruzada). Se actualiza con F9 |
| **Leyenda y SEQ** | La leyenda numera figuras y tablas con un campo SEQ; las listas de figuras y tablas se construyen a partir de él |
| **Sección** | Un tramo con su propio encabezado y numeración: los pretextuales no imprimen número, el texto sí |
| **Control de cambios** | Función de Word que registra cada edición para que el orientador la acepte o rechace |

## Git, calidad y automatización

| Término | Significado |
| --- | --- |
| **[Git](https://git-scm.com/) y repositorio** | Sistema que guarda el historial de versiones; el repositorio es la carpeta versionada |
| **Fork, commit, tag** | Tu copia del repositorio de otra persona / un punto guardado del historial / un nombre fijo para un commit (`v1.0.0`) |
| **Release** | Una publicación de [GitHub](https://github.com/) con archivos para descargar: PDF, código comprimido y `SHA256SUMS` |
| **SHA256SUMS** | Lista de huellas digitales de archivos, para comprobar que una descarga no fue alterada |
| **Git hook / pre-commit** | Script que Git ejecuta antes de cada commit y que cancela el commit si falla |
| **Pipeline, CI, workflow** | Secuencia automática de pasos en un servidor ([GitHub Actions](https://docs.github.com/actions)) y el archivo que la describe |
| **[pytest](https://docs.pytest.org/), [PyMuPDF](https://pymupdf.readthedocs.io/), [ruff](https://docs.astral.sh/ruff/)** | Ejecutor de pruebas, la biblioteca que lee el PDF para medirlo y el linter de Python |
| **[CTRF](https://ctrf.io/)** | Common Test Report Format: JSON simple compartido por muchas herramientas de prueba |
| **Dado, cuando, entonces** (*given, when, then*) | Escribir una prueba como una frase: dada una situación, cuando algo ocurre, entonces este es el resultado |

## Normas y escritura académica

| Término | Significado |
| --- | --- |
| **ABNT y NBR** | Asociación Brasileña de Normas Técnicas y sus normas (NBR 6023 referencias, 10520 citas, 14724 trabajos académicos) |
| **Directrices de la USP** | El documento detallado que la plantilla base usa como referencia |
| **Pretextuales, texto, postextuales** | Elementos antes del texto, el texto y elementos después del texto |
| **Autor-fecha** | Cita `(Silva, 2020)`, a diferencia de la numérica |
| **Cita directa, indirecta, *apud*** | Cita literal, paráfrasis, y citar a un autor a través de otro |
| **IA generativa** | Herramientas que producen texto, código o imágenes a partir de instrucciones; declara su uso en la sección 1.5 ([IA generativa](17-generative-ai.md)) |
