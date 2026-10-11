# Arquitectura: principios (SOLID, DRY y Clean Architecture)

Los principios detrás de la organización del repositorio y cómo decidir un cambio nuevo. El árbol de carpetas está en [estructura](03-structure.md). Volver al
[índice](README.md). Original en portugués (detalle completo): [`../pt/18-architecture.md`](../pt/18-architecture.md).

## 1. Principios aplicados

| Principio | En el repositorio | Cómo se verifica |
| --- | --- | --- |
| **S** Responsabilidad única | un componente por archivo; un módulo por caso de uso en las herramientas | revisión |
| **O** Abierto a extensión | una institución nueva es una carpeta en `thesis-toolkit/templates/`; `thesis/main.tex` y `abnt/generic` no cambian | `test_template_mains.py` |
| **L** Sustitución de Liskov | cualquier plantilla reemplaza a `abnt/generic`; el contrato son los hooks y las pruebas del PDF | el PDF de la plantilla de `main.tex` se compila y valida; las pruebas estáticas revisan las demás |
| **I** Segregación de interfaces | una plantilla implementa solo los hooks que necesita | los hooks tienen valor por defecto en `thesis-toolkit/latex/template.tex` |
| **D** Inversión de dependencias | `thesis/main.tex` depende de hooks, los casos de uso dependen de `run_tool`, no de `docker` | `ports/runner.py` |
| **DRY** | `thesis-toolkit/tools/scripts/tools.env`, `template.meta`, `thesis-toolkit/tools/scripts/help/*.txt`; la tabla de reglas de la guía 16 se **genera** desde las docstrings (`make thesis:docs:rules`); [Python](https://www.python.org/) y shell están **probados equivalentes** por `test_parity.py` | las pruebas indicadas |

Clean Architecture, traducida: las **entidades** son el trabajo, sus partes y la norma
(`thesis-toolkit/latex/components/`, `thesis-toolkit/latex/`, `thesis-toolkit/templates/`); los **casos de uso** son lo que hace el autor, en
`thesis-toolkit/tools/scripts/python/devtools/use_cases/` y `thesis-toolkit/tools/scripts/shell/lib/use_cases/`; la **puerta** es
`ports/runner.py` (`run_tool`); los **adaptadores** son `cli`, `menu`, `docker`, `native` y
`bpmn_render`; los **frameworks** son [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), [Docker](https://www.docker.com/) y [pytest](https://docs.pytest.org/). La capa interna no
conoce a la externa.

## 2. Cómo decidir un cambio nuevo

1. **¿Lo exige la norma o la institución?** Institución: su plantilla (`thesis-toolkit/templates/<nombre>/`).
   ABNT: la plantilla `abnt/generic`.
2. **¿Lo necesita más de una institución?** Súbelo a `abnt/generic` o a `latex/components/`.
3. **¿Hay una prueba que lo demuestre?** Sin prueba de conformidad, la regla es opinión.
