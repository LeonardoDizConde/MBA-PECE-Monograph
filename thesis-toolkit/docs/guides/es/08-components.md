# Componentes (`thesis-toolkit/latex/components/`)

Los componentes son atajos que esconden código ABNT repetitivo: escribes `\begin{figura}` y el título, la
etiqueta y la fuente salen en el lugar correcto. Los nombres y las etiquetas impresas se quedan en
portugués a propósito, porque eso es lo que escribes y lo que aparece en una tesis en portugués. Cada
componente tiene una demo en `thesis-toolkit/docs/examples/<nombre>/` (`make thesis:build:examples`). Volver al
[índice](README.md).

Cada componente es un archivo en `thesis-toolkit/latex/components/`. `thesis-toolkit/latex/components.tex` solo los activa con
`\input`. Para desactivar uno, comenta su línea. Para crear el tuyo, escribe
`thesis-toolkit/latex/components/<tema>/<nombre>.tex` y añade el `\input` (el orden importa: `diagram` usa `figure`).

## Figura, tabla, cuadro y algoritmo

```latex
\begin{figura}{etiqueta}{título}{fuente}      ... \end{figura}
\begin{tabela}{etiqueta}{título}{fuente}      ... \end{tabela}
\begin{quadro}{etiqueta}{título}{fuente}      ... \end{quadro}
\begin{algoritmo}{etiqueta}{título}{fuente}   ... \end{algoritmo}
```

- Título arriba y "Fonte:" (fuente) abajo. Referencia con `Figura~\ref{fig:etiqueta}`,
  `Tabela~\ref{tab:etiqueta}`, `Quadro~\ref{qua:etiqueta}` y `Algoritmo~\ref{alg:etiqueta}`.
- **`[leyenda]` opcional al final** imprime una nota explicativa entre el contenido y la fuente.
- **Termina la fuente con punto**: `{O autor (2025).}`.
- `quadro` es el "cuadro" ABNT: contenido textual o comparativo con numeración propia, distinto de una
  tabla. El título va **arriba**. Lista: `\listadequadros`.
- Las tablas siguen el IBGE: sin líneas verticales, líneas horizontales más gruesas alrededor del
  encabezado (`booktabs`). La plantilla del curso dibuja una cuadrícula.
- Las tablas que cruzan páginas usan `longtable`; copia `thesis-toolkit/docs/examples/long-table/`.
- Cita larga: `\begin{citacao}` da exactamente una sangría de 4 cm.

## Diagramas Mermaid

```latex
\figuramermaid{etiqueta}{título}{fuente}{nombre-de-archivo}[leyenda opcional]
```

[LaTeX](https://www.latex-project.org/) no entiende [Mermaid](https://mermaid.js.org/). Escribe `thesis/assets/diagrams/nombre-de-archivo.mmd`
(ejemplo: `thesis-toolkit/docs/examples/mermaid/example-flow.mmd`). Antes de cada build las herramientas convierten cada
`.mmd` a `thesis/.cache/diagrams/nombre-de-archivo.pdf` con `mmdc`; `\figuramermaid` lo inserta en una figura
ABNT. Sin `.mmd`, no pasa nada. Conversión independiente: `make thesis:build:diagrams`.

## Diagramas BPMN

```latex
\figurabpmn{etiqueta}{título}{fuente}{nombre-de-archivo}[leyenda opcional]
```

[BPMN 2.0](https://www.omg.org/spec/BPMN/2.0/) es el estándar para procesos de negocio. Dibuja en
[Camunda Modeler](https://camunda.com/download/modeler/), [bpmn.io](https://demo.bpmn.io/), Bizagi o
draw.io (exportando BPMN) y guarda en `thesis/assets/diagrams/nombre-de-archivo.bpmn` (ejemplo:
`thesis-toolkit/docs/examples/bpmn/example-process.bpmn`). El archivo necesita la parte gráfica
(`bpmndi:BPMNDiagram`), que los modeladores ya escriben. Antes de cada build,
`thesis-toolkit/tools/scripts/python/devtools/adapters/bpmn_render.py` lee el XML y dibuja el PDF en **[Python](https://www.python.org/) puro, solo biblioteca
estándar**: sin Node, sin navegador, sin internet.

**Cubierto:** eventos (inicio, fin, intermedios, de borde, con marcadores de mensaje, temporizador,
señal y terminación), tareas y subprocesos, compuertas (exclusiva, paralela, inclusiva, basada en
eventos), pools y carriles, flujos de secuencia y de mensaje, asociaciones, anotaciones de texto, objetos
de datos. **No se dibujan:** íconos de tipo de tarea (usuario, servicio), marcadores de bucle y algunos
marcadores de evento (error, escalamiento). Revisa el resultado en `thesis-toolkit/docs/examples/bpmn/example.pdf` antes
de entregar.

## Notas de borrador, palabras clave, listas

`\pendencia{texto}` crea una nota resaltada (para ocultarlas todas, pon `todonotes` en `[disable]` en
`thesis-toolkit/latex/packages.tex`). `\palavraschave{una, dos, tres}` imprime las palabras clave separadas por
`\kwdelim` (un punto por defecto; una plantilla puede cambiarlo con `\renewcommand{\kwdelim}{, }`).
`alineas` y `subalineas` dan ítems `a)` que terminan en `;` (el último en `.`).

## Más reglas con ejemplos

`thesis-toolkit/docs/examples/` también cubre numeración de secciones, siglas (primera mención completa, luego la sigla
entre paréntesis), ecuaciones, notas al pie, citas (directa corta y larga, indirecta, *apud*) y gráficos.
