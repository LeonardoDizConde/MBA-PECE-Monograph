# Documentación en español

Para estudiantes de intercambio e internacionales que escriben una tesis en una institución brasileña.
Las guías en portugués de [`../pt/`](../pt/) son la fuente de verdad; estas páginas son una
traducción fiel y un poco condensada. Versión en inglés: [`../en/`](../en/README.md). Volver al
[README principal](../../../../README.md).

## Contexto brasileño en dos minutos

- **ABNT** (Asociación Brasileña de Normas Técnicas) publica las normas que las tesis brasileñas deben
  seguir. Las que importan aquí: **NBR 14724** (trabajos académicos), **6023** (referencias), **6024**
  (numeración de secciones), **10520** (citas) y **6028** (resúmenes).
- Cada universidad o escuela añade sus propias reglas sobre la ABNT. Este repositorio llama
  **plantilla** (*template*) a cada conjunto (por ejemplo `poli-usp/pece/mba-software-engineering`,
  `pucsp/computer-science`).
- Una tesis brasileña tiene **elementos pretextuales** (portada, hoja de rostro, agradecimientos,
  resumen en portugués e inglés, listas, índice), **texto** (capítulos) y **elementos postextuales**
  (referencias, glosario, apéndices, anexos). Las palabras en portugués que verás: *capa* (portada),
  *folha de rosto* (hoja de rostro), *folha de aprovação* (hoja de aprobación), *resumo* (resumen),
  *sumário* (índice), *referências* (referencias), *apêndice/anexo* (apéndice/anexo).
- El texto normalmente se escribe en portugués, pero el título, el resumen y las palabras clave deben
  existir en **portugués e inglés**. Pregunta a tu orientador si puedes escribir el cuerpo en español o
  inglés.

## Por dónde empezar

- **¿Decidiendo entre [Word](https://www.microsoft.com/microsoft-365/word) y LaTeX?** [Por qué LaTeX](00-why-latex.md).
- **¿Evaluando el repositorio?** [Primeros pasos](01-getting-started.md), [Plantillas](04-templates.md),
  [Estructura](03-structure.md), [Build y CI](10-build-and-ci.md), [Pruebas y releases](16-tests-and-releases.md).
- **¿Listo para escribir?** [Tutorial](02-tutorial.md).
- **¿Quieres añadir tu universidad?** [Contribuir](contributing.md).

## Guías

| N.º | Quiero... | Leer |
| --- | --- | --- |
| 00 | Decidir entre Word y LaTeX | [por qué LaTeX](00-why-latex.md) |
| 01 | Instalar y generar mi primer PDF | [primeros pasos](01-getting-started.md) |
| 02 | Seguir todo el trabajo paso a paso | [tutorial](02-tutorial.md) |
| 03 | Saber qué archivo contiene cada parte | [estructura](03-structure.md) |
| 04 | Elegir o crear una plantilla de institución | [plantillas](04-templates.md) |
| 05 | Completar nombre, título, orientador, versión | [metadatos y `.env`](05-metadata-env.md) |
| 06 | Entender portada, hoja de rostro, resumen, listas | [pretextuales](06-front-matter.md) |
| 07 | Cambiar fuentes, márgenes, títulos, espaciado | [diseño y tipografía](07-layout-and-typography.md) |
| 08 | Insertar figuras, tablas, diagramas | [componentes](08-components.md) |
| 09 | Citar y listar referencias | [citas y referencias](09-citations-and-references.md) |
| 10 | Ejecutar comandos, lints, atajos, pipelines | [build y CI](10-build-and-ci.md) |
| 11 | Escribir un documento no ABNT (propuesta, acta) | [documentos intermedios](11-intermediate-docs.md) |
| 12 | Exportarlo a PDF | [Markdown a PDF](12-markdown-pdf.md) |
| 13 | Aprender LaTeX y [Git](https://git-scm.com/) | [recursos de aprendizaje](13-learning-resources.md) |
| 14 | Entender los términos técnicos | [glosario](14-glossary.md) |
| 15 | Entender las decisiones y extender el repo | [arquitectura y extensión](15-architecture-and-extending.md) |
| 16 | Validar el PDF y publicar una release | [pruebas y releases](16-tests-and-releases.md) |
| 17 | Declarar el uso de IA generativa | [IA generativa](17-generative-ai.md) |
| 18 | Ver la organización del toolkit y la arquitectura | [arquitectura](18-architecture.md) |
| | Contribuir | [contribuir](contributing.md), [código de conducta](code-of-conduct.md) |

## Ayuda de comandos

```bash
make thesis:help:es     # comandos en español
make thesis:help:en     # comandos en inglés
```

## Plantillas de Word

Un modelo de Word por plantilla, con estilos reales y campos automáticos:
[`../../templates/`](../../../templates/).
