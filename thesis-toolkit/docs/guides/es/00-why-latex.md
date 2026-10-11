# Por qué LaTeX, y cuándo basta Word

Resumen: Word es más rápido para empezar. [LaTeX](https://www.latex-project.org/) es más barato para terminar. Una tesis dura meses y
tiene reglas de formato estrictas, así que pesa más el costo de terminar. Volver al [índice](README.md).

## La idea en tres frases

1. En Word escribes y das formato al mismo tiempo, con el ratón, y el archivo guarda el resultado visual.
2. En LaTeX escribes el contenido y declaras la estructura ("esto es un capítulo", "esto es una
   figura"); el formato viene de reglas escritas una sola vez.
3. Cambiar una regla (margen, fuente, espaciado) es una línea en LaTeX. En Word es revisar todo el
   documento, y siempre queda un párrafo distinto.

## Lado a lado

| Tema | Word | LaTeX (este repositorio) |
| --- | --- | --- |
| Empezar | Abrir y escribir. Sin instalación | Necesita [Docker](https://www.docker.com/) y un primer build que descarga algunos GB |
| Curva de aprendizaje | Baja para texto simple | Media. Los comandos de uso diario caben en una página |
| Formato ABNT | Aplicas estilos sin equivocarte | Ya hecho y verificado contra la norma |
| Consistencia | Buena solo si usas estilos; cualquier ajuste manual se escapa | Total: el formato nunca se edita a mano |
| Índice, listas, numeración | Campos automáticos, pero se rompen con estilos mal aplicados | Siempre automáticos y correctos tras cada build |
| Referencias y citas | Gestor de fuentes de Word, estilo ABNT limitado | [BibTeX](https://ctan.org/pkg/bibtex) con estilo ABNT; una entrada sirve a muchos trabajos |
| Ecuaciones | Editor propio, aceptable | Referencia mundial en calidad y control |
| Figuras y tablas | Arrastrar y soltar, rápido | Código; más lento para el primer diseño, reutilizable después |
| Documento grande | Lento e inestable con muchas imágenes y campos | Compila en segundos o minutos y no se corrompe |
| Versionado | Binario; comparar versiones es difícil | Texto plano; [Git](https://git-scm.com/) muestra cada cambio línea a línea |
| Colaboración | Excelentes comentarios y control de cambios | Buena con Git; la revisión por comentarios es menos amigable |
| Revisión del orientador | Todo orientador abre `.docx` | Entregas un PDF; los ajustes se vuelven comentarios o issues |
| Reproducibilidad | El resultado cambia con la versión de Word y las fuentes instaladas | El mismo código da el mismo PDF en cualquier lugar (Docker) |
| Automatización | Macros frágiles | Un pipeline compila y valida el PDF en cada tag |
| Costo | Licencia | Gratis |
| Riesgo de perder trabajo | Archivo corrupto, "final_v3_revisado.docx" | Historial completo en Git |

## Dónde gana Word

- **Primer borrador y revisión colaborativa.** Si tu orientador quiere editar el archivo con control de
  cambios, Word es la herramienta natural.
- **Documentos cortos y únicos.** Una carta, un informe de dos páginas: LaTeX no compensa.
- **Computadores bloqueados.** Word ya está ahí. Aun así hay salida: el pipeline de [GitHub](https://github.com/) compila sin
  instalar nada.
- **Diseño libre.** Pósters y folletos son más fáciles en Word.

Por eso el repositorio también trae [modelos de Word](../../../templates/) con estilos y campos
automáticos, para quien deba entregar en ese formato.

## Dónde gana LaTeX

- **Las reglas ABNT son tu mayor riesgo.** Márgenes de 3 cm y 2 cm, interlineado 1,5, tamaño 12,
  numeración de página solo desde la introducción, títulos de capítulo en mayúsculas, leyenda arriba y
  fuente abajo. En Word cada una es una oportunidad de error; aquí vienen resueltas y
  [probadas sobre el PDF](16-tests-and-releases.md).
- **Cambiar de opinión es barato.** El orientador pide otro espaciado, cambias de curso, la norma
  cambia: editas un archivo, no cincuenta páginas.
- **Referencias sin retrabajo.** Citas con una clave; la lista final, el orden y la puntuación salen
  solos. Borras una cita y la referencia sale de la lista.
- **Nada se rompe en el camino.** Ninguna imagen salta, ninguna numeración se desalinea el día antes de
  entregar.
- **Historial.** Cada versión queda guardada. Si un cambio rompió algo, vuelves con un comando.
- **Automatización.** Un tag de Git compila el PDF, ejecuta las pruebas de conformidad y publica la
  release comprimida, sin que nadie abra un programa.
- **Habilidades que quedan.** Quien aprende LaTeX y Git para la tesis usa ambos en la maestría, en
  artículos y en ingeniería de software.

## Los costos reales de LaTeX (sin esconder nada)

1. **La primera semana es más lenta.** Se te olvidará una `}` y leerás un mensaje de error extraño. El
   [tutorial](02-tutorial.md) lista los tropiezos comunes.
2. **Tu orientador puede no aceptar LaTeX.** Pregunta primero. Si exige Word, usa el
   [modelo de Word](../../../templates/).
3. **Las figuras complejas necesitan preparación.** Flujo: generar la imagen (PDF o PNG) e incluirla.
   Los diagramas [Mermaid](https://mermaid.js.org/) y [BPMN](https://www.bpmn.org/) entran directamente.
4. **Los mensajes de error de LaTeX son duros.** El log de [`make`](https://www.gnu.org/software/make/) indica el archivo y la línea; los
   [recursos de aprendizaje](13-learning-resources.md) ayudan.

## Decidir en un minuto

- El orientador acepta PDF y pasarás meses con el texto: **usa LaTeX**.
- El orientador exige `.docx` para comentar: **escribe en Word usando el modelo, con estilos**.
- ¿Dudas? Ejecuta `make thesis:build:main` una vez ([primeros pasos](01-getting-started.md)). Si sale el PDF y
  puedes cambiar el título y volver a compilar, LaTeX te sirve.
