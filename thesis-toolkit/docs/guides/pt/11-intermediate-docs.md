# Documentos intermediários (Markdown para PDF, sem ABNT)

A monografia é [LaTeX](https://www.latex-project.org/) ([`make`](https://www.gnu.org/software/make/)). O que a cerca (proposta, atas de reunião com o
orientador, esboços, relatórios de andamento) é *entrega intermediária* e **não** precisa
seguir a ABNT. Escreva em Markdown dentro de `thesis-toolkit/docs/` e exporte para PDF com a extensão
**Markdown PDF** do [VS Code](https://code.visualstudio.com/). O uso passo a passo está em
[Markdown PDF](12-markdown-pdf.md); esta página mostra onde cada coisa fica. Voltar ao
[índice](README.md).

Não coloque estes documentos em `thesis/content/` (aquilo é a monografia) nem aplique a
formatação ABNT neles.

## O que já está configurado (`.vscode/settings.json`)

| Configuração | Valor | Para quê |
| --- | --- | --- |
| `markdown-pdf.styles` | `thesis-toolkit/docs/templates/base.css` e `thesis/theme.css` (o tema da instituição) | layout da base, cores do tema |
| `displayHeaderFooter` | `true` | necessário para cabeçalho e rodapé |
| `headerTemplate` | nome do arquivo (esquerda), data de geração (direita) | diz qual documento e quando saiu; o título é o **nome do arquivo** |
| `footerTemplate` | "Entrega intermediária" e `página / total` | deixa claro que não é a monografia |
| `margin.*` | 1,8 cm em cima e embaixo, 2 cm nas laterais | espaço para cabeçalho e rodapé |
| `format` e `quality` | A4 e 100 | |

## Estilos e temas

- `thesis-toolkit/docs/templates/base.css`: o layout. Tipografia, títulos, tabelas, código,
  citações, caixas `.note` e `.warning`, `.page-break`. Só as cores são variáveis.
- **Um tema por instituição**, em `thesis-toolkit/templates/<...>/css/theme.css`:
  `abnt/generic` (cinza neutro), `poli-usp/pece/mba-software-engineering` (azul e dourado da
  Poli-USP) e `pucsp/computer-science` (azul e dourado do brasão da universidade).
- `thesis/theme.css`: o tema **em uso**. O `make thesis:setup T=<template>` copia para ele o
  `css/theme.css` do template escolhido (o anterior vai para o backup, junto do `main.tex`), e
  o `.vscode/settings.json` já aponta para esse arquivo. Edite `thesis/theme.css` para ajustar as
  cores sem mexer no toolkit.

Para criar um tema (ao criar um template, ou só o seu), copie um `theme.css` e defina as sete
variáveis (`--accent`, `--accent-strong`, `--highlight`, `--text`, `--muted-bg`, `--border`,
`--note-bg`).

## Esqueleto

`thesis-toolkit/docs/templates/proposal.md` é um esqueleto de proposta (informações gerais, título
preliminar, contexto, problema, objetivo, projeto com diagrama [Mermaid](https://mermaid.js.org/), fontes). Copie
para `thesis-toolkit/docs/proposal.md` e preencha. Documentos pessoais podem ficar em `thesis/.local/`, que o
[Git](https://git-scm.com/) ignora.

## Lint

`make thesis:lint:md` também confere estes arquivos (`thesis-toolkit/tools/config/markdownlint-cli2.jsonc`; linhas
longas e HTML embutido são permitidos). Veja [compilação e CI](10-build-and-ci.md).
