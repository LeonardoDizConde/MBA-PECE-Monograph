# Recursos de aprendizaje

Dónde aprender LaTeX y Git, encontrar la documentación de paquetes y leer las reglas que implementan las
plantillas. Volver al [índice](README.md).

## Aprender LaTeX

| Recurso | Idioma | Sirve para |
| --- | --- | --- |
| [Learn LaTeX in 30 minutes (Overleaf)](https://www.overleaf.com/learn/latex/Learn_LaTeX_in_30_minutes) | EN | El primer contacto más rápido |
| [Documentación de Overleaf](https://es.overleaf.com/learn) | ES, EN | Artículos por tarea: listas, tablas, bibliografías, fuentes |
| [LaTeX Wikibook](https://en.wikibooks.org/wiki/LaTeX) | EN | Referencia por tema |
| [Documentación del proyecto LaTeX](https://www.latex-project.org/help/documentation/) | EN | Manuales oficiales |
| [TeX Stack Exchange](https://tex.stackexchange.com/) | EN | Respuestas con buscador; busca el mensaje de error exacto |
| [Uma (não tão) pequena introdução ao LaTeX](https://ctan.org/pkg/lshort-portuguese-br) | PT-BR | Introducción completa y gratuita (*lshort*) |

## Aprender Git

[Pro Git](https://git-scm.com/book/es/v2) (libro gratuito, en español) y
[GitHub Skills](https://skills.github.com/) (cursos prácticos cortos). Git guarda el historial de tu
trabajo y es la base de las releases de este repositorio.

## ABNT y directrices brasileñas

[abnTeX2](https://www.abntex.net.br/) (la clase sobre la que se construye la plantilla),
[wiki de abnTeX2](https://github.com/abntex/abntex2/wiki), [abntex2 en CTAN](https://ctan.org/pkg/abntex2),
las [Directrices de la USP, 5.ª ed.](https://doi.org/10.11606/9786598386221) (hay una copia en
[`../reference/guidelines-usp-5th-ed.pdf`](../../reference/guidelines-usp-5th-ed.pdf); cada regla está
listada en [`../reference/guidelines-requirements.md`](../../reference/guidelines-requirements.md), en
portugués) y [VocabUSP](https://vocabusp.abcd.usp.br/vocab/) para palabras clave.

## Herramientas alrededor

[Docker](https://docs.docker.com/get-docker/), [Python](https://www.python.org/downloads/),
[ruff](https://docs.astral.sh/ruff/), [pytest](https://docs.pytest.org/),
[PyMuPDF](https://pymupdf.readthedocs.io/), [GitHub Actions](https://docs.github.com/actions),
[Mermaid](https://mermaid.js.org/), [Camunda Modeler](https://camunda.com/download/modeler/),
[bpmn.io](https://bpmn.io/). `texdoc <paquete>` abre el manual de un paquete dentro del contenedor
(`make thesis:shell`).
