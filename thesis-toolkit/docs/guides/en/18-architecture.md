# Architecture: principles (SOLID, DRY and Clean Architecture)

The principles behind the repository layout and how to decide a new change. The folder tree is in [structure](03-structure.md). Back to the
[index](README.md). Portuguese original (full detail): [`../pt/18-architecture.md`](../pt/18-architecture.md).

## 1. Principles applied

| Principle | In the repository | How it is checked |
| --- | --- | --- |
| **S** Single responsibility | one component per file; one module per use case in the tools | review |
| **O** Open for extension | a new institution is a folder in `thesis-toolkit/templates/`; `thesis/main.tex` and `abnt/generic` do not change | `test_template_mains.py` |
| **L** Liskov substitution | any template can replace `abnt/generic`; the contract is the hooks and the PDF tests | the PDF of the `main.tex` template is built and validated; the static tests check the others |
| **I** Interface segregation | a template implements only the hooks it needs | hooks have defaults in `thesis-toolkit/latex/template.tex` |
| **D** Dependency inversion | `thesis/main.tex` depends on hooks, use cases depend on `run_tool`, not on `docker` | `ports/runner.py` |
| **DRY** | `thesis-toolkit/tools/scripts/tools.env`, `template.meta`, `thesis-toolkit/tools/scripts/help/*.txt`; the rules table of guide 16 is **generated** from test docstrings (`make thesis:docs:rules`); [Python](https://www.python.org/) and shell are **proven equivalent** by `test_parity.py` | the tests named |

Clean Architecture, translated: **entities** are the work, its parts and the norm
(`thesis-toolkit/latex/components/`, `thesis-toolkit/latex/`, `thesis-toolkit/templates/`); **use cases** are what the author does, in
`thesis-toolkit/tools/scripts/python/devtools/use_cases/` and `thesis-toolkit/tools/scripts/shell/lib/use_cases/`; the **port** is
`ports/runner.py` (`run_tool`); **adapters** are `cli`, `menu`, `docker`, `native` and `bpmn_render`;
**frameworks** are [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), [Docker](https://www.docker.com/) and [pytest](https://docs.pytest.org/). The inner layer does not know the outer.

## 2. Deciding a new change

1. **Does the norm or the institution require it?** Institution: its template
   (`thesis-toolkit/templates/<name>/`). ABNT: the `abnt/generic` template.
2. **Does more than one institution need it?** Move it up to `abnt/generic` or to `latex/components/`.
3. **Is there a test that proves it?** Without a conformity test, the rule is opinion.
