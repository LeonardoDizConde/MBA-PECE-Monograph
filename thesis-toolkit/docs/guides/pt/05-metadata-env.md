# Metadados (`.env`)

Autor, ano, título, universidade, escola, programa, orientador, área, cidade e versão
aparecem em vários lugares do documento. Em vez de digitá-los em cada um, você os escreve
uma vez no `thesis/.env`. Eles alimentam o documento e o nome do PDF. Voltar ao
[índice](README.md).

```bash
make thesis:env   # copia o .env.example para .env; nunca sobrescreve um existente
```

O `.env` fica fora do [Git](https://git-scm.com/) (cada pessoa tem o seu). É um arquivo simples, uma linha
`CHAVE="valor"` por campo.

| Chave | Obrigatória | Observações |
| --- | --- | --- |
| `AUTHOR`, `YEAR`, `TITLE`, `UNIVERSITY`, `SCHOOL`, `PROGRAM`, `ADVISOR`, `AREA`, `LOCAL` | sim | `TITLE` só com a primeira letra em maiúscula |
| `VERSION` | não (`Original`) | `Original` ou `Corrigida`; sai como "Versão ..." na folha de rosto ([pré-textuais](06-front-matter.md)) |

O **template não está aqui**. Ele se define só no `thesis/main.tex` ([templates](04-templates.md)).

O topo do [`.env.example`](../../../../thesis/.env.example) explica as aspas. O arquivo **não é
executado como shell**: as ferramentas de `thesis-toolkit/tools/scripts/` apenas o leem. Dentro de aspas
duplas, escreva `\\`, `\"`, `\$` e `` \` `` para barra, aspas, cifrão e crase.

## Variáveis de ambiente (pipeline)

Toda chave também pode vir de uma variável de ambiente com o mesmo nome, e ela vence o
`.env`. É assim que a [pipeline do GitHub](10-build-and-ci.md#pipeline-do-github) recebe
os dados: como `env:` do job, sem `.env`. Valor vazio é ignorado. Prioridade, da menor
para a maior:

1. o padrão da chave opcional (`VERSION`);
2. o `.env` (na pipeline, se ele não existir, o `.env.example`);
3. as variáveis de ambiente.

Para um teste rápido sem mexer no arquivo: `VERSION=Corrigida make`.

## O que acontece na compilação

Todo alvo que precisa dos dados ([`make`](https://www.gnu.org/software/make/), `make thesis:lint:tex`) antes roda as ferramentas de
`thesis-toolkit/tools/scripts/` ([Python](https://www.python.org/) ou shell), que leem as três camadas acima e gravam em `thesis/.cache/`
(fora do Git):

- `env.tex`, com `\newcommand{\envAuthor}{...}` e os demais, já com escape de [LaTeX](https://www.latex-project.org/). O
  `thesis-toolkit/latex/env.tex` o inclui e o `thesis/main.tex` carrega antes do template;
- o nome do autor sem espaços e sem acentos (`Maria da Silva` vira `Maria-Da-Silva`),
  usado no nome do PDF.

Se o `.env` não existe ou falta uma chave obrigatória, a ferramenta para com uma
mensagem clara. Se você chamar `pdflatex` ou `latexmk` direto, o `thesis-toolkit/latex/env.tex` mostra
um erro que manda voltar ao `make`.

Para gerar só o `env.tex`: `make thesis:env:tex` ou `sh thesis-toolkit/tools/scripts/dev env:tex`.

O `thesis-toolkit/latex/env.tex` não é estritamente necessário: ele só embrulha o `\input` com o erro
amigável. Fica separado para o `thesis/main.tex` e o `metadata.tex` ficarem enxutos.
