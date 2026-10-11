# Uso de IA generativa en el trabajo

La **sección 1.5 de la introducción** ("Uso de Inteligência Artificial (IA) Generativa", uso de IA
generativa) existe para que declares con claridad si usaste herramientas de IA y cómo. Va antes de la
sección "Estructura del trabajo", que pasa a ser la 1.6. Está en ambos formatos: [LaTeX](https://www.latex-project.org/)
(`thesis/content/chapters/01-introduction/Introduction.tex`) y los [modelos de Word](../../../templates/).
Volver al [índice](README.md).

## Por qué declarar

- **Transparencia.** El orientador y la banca evalúan tu trabajo; necesitan saber qué fue tuyo y qué vino
  de una herramienta.
- **Responsabilidad.** El texto, las citas y los resultados siguen siendo tuyos. Una herramienta puede
  equivocarse con mucha seguridad, incluso inventando referencias.
- **La regla de tu institución.** Los cursos fijan límites. Pregunta a tu orientador y lee el reglamento
  del programa; esta sección es donde registras lo acordado.

## Qué escribir

Si **no** usaste IA, una frase basta. Si la usaste, responde brevemente:

| Pregunta | Ejemplo |
| --- | --- |
| ¿Qué herramienta y versión? | "Claude Sonnet 5.5, octubre de 2026" |
| ¿Para qué? | revisión ortográfica, traducción del resumen, sugerencias de estructura, generación o revisión de código, formato LaTeX |
| ¿En qué partes? | "Resumen; scripts del Capítulo 3" |
| ¿Qué revisaste? | "Todo el texto generado fue releído y reescrito; todo el código fue ejecutado y probado" |
| ¿Qué datos se enviaron? | "Ningún dato personal o confidencial; solo fragmentos de mi propio texto" |
| ¿Dónde están los prompts? | "Apéndice B", si el orientador o la banca lo pidieron |

## Reglas prácticas

1. **No cites la IA como autora.** La autoría es de las personas. Declara el uso en esta sección.
2. **Verifica cada referencia en su fuente original.** Una referencia sugerida por IA puede no existir.
3. **No envíes datos confidenciales** (de empresa, pacientes, clientes) a herramientas externas sin
   autorización.
4. **Revisa y entiende** lo que entregas. Si no puedes defender un párrafo o un trozo de código ante la
   banca, no lo incluyas.
5. **Guarda los prompts importantes**, por si los piden. El apéndice es un buen lugar.

Los asistentes que ayudaron con LaTeX o código cuentan como uso y van en la declaración. El resultado debe
pasar las pruebas del repositorio (`make thesis:lint`, `make thesis:test:pdf`), que miden el PDF sin importar quién
escribió el código.
