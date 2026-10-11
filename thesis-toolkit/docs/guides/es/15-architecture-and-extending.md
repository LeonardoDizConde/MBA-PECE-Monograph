# Arquitectura y extensión

El mapa de las decisiones del repositorio y recetas para cambiarlo: crear un componente, una plantilla,
un diagrama, una prueba o un comando. Volver al [índice](README.md).

## Decisiones en una tabla

| Tema | Decisión |
| --- | --- |
| Plantilla | Se define solo en `thesis/main.tex` (`\templatename`); ningún `.env`, variable de entorno o pipeline la cambia |
| Componentes | Un archivo por componente en `thesis-toolkit/latex/components/`; `components.tex` solo los activa |
| Diagramas | [Mermaid](https://mermaid.js.org/) y [BPMN](https://www.bpmn.org/) 2.0 se vuelven PDF antes del build; BPMN se dibuja en **[Python](https://www.python.org/) puro**, sin JavaScript |
| Lenguaje | **Python**: el más usado en enseñanza e investigación, legible, sin dependencias para compilar |
| Herramientas | Python y shell, mismos comandos, misma división en bibliotecas por tema (`devtools/*.py`, `lib/*.sh`) |
| Modo | [Docker](https://www.docker.com/) (predeterminado) o [TeX Live](https://www.tug.org/texlive/) nativo |
| Imágenes y versiones | Un solo archivo: `thesis-toolkit/tools/scripts/tools.env` |
| PDFs | Todo PDF generado pasa por [Ghostscript](https://www.ghostscript.com/); `make thesis:optimize` cubre los de `thesis-toolkit/docs/` |
| Calidad | Pruebas escritas como frases "dado, cuando, entonces" miden el PDF terminado y escriben un informe; no bloquean el PDF, bloquean la release |
| Releases | Un tag `v*` compila, valida y publica paquetes comprimidos |
| Docker | `thesis-toolkit/tools/docker/Dockerfile` y `compose.yaml`: compilar y probar solo con Docker |
| [Word](https://www.microsoft.com/microsoft-365/word) | Un modelo por plantilla, con estilos y campos reales |
| IA generativa | Sección 1.5 de la introducción, en [LaTeX](https://www.latex-project.org/) y Word |

## Por qué Python y no Go, Node u otro lenguaje

Python ganó por seis razones, todas al servicio de personas que empiezan en TI y de un entorno académico:
es el lenguaje de la enseñanza y la investigación; mantiene continuidad con el trabajo (`pandas`, `numpy`,
`matplotlib`, Jupyter; la plantilla no los usa, pero el tono los deja a mano); es legible; las
herramientas necesitan **cero dependencias** (solo biblioteca estándar); el contenedor de TeX Live ya trae
`python3`; y funciona igual en Windows, macOS y Linux.

| Alternativa | Qué ganaría | Por qué no |
| --- | --- | --- |
| **Go** | Un único binario rápido | Menos común entre principiantes y académicos; requiere compilación; la velocidad es irrelevante porque el tiempo es de LaTeX |
| **Node y TypeScript** | Ecosistema web | Necesita `npm` y dependencias; duplica los lenguajes que el lector debe leer |
| **Shell** | Existe en toda máquina Unix | Frágil para lógica. **Se mantiene como alternativa** para quien no quiere Python |
| **Make puro** | Ya es el punto de entrada | Excelente para encadenar tareas, pobre para lógica |

El costo real de Python es tener el intérprete instalado. Quien no lo quiera usa la implementación en
shell o [Docker Compose](https://docs.docker.com/compose/).

## Cómo llega `make` al PDF

```text
make thesis:build:main
  Makefile elige la implementación (IMPL o DEV_IMPL) y el modo (native:)
  build:  .env y thesis/main.tex          -> thesis/.cache/env.tex          (metadatos y plantilla)
          .mmd y .bpmn             -> thesis/.cache/diagrams/*.pdf   (en paralelo)
          latexmk y Ghostscript    -> thesis/output/Monograph_<...>.pdf  (un contenedor)
```

## Recetas

**Crear un componente LaTeX.** Escribe `thesis-toolkit/latex/components/<tema>/<nombre>.tex`; añade el `\input` a
`thesis-toolkit/latex/components.tex` (el orden importa); pon las dependencias de paquetes en `thesis-toolkit/latex/packages.tex`;
crea `thesis-toolkit/docs/examples/<nombre>/` con `example.tex` y `snippet.tex`; documéntalo en
[componentes](08-components.md).

**Crear una plantilla.** una carpeta `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/` con `tex/` (`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) y `word/` (`model.docx`, el modelo de Word)
([plantillas](04-templates.md), [contribuir](contributing.md)).

**Añadir un diagrama.** Pon `.mmd` o `.bpmn` en `thesis/assets/diagrams/` con un nombre único y usa
`\figuramermaid` o `\figurabpmn`.

**Añadir una prueba de conformidad.** Mira [pruebas y releases](16-tests-and-releases.md). Cada prueba
nueva viene con un caso en `test_checks_self.py` que demuestra que rechaza un PDF malo.

**Añadir un comando.** Debe existir en **ambas implementaciones**, con el mismo nombre, salida y código de
salida: una función `command_<nombre>` en el módulo correcto de `thesis-toolkit/tools/scripts/python/devtools/use_cases/` y una línea en
`SIMPLE_COMMANDS` (`adapters/cli.py`); una función `command_<nombre>` en la biblioteca correcta de `thesis-toolkit/tools/scripts/shell/lib/use_cases/`, una
línea en `usage` y otra en el `case` final; un objetivo en el Makefile. Las imágenes y versiones nuevas
van en `thesis-toolkit/tools/scripts/tools.env`. Verifica la paridad con `DEV_DRY_RUN=1`.

## Trampas conocidas

Ghostscript 10 descarta título y autor salvo con `-dCompatibilityLevel=1.4`; los archivos creados en el
contenedor pertenecen a root; el renderizador BPMN no es bpmn-js (revisa el PDF); el `.env` no define la
plantilla, a propósito; las páginas separadoras "APÊNDICES" y "ANEXOS" no imprimen número (una
desviación conocida); un `.docx` abierto en Word queda bloqueado en Windows.

## Notas de implementación

El **porqué** de decisiones que antes vivían como comentarios largos en los archivos. Los archivos guardan solo lo esencial y apuntan aquí.

### `thesis/main.tex`

Sigue el orden de la norma: pretextuales, texto, postextuales. Los comentarios `% Seção X.Y` apuntan a las
Directrices de la USP. `\templatename`, `thesis-toolkit/latex/env` y `thesis-toolkit/latex/template` van antes de `\documentclass`
porque la plantilla define opciones de la clase; `\templatesetup` se ejecuta al final para poder
sobrescribir `thesis-toolkit/latex/*.tex`. La fe de erratas se reemplaza por la "Versión corregida" cuando esta se
adopta (no uses ambas). La lista de símbolos se arma a mano (abntex2 no tiene entorno para ella).

### Hooks de plantilla

Una plantilla sobrescribe solo lo que su institución hace distinto: `\templateclassoptions`,
`\templatecitestyle`, `\templatekeywords`, `\templatework`, `\templatepreamble`, `\templatecover`,
`\templatetitlepage`, `\iftplcatalog`, `\iftplapproval`, `\templatesetup` (mira
[plantillas](04-templates.md)). `thesis/main.tex` nunca nombra una plantilla; cada plantilla tiene un archivo
`.meta` que `make thesis:template` muestra y que las pruebas del PDF leen.

### Advertencias de `chktex` silenciadas

Los números 1, 6, 8, 12, 26, 27 y 36 están silenciados (`CHKTEX_MUTED_WARNING_NUMBERS`): en su mayoría
falsos positivos de macros seguidas de líneas en blanco, `\itshape` usado como declaración de fuente,
convención portuguesa del guion, nombres de archivo con puntos en el texto, y un archivo llamado
literalmente `#3` dentro de `\examplepage`.

### De `.env` a LaTeX

Los valores se vuelven `\envAuthor` y similares en `thesis/.cache/env.tex`, con los caracteres especiales
escapados en **una sola pasada** (escapar `\` y luego `{` en dos pasadas rompería lo que insertó la
primera). [Python](https://www.python.org/) y shell producen el mismo archivo.

### Makefile

Los objetivos con `:` necesitan una barra invertida en la definición (`build\:main:`); el patrón
`native\:%` reenvía todo lo que sigue al primer `:` al comando. `make thesis:help` es solo ASCII porque [`make`](https://www.gnu.org/software/make/)
imprime los bytes tal cual y cmd y [PowerShell](https://learn.microsoft.com/powershell/) de Windows usan la página de códigos 850; la ayuda en inglés
y español viene de las herramientas, que cambian la consola a UTF-8.

### Herramientas en shell

POSIX puro (sin arrays, `[[ ]]`, `local`); probadas en `dash`, `bash --posix` y `sh`. En Windows cambian
la página de códigos a UTF-8 (`chcp.com 65001`) cuando la salida es una terminal. La eliminación de
acentos en nombres de archivo se hace letra por letra porque `iconv //TRANSLIT` depende de la configuración
regional.

### Renderizador BPMN

`bpmn_render.py` lee el XML y escribe un PDF de una página en Helvetica (una fuente estándar de PDF, nada
que incrustar), con anchos de la tabla AFM. Escala 0,75 (píxel CSS a punto). Alcance: el núcleo de la
notación.

### Pipelines y Docker

`thesis-build-pdf.yml`: manual y en pull requests; `validate` corre después de `build` con `continue-on-error`.
`thesis-build-pdf.yml` con un tag `v*`: `build`, `validate` bloqueante y luego `release` desde `git archive`. [Docker](https://www.docker.com/): dos etapas,
usuario sin privilegios, raíz de solo lectura, sin red, sin capacidades extra
([`thesis-toolkit/tools/docker/README.md`](../../../tools/docker/README.md)).

### Convención de comentarios

Un comentario explica el **porqué** en una o dos líneas; el historial y las concesiones viven aquí; el
encabezado de un archivo dice qué es y apunta a la guía.
