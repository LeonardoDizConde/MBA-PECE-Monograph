# Materiais de estudo

Onde aprender LaTeX, achar a documentação dos pacotes usados e ler as regras que o
template implementa. Voltar ao [índice](README.md).

## Aprender LaTeX

| Recurso | Idioma | Bom para |
| --- | --- | --- |
| [Learn LaTeX in 30 minutes (Overleaf)](https://www.overleaf.com/learn/latex/Learn_LaTeX_in_30_minutes) | EN | O contato mais rápido: estrutura, texto, matemática, figuras, tabelas |
| [Documentação do Overleaf](https://www.overleaf.com/learn) | EN | Artigos por tarefa: listas, tabelas, bibliografias, fontes, página |
| [Uma (não tão) pequena introdução ao LaTeX](https://ctan.org/pkg/lshort-portuguese-br) | PT-BR | Introdução completa e gratuita (*lshort*) |
| [LaTeX Wikibook](https://en.wikibooks.org/wiki/LaTeX) | EN | Consulta por assunto |
| [LaTeX Project: documentação](https://www.latex-project.org/help/documentation/) | EN | Manuais oficiais e *LaTeX2e for authors* |
| [TeX Stack Exchange](https://tex.stackexchange.com/) | EN | Respostas pesquisáveis; busque a mensagem de erro exata |

## Aprender Git

O Git guarda o histórico do seu trabalho e é a base das releases deste repositório.

| Recurso | Para quê |
| --- | --- |
| [Pro Git (PT-BR)](https://git-scm.com/book/pt-br/v2) | Livro gratuito e completo |
| [GitHub Skills](https://skills.github.com/) | Cursos curtos e práticos |

## ABNT e USP

| Recurso | O que é |
| --- | --- |
| [abnTeX2](https://www.abntex.net.br/) | Projeto da classe em que o template se baseia |
| [wiki do abnTeX2](https://github.com/abntex/abntex2/wiki) | Tutoriais e perguntas frequentes em português |
| [abntex2 no CTAN](https://ctan.org/pkg/abntex2) | Manuais da classe e do `abntex2cite` |
| [Diretrizes da USP, 5ª ed. (DOI)](https://doi.org/10.11606/9786598386221) | O documento oficial; cópia em [`../reference/guidelines-usp-5th-ed.pdf`](../../reference/guidelines-usp-5th-ed.pdf) |
| [Catalogação na publicação (Poli)](https://www.poli.usp.br/bibliotecas/servicos/catalogacao-na-publicacao) | Onde pedir a ficha catalográfica |
| [VocabUSP](https://vocabusp.abcd.usp.br/vocab/) | Vocabulário controlado para palavras-chave |

As regras das Diretrizes, uma a uma, estão em
[requisitos das Diretrizes](../../reference/guidelines-requirements.md).

## Pacotes usados

| Pacote | Para quê | Documentação |
| --- | --- | --- |
| `abntex2` e `abntex2cite` | Classe e citações autor-data | [CTAN](https://ctan.org/pkg/abntex2) |
| `memoir` | Base do abntex2 (títulos, sumário, páginas) | [CTAN](https://ctan.org/pkg/memoir) |
| `booktabs` | Tabelas sem traços verticais | [CTAN](https://ctan.org/pkg/booktabs) |
| `caption` e `float` | Legendas acima e posição fixa | [caption](https://ctan.org/pkg/caption) |
| `enumitem` | Alíneas | [CTAN](https://ctan.org/pkg/enumitem) |
| `algorithm2e` | Algoritmos e pseudocódigo | [CTAN](https://ctan.org/pkg/algorithm2e) |
| `todonotes` | Notas `\pendencia` | [CTAN](https://ctan.org/pkg/todonotes) |
| `etoolbox` | Laço das `\palavraschave` | [CTAN](https://www.ctan.org/pkg/etoolbox) |
| `chktex` | `make thesis:lint:tex` | [CTAN](https://www.ctan.org/pkg/chktex) |

`texdoc <pacote>` abre o manual local (no container: `make thesis:shell`, depois
`texdoc booktabs`). O [TeX Live](https://tug.org/texlive/) é a distribuição da imagem
[Docker](https://www.docker.com/).

## Ferramentas ao redor

| Ferramenta | Link |
| --- | --- |
| Docker | [docs.docker.com/get-docker](https://docs.docker.com/get-docker/) |
| [Python](https://www.python.org/) | [python.org/downloads](https://www.python.org/downloads/) |
| ruff (lint do Python) | [docs.astral.sh/ruff](https://docs.astral.sh/ruff/) |
| pytest e PyMuPDF (testes do PDF) | [pytest](https://docs.pytest.org/), [PyMuPDF](https://pymupdf.readthedocs.io/) |
| [GitHub Actions](https://docs.github.com/actions) | [docs.github.com/actions](https://docs.github.com/actions) |
| Markdown PDF ([VS Code](https://code.visualstudio.com/)) | [marketplace](https://marketplace.visualstudio.com/items?itemName=yzane.markdown-pdf) |
| [Mermaid](https://mermaid.js.org/) | [mermaid.js.org](https://mermaid.js.org/) |
| [BPMN](https://www.bpmn.org/): Camunda Modeler e bpmn.io | [camunda.com](https://camunda.com/download/modeler/), [bpmn.io](https://bpmn.io/) |
