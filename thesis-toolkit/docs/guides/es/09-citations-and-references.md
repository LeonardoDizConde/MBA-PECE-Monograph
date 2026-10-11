# Citas y referencias

Secciones 4 a 7 de las directrices. El sistema es autor-fecha ("alfabético", 5.1), mediante
`abntex2cite` en modo `[alf]` y el estilo `abntex2-alf` ([BibTeX](https://ctan.org/pkg/bibtex) clásico, no [Biber](https://github.com/plk/biber)). Las referencias viven
en `thesis/content/ref.bib`. Volver al [índice](README.md).

## Cómo citar

| Quieres | Escribe | Resultado |
| --- | --- | --- |
| Entre paréntesis | `\cite{clave}` | `(Silva, 2020)` o `(SILVA, 2020)`, según la plantilla |
| En el flujo del texto | `\citeonline{clave}` | `Silva (2020)` |
| Con página (la cita directa la exige) | `\cite[p.~12]{clave}` | `(Silva, 2020, p. 12)` |
| Cita corta (hasta 3 líneas) | dentro del párrafo, comillas dobles | |
| Cita larga | `\begin{citacao}...\end{citacao}` | sangría de 4 cm, fuente menor, sin comillas |
| *Apud* | ver `thesis-toolkit/docs/examples/citations/` | |
| Expresiones latinas (`ibid.`, `op. cit.`) | solo en notas al pie; evítalas | 4.8 |

Toda obra citada debe estar en las referencias, y viceversa.

### Mayúsculas del nombre del autor

Los ejemplos de la 5.ª edición usan mayúsculas y minúsculas: `(Cervo; Bervian; Da Silva, 2007, p. 32)`. El
estilo antiguo de la NBR 10520 usa mayúsculas: `(SILVA, 2020)`. La plantilla elige (`\templatecitestyle`):
`abnt/generic` usa mayúsculas y minúsculas; las plantillas de curso, mayúsculas. Técnicamente, la opción de estilo
`abnt-cite-style` tiene dos valores cuyas claves difieren solo en las mayúsculas, que BibTeX no distingue;
por eso el paquete se carga con `no-abnt-option-file` y ambas opciones viven en
`thesis/content/abnt-options.bib`. **Conserva ese archivo.** Está separado de `ref.bib` porque `make thesis:lint:bib`
rechaza claves que contienen `=`.

## La lista de referencias

Título `REFERÊNCIAS`, centrado, sin numeración; alfabética, interlineado simple, línea en blanco entre
entradas, alineada a la izquierda; apellidos en mayúsculas y título en **negrita**. Una nota al pie en el
título cita la norma (`thesis-toolkit/latex/components/citations-and-references/references.tex`). Documento en línea: `Disponível em: <URL>.
Acesso em: 8 abr. 2013.` ("Disponible en ... Consultado el ...").

### Tipos de entrada en `ref.bib`

Usa los tipos clásicos de BibTeX (`book`, `article`, `inproceedings`, `phdthesis`, `mastersthesis`,
`techreport`, `misc`, `manual`) con `address` (no `location`) y `year`. **No** ejecutes `biber --tool` para
"limpiar" el archivo: renombra los campos a nombres de [BibLaTeX](https://ctan.org/pkg/biblatex) y borra todos los comentarios.
`make thesis:lint:bib` solo valida. Borra las tres entradas de demostración al inicio.

### Acentos, autores institucionales, motor

- **Los acentos funcionan.** `thesis-toolkit/tools/config/latexmkrc` ejecuta `bibtexu` (BibTeX UTF-8). El `bibtex` clásico
  corta cadenas por la mitad de las letras acentuadas. Escribe en UTF-8.
- **Autor institucional:** mayúsculas y llaves dobles,
  `author = {{INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA}}`.
- **Mismo autor y año** recibe `a`, `b` automáticamente; **sin autor** cita la primera palabra del
  título; **cuatro o más autores** usan `et al.`
