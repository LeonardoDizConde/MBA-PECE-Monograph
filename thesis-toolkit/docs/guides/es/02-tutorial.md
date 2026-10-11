# Tutorial: de la instalación al PDF de entrega

Un recorrido por todo el trabajo, en el orden en que lo haces. Cada paso apunta a la guía con detalles.
Volver al [índice](README.md).

## Cinco reglas que evitan el 90% de los problemas

1. **Solo editas tres lugares:** `.env` (tus datos), `thesis/content/` (tu texto) y, de vez en cuando,
   `thesis/main.tex` (plantilla y elementos opcionales).
2. **Las preferencias no van en `thesis-toolkit/latex/` ni en `thesis-toolkit/latex/components/`.** Si tu curso quiere algo distinto, eso es una plantilla:
   mira [plantillas](04-templates.md).
3. **Lo opcional está comentado en `thesis/main.tex`:** dedicatoria, epígrafe, listas, glosario, índice. Quita
   el `%` del `\input` para activarlo.
4. **Compila siempre con [`make`](https://www.gnu.org/software/make/)** (o los atajos del editor). Genera `thesis/.cache/env.tex` desde `.env` y
   ejecuta el [BibTeX](https://ctan.org/pkg/bibtex) correcto. Llamar a `pdflatex` a mano se salta ambos.
5. **El texto normalmente va en portugués, en UTF-8.** Los acentos funcionan en todas partes, incluido
   `.bib`.

## 1. Preparar

1. Haz un fork del repositorio o úsalo como plantilla. Instala [Docker](https://www.docker.com/) y, si quieres, Make
   ([primeros pasos](01-getting-started.md)).
2. `make thesis:setup T=<plantilla>` (`abnt/generic`, `poli-usp/pece/mba-software-engineering`, `pucsp/computer-science`...;
   `make thesis:template` las lista). Reemplaza `thesis/main.tex` por el de la plantilla y crea `.env`
   ([setup](04-templates.md#punto-de-partida-make-setup)). A mano: `make thesis:env` y la línea
   `\newcommand{\templatename}{...}` de `thesis/main.tex`, el único lugar que define la plantilla.
3. Completa `.env` ([metadatos](05-metadata-env.md)). `TITLE` lleva mayúscula solo en la primera
   letra, los nombres propios y los nombres científicos.
4. `make thesis:build:main`. El PDF queda en `thesis/output/Monograph_<Autor>_<plantilla>_<fecha-hora>.pdf`.

## 2. El ciclo diario

Edita `thesis/content/`, ejecuta `make thesis:build:main`, abre el PDF más reciente en `thesis/output/`. El build repite [LaTeX](https://www.latex-project.org/)
y BibTeX hasta que el índice y las referencias se estabilizan, así que una ejecución basta. No necesitas
saber LaTeX para empezar; los [recursos de aprendizaje](13-learning-resources.md) tienen tutoriales cortos.

## 3. Elementos pretextuales

| Elemento | Archivo | Qué hacer |
| --- | --- | --- |
| Portada, hoja de rostro | generadas desde `.env` | Nada. Revisa el PDF. `VERSION="Corrigida"` tras la defensa |
| Ficha catalográfica y autorización | `thesis/content/front-matter/CatalogCard.tex` | Reemplaza el marcador con la ficha de la biblioteca |
| Hoja de aprobación | `ApprovalSheet.tex` | Nada. Nombres y fecha quedan en blanco hasta la defensa |
| Dedicatoria, epígrafe | `Dedication.tex`, `Epigraph.tex` | Opcionales; descomenta en `thesis/main.tex`. No llevan título |
| Agradecimientos | `Acknowledgements.tex` | Menciona CAPES o FAPESP si te financiaron |
| Resumen (portugués e inglés) | `AbstractPortuguese.tex`, `AbstractEnglish.tex` | Un párrafo, de 150 a 500 palabras, `\palavraschave{una, dos, tres}` |
| Listas | `thesis/main.tex` | Activa las que tengan 5 o más ítems; edita la lista de siglas |

Más en [pretextuales](06-front-matter.md).

## 4. Capítulos

Están en `thesis/content/chapters/01-introduction` a `05-final-considerations`. El contenido es LaTeX simple:

```latex
\section{Motivación}
\subsection{Contexto}
```

La numeración, el índice y el estilo de títulos son automáticos. Para un capítulo nuevo, crea
`thesis/content/chapters/NN-nombre/Nombre.tex` que empiece con `\chapter{Título}` y añade el `\input` a
`thesis/main.tex`. Cada sección necesita su propio texto, no solo sus subsecciones.

**Sección 1.5, uso de IA generativa.** La introducción tiene una sección obligatoria: "Uso de Inteligência
Artificial (IA) Generativa". Declara si usaste herramientas de IA y cómo, o di que no usaste. Mira
[IA generativa](17-generative-ai.md).

## 5. Figuras, tablas y cuadros

Las imágenes van en `thesis/assets/`. Los entornos se encargan del título, la etiqueta y la fuente:

```latex
\begin{figura}{arq}{Arquitectura propuesta}{O autor (2026).}
    \includegraphics[width=0.8\textwidth]{thesis/assets/architecture.png}
\end{figura}

Como muestra la Figura~\ref{fig:arq}, ...
```

- Las etiquetas llevan prefijo: `fig:`, `tab:`, `qua:`, `alg:`.
- **Termina la fuente con punto.** Se imprime como `Fonte: O autor (2026).` ("Fonte" significa fuente).
- Las tablas usan `tabela` con los mismos argumentos. Diagramas: `\figuramermaid` y `\figurabpmn`.

## 6. Citas y referencias

Añade entradas a `thesis/content/ref.bib` (BibTeX clásico, UTF-8) y cita:

```latex
Según \citeonline{silva2020}, ...             % Silva (2020)
... como se muestra \cite{silva2020}.         % (Silva, 2020) o (SILVA, 2020), según la plantilla
\cite[p.~12]{silva2020}                       % cita directa: la página es obligatoria
```

Borra las tres entradas de demostración al inicio de `ref.bib`. **Conserva** `thesis/content/abnt-options.bib`.
`make thesis:lint:bib` valida el archivo. Más en [citas y referencias](09-citations-and-references.md).

## 7. Antes de entregar

1. Ningún `[MARCADOR]` queda en `.env` ni en `thesis/content/`.
2. `make thesis:lint` pasa. 3. `make thesis:test:pdf` pasa ([pruebas](16-tests-and-releases.md)).
4. La ficha catalográfica está en su lugar (si tu plantilla la usa) y `VERSION` es correcta.
5. Entrega solo el PDF. `thesis-toolkit/docs/` y `thesis-toolkit/docs/examples/` se quedan fuera.

## 8. Publicar una versión

```bash
git tag v1.0.0 && git push origin v1.0.0
```

La release sale con el PDF, el código fuente comprimido y las pruebas ya ejecutadas
([pruebas y releases](16-tests-and-releases.md)).

## Problemas comunes

| Síntoma | Causa y solución |
| --- | --- |
| "`thesis/.cache/env.tex` not found" | Ejecutaste `pdflatex` o `latexmk` directamente. Usa `make` |
| "`.env` not found" o valor faltante | Ejecuta `make thesis:env`. Toda clave obligatoria necesita valor |
| El build falla y queda `thesis/.cache/` | Abre `thesis/.cache/main.log` y busca la primera línea que empieza con `!`. `make thesis:clean:all` reinicia |
| Cambiar la plantilla no cambia nada | Solo cuenta en `\newcommand{\templatename}{...}` de `thesis/main.tex` |
| Páginas en blanco en el PDF | `abnt/generic` es a doble cara como una tesis impresa; las plantillas de curso son a una cara |
| `(?)` o `??` en una cita | Suele ser la primera pasada; `make` repite. Si persiste, la clave no está en `ref.bib` |
| Acentos raros en las referencias | `.bib` debe ser UTF-8. El build usa `bibtexu`, que entiende acentos |
