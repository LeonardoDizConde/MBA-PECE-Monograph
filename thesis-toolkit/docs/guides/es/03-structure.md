# Estructura del proyecto

Dónde vive cada cosa. Volver al [índice](README.md). Paso a paso: [tutorial](02-tutorial.md).

## Regla general

- **Todo lo tuyo vive en `thesis/`**: tu texto (`thesis/content/`), tus datos (`thesis/.env`), la
  plantilla elegida (`thesis/main.tex`), las imágenes (`thesis/assets/`) y los PDFs generados
  (`thesis/output/`).
- **Todo lo del toolkit vive en `thesis-toolkit/`**: [LaTeX](https://www.latex-project.org/) común, plantillas, herramientas, pruebas
  y documentación. Solo lo tocas para cambiar el comportamiento del repositorio.
- **La raíz solo contiene esas dos carpetas** y los archivos que exigen [Git](https://git-scm.com/), los IDE y [`make`](https://www.gnu.org/software/make/)
  (instalados por `setup-root`, ver abajo).

## Carpetas

| Ruta | Qué es |
| --- | --- |
| `thesis/main.tex` | Punto de entrada. Carga `thesis-toolkit/latex/`, define la plantilla y ordena los elementos |
| `thesis/.env` | Tus datos. Fuera de Git ([metadatos](05-metadata-env.md)) |
| `thesis/content/` | **Lo que tú escribes**: capítulos, pretextuales, postextuales y `ref.bib` |
| `thesis/assets/` | Imágenes y diagramas (`thesis/assets/diagrams/`: `.mmd` [Mermaid](https://mermaid.js.org/) y `.bpmn` [BPMN](https://www.bpmn.org/)) |
| `thesis/output/` | PDFs finales. Fuera de Git |
| `thesis-toolkit/latex/` | El LaTeX común: paquetes, página, metadatos, selector de plantilla y `components/` (figura, tabla, cita...) |
| `thesis-toolkit/templates/` | Una plantilla por institución, con su `main.tex` y `.env` de partida ([plantillas](04-templates.md)) |
| `thesis-toolkit/tools/scripts/` | Las herramientas detrás de los comandos: `python/` (paquete `devtools/`) y `shell/` (`dev.sh` y `lib/`), mismos comandos, organizados en casos de uso, puertos y adaptadores; `help/`, `hooks/`, `tools.env`, el lanzador `dev` y `setup-root` |
| `thesis-toolkit/tools/docker/` | `Dockerfile` y `compose.yaml`: compilar y probar solo con [Docker](https://www.docker.com/) |
| `thesis-toolkit/tools/config/` | Configuración de las herramientas: `latexmkrc`, `latexindent.yaml`, `markdownlint-cli2.jsonc` |
| `thesis-toolkit/tests/` | Pruebas de conformidad del PDF (ABNT) y de las herramientas ([pruebas](16-tests-and-releases.md)) |
| `thesis-toolkit/docs/` | Documentación: guías en `pt/` (fuente), `en/` y `es/` (misma numeración), `reference/` (directrices y evidencia), `templates/` (modelos [Word](https://www.microsoft.com/microsoft-365/word) y CSS) y `examples/`, una demo compilable por componente (`make thesis:build:examples`) |
| `thesis-toolkit/starter/` | Molde de la carpeta `thesis/` (`content/`, `assets/`, `.env.example`). `setup-root`, `make thesis:setup` y `make thesis:env` crean `thesis/` desde él, sin sobrescribir nada |
| `thesis-toolkit/repo-files/` | Fuente de los archivos de la raíz (`.github/workflows/`, `.vscode/`, `.idea/`, `Makefile`, `.tool-versions`, `.vfox.toml`; sin `.gitignore`/`.gitattributes`: las reglas viven en `thesis-toolkit/` y `thesis/`), instalados en la raíz con `setup-root.sh` (Linux/macOS) o `setup-root.ps1`/`.bat` (Windows) |
| `thesis-toolkit/LICENSE` | Licencia del toolkit (0BSD: edición y redistribución libres, sin compromiso del autor). No es la licencia de tu trabajo |
| `.github/workflows/` | Workflows (build, release), `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, plantilla de PR |
| `.vscode/`, `.idea/runConfigurations/` | Atajos de ejecución para [VS Code](https://code.visualstudio.com/) e IDEs de JetBrains |

Los archivos de la raíz (`Makefile`, `.tool-versions`, `.github/` y demás) vienen de
`thesis-toolkit/repo-files/`. Ejecuta una vez `sh thesis-toolkit/tools/scripts/setup-root.sh` (o
`thesis-toolkit\tools\scripts\setup-root.bat` en Windows); el mismo script crea `thesis/`.
El modelo de tus datos es [`thesis/.env.example`](../../../../thesis/.env.example).

## `thesis-toolkit/latex/` y `thesis-toolkit/templates/`

El LaTeX del toolkit vive en `latex/`: los archivos de preámbulo en la raíz de la carpeta y los
componentes en `latex/components/`, agrupados por tema ([arquitectura](18-architecture.md)).

| Carpeta o archivo | Función |
| --- | --- |
| `thesis-toolkit/latex/packages.tex` | Todo `\usepackage` en un solo lugar |
| `thesis-toolkit/latex/page-template.tex` | Fuentes, títulos, leyendas, espaciado ([layout](07-layout-and-typography.md)) |
| `thesis-toolkit/latex/components.tex` | Solo conecta, con `\input`, los componentes de `components/` |
| `thesis-toolkit/latex/template.tex` | Selector de plantilla y los ganchos que puede sobrescribir |
| `thesis-toolkit/latex/env.tex`, `thesis-toolkit/latex/metadata.tex` | Puente del `.env` hacia [abnTeX2](https://www.abntex.net.br/) |
| `thesis-toolkit/latex/components/front-matter/` | Portada interna (`front-page.tex`) y palabras clave (`keywords.tex`) ([pretextuales](06-front-matter.md)) |
| `thesis-toolkit/latex/components/illustrations/` | Figura, tabla, cuadro, algoritmo, diagrama (Mermaid y BPMN) y tabla con cuadrícula (`grid.tex`) ([componentes](08-components.md)) |
| `thesis-toolkit/latex/components/citations-and-references/` | Cita larga (`quotation.tex`) y lista de referencias (`references.tex`) ([citas](09-citations-and-references.md)) |
| `thesis-toolkit/latex/components/todo.tex` | Notas de borrador (`\todo`) |
| `thesis-toolkit/templates/<institución>/[<sub>/]<curso>/` | Un curso por carpeta, dividido por tipo de archivo: `tex/` (`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) y `word/` (`model.docx`) |

## `thesis/content/` y los elementos ABNT

| Elemento | Nombre en portugués | Archivo |
| --- | --- | --- |
| Portada | capa | generada por abntex2 desde los metadatos |
| Hoja de rostro | folha de rosto | generada (`thesis-toolkit/latex/components/front-matter/front-page.tex`) |
| Ficha catalográfica | ficha catalográfica | `front-matter/CatalogCard.tex` |
| Fe de erratas (opcional) | errata | `front-matter/Errata.tex` |
| Hoja de aprobación | folha de aprovação | `front-matter/ApprovalSheet.tex` |
| Dedicatoria (sin título) | dedicatória | `front-matter/Dedication.tex` |
| Agradecimientos | agradecimentos | `front-matter/Acknowledgements.tex` |
| Epígrafe (sin título) | epígrafe | `front-matter/Epigraph.tex` |
| Resumen (portugués, inglés) | resumo, abstract | `front-matter/AbstractPortuguese.tex`, `AbstractEnglish.tex` |
| Listas e índice | listas, sumário | `thesis/main.tex` |
| Capítulos | capítulos | `chapters/01-introduction` a `05-final-considerations` |
| Referencias | referências | `ref.bib` |
| Glosario | glossário | `back-matter/Glossary.tex` |
| Apéndice y anexo | apêndice, anexo | `back-matter/Appendix.tex`, `Annex.tex` |
| Índice remisivo | índice | `back-matter/Index.tex` |

La introducción tiene seis secciones: 1.1 Motivación, 1.2 Objetivo, 1.3 Justificación, 1.4 Método de
investigación, **1.5 Uso de IA generativa** y 1.6 Estructura del trabajo ([IA generativa](17-generative-ai.md)).
