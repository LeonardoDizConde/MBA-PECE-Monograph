# Templates

Uma base (ABNT) e uma camada fina por instituição. Este repositório é um **hub**: cada
escola ou universidade entra com o seu template, e você é bem-vindo para acrescentar o da sua
([como contribuir](../../../../.github/CONTRIBUTING.md)). Voltar ao [índice](README.md).

## Templates disponíveis

`make thesis:template` lista os templates com instituição, curso e descrição (vêm dos arquivos `.meta`).

| Template | Instituição e curso | Modelo Word |
| --- | --- | --- |
| `abnt/generic` | qualquer instituição (a base) | [`model.docx`](../../../templates/abnt/generic/word/model.docx) |
| `poli-usp/pece/mba-software-engineering` | USP, Escola Politécnica, PECE, MBA em Engenharia de Software | [`model.docx`](../../../templates/poli-usp/pece/mba-software-engineering/word/model.docx) |
| `pucsp/computer-science` | PUC-SP, Faculdade de Ciências Exatas e Tecnologia, TCC de Ciência da Computação | [`model.docx`](../../../templates/pucsp/computer-science/word/model.docx) |

O **nome** de um template é o caminho da pasta do curso dentro de `thesis-toolkit/templates/`:

```text
<instituição principal>/<sub-instituição, se existir>/<curso>/<tipo do arquivo>/
  ex.: poli-usp/pece/mba-software-engineering/tex/template.tex
```

Tudo em minúsculas, com hífens, e a pasta do curso se divide por **tipo de arquivo**:
`tex/` (`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) e `word/` (`model.docx`, o modelo em Word). O nome entra no `\templatename`, no `make thesis:setup T=...` e
no nome do PDF (as barras viram hífens).

## Como escolher

A escolha acontece **só no `thesis/main.tex`**, nesta linha:

```latex
\newcommand{\templatename}{poli-usp/pece/mba-software-engineering}   % ou: abnt/generic
```

Não existe `.env`, variável de ambiente nem opção da pipeline que troque o template. O
que está no `thesis/main.tex` vale em qualquer máquina e no [GitHub](https://github.com/). Isso evita o caso clássico
de gerar um PDF local com um template e a pipeline gerar outro.

- `make thesis:template` lista os templates e marca o em uso (só lista).
- As ferramentas de `thesis-toolkit/tools/scripts/` leem essa mesma linha para nomear o PDF.
- Sem a linha (documento avulso), vale `abnt/generic`.

O `thesis-toolkit/latex/template.tex` carrega `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/tex/template.tex` antes do `\documentclass`,
porque o template define opções da classe.

## Ponto de partida: `make thesis:setup`

Cada template tem em `thesis-toolkit/templates/<nome>/tex/` um **main de exemplo** (`main.tex`, igual ao
`thesis/main.tex` com a linha `\templatename` apontando para ele) e um **`.env` de partida**
(`starter.env`, com universidade, faculdade, programa, área e cidade já preenchidos).

```bash
make thesis:setup                       # sem T=: menu para escolher com ↑ ↓ e Enter
make thesis:setup T=pucsp/computer-science    # ou: sh thesis-toolkit/tools/scripts/dev setup pucsp/computer-science
```

- **Sem `T=`, abre um menu**: ↑ ↓ (ou `j`/`k`, ou o número) escolhem, Enter confirma, `q` cancela.
  Sem terminal interativo (pipeline, redirecionamento), só lista os templates.
- **Sobrescreve o `thesis/main.tex`** com o do template. Se o seu era diferente, a cópia fica em
  `thesis/.local/backup/<AAAAMMDDHHMM>/main.tex` (ano, mês, dia, hora e minuto; o [Git](https://git-scm.com/) ignora).
- **Troca o tema** (`thesis/theme.css`, usado pelo `.vscode/settings.json` nos documentos em
  Markdown para PDF) pelo `css/theme.css` do template; o anterior vai para o mesmo backup.
- **Troca o tema** (`thesis/theme.css`, usado pelo `.vscode/settings.json` nos documentos em
  Markdown para PDF) pelo `css/theme.css` do template; o anterior vai para o mesmo backup.
- **Cria o `.env`** a partir do `.env` do template. Se o `.env` já existe, ele é mantido: tem os
  seus dados. Para recomeçar, apague-o e rode de novo.
- Funciona igual em [Python](https://www.python.org/) e em shell. Não compila nada; o próximo passo é `make thesis:build:main`.

### Voltar atrás: `make thesis:restore`

```bash
make thesis:restore                     # sem B=: menu com os backups, ↑ ↓ e Enter
make thesis:restore B=202610062251      # ou: sh thesis-toolkit/tools/scripts/dev restore 202610062251
```

Cada linha do menu mostra o id, a data legível e o template daquele `thesis/main.tex`. O `restore`
também guarda o `thesis/main.tex` de antes em um backup novo, então restaurar nunca perde nada (dá para
ir e voltar). Se o `thesis/main.tex` atual já for igual ao backup, não faz nada. Dois backups no mesmo
minuto ganham um sufixo (`202610062251-2`). Backups só guardam o `thesis/main.tex`; o `.env` nunca é
tocado pelo `setup` nem pelo `restore`.

Os mains de exemplo só diferem do `thesis/main.tex` na linha do template; um teste
(`thesis-toolkit/tests/test_template_mains.py`) garante isso. Ao mudar o `thesis/main.tex`, copie a mudança
para `thesis-toolkit/templates/**/tex/main.tex`.

## `abnt/generic`: a base

Arquivo `thesis-toolkit/templates/abnt/generic/tex/template.tex`. Implementa a ABNT (NBR 14724, 6023, 6024, 10520 e 6028) usando
como referência detalhada as *Diretrizes para Apresentação de Dissertações e Teses da USP*, 5ª
edição (2024), que enumeram cada regra. Os demais templates herdam dele:

- layout de impressão (`twoside`, `openright`), logo com versos em branco;
- capítulos em caixa alta e palavras-chave separadas por ponto;
- resumo precedido da referência do documento;
- folha de rosto com versão e área de concentração;
- títulos sem numeração centralizados e links pretos;
- tabelas com `booktabs` e alíneas `a)`;
- citações autor-data em caixa mista, `(Silva, 2020)`;
- nota de rodapé citando a NBR 6023 no título das Referências.

## `poli-usp/pece/mba-software-engineering`: a camada do curso

Arquivo `thesis-toolkit/templates/poli-usp/pece/mba-software-engineering/tex/template.tex`. Carrega o `abnt/generic` e muda só o
que o *Modelo* do orientador e a maioria das monografias anteriores fazem diferente:

| Ajuste | Diretrizes | Prática do curso |
| --- | --- | --- |
| Páginas | frente e verso, versos em branco | `oneside` e `openany`, sem páginas em branco |
| Número do capítulo | `1 INTRODUÇÃO` | `1. INTRODUÇÃO` (o Modelo também), inclusive no sumário |
| Número de página | 10 a 11 pt | 12 pt (o Modelo também) |
| Parágrafos | não especificado | recuo de 1,3 cm, sem linha em branco entre parágrafos (o do `abnt/generic`) |
| Tabelas | sem traços verticais | grade completa |
| Listas | alíneas `a)` | marcadores |
| Palavras-chave | separadas por ponto | separadas por vírgula (o Modelo) |
| Citações | `(Silva, 2020)` | `(SILVA, 2020)` |
| Resumo | começa com a referência | sem referência |
| Natureza do trabalho | tipo, objetivo, instituição, área | texto do *Modelo*: "Monografia apresentada ao PECE ... como parte dos requisitos para a conclusão do curso de ..." |

O [modelos em Word](../../../templates/) segue as mesmas escolhas, para os
dois ficarem em sincronia.

Cada bloco do `\templatesetup` cita a sua evidência e é independente: comente um para
reverter só aquele item.

### Tabelas com grade sem digitar `|`

`\gridtables` (em `thesis-toolkit/latex/components/illustrations/grid.tex`, ligado pelo template do curso) põe um
traço vertical antes de cada coluna e um no fim: `{lcp{3cm}}` vira `{|l|c|p{3cm}|}`. Um
`|` digitado por você é descartado para não duplicar. `\toprule`, `\midrule` e
`\bottomrule` viram `\hline`. O `array` matemático não muda e o argumento de `*{n}{spec}`
passa sem traços.

Isso é um componente de tabela, não um template: o template só decide chamar
`\gridtables`. (Redefinir tipos de coluna com `\newcolumntype{l}{|l}` não funciona,
porque o `array` reescreve a letra para sempre e o TeX trava. A definição intercepta
`\@tabarray`.)

## `pucsp/computer-science`: TCC da PUC-SP

Arquivo `thesis-toolkit/templates/pucsp/computer-science/tex/template.tex`. Carrega o `abnt/generic` e muda o que o modelo da
faculdade faz diferente. A origem das escolhas é o TCC antigo em [LaTeX](https://www.latex-project.org/) do curso e o modelo
"Modelo TCC PUCSP (Computação)" do [Overleaf](https://www.overleaf.com/) (classe `abntpuc`, autor João Fouyer, CC BY 4.0).

| Ajuste | `abnt/generic` | `pucsp/computer-science` |
| --- | --- | --- |
| Páginas | frente e verso | `oneside`, `openany` (só frente) |
| Fonte | Helvetica | Times (`mathptmx`) |
| Capa | a do abntex2 | universidade, faculdade e curso no alto, título em negrito e caixa alta, autores à direita, cidade e ano |
| Folha de rosto | a de `thesis-toolkit/latex/components/front-matter/front-page.tex` | autores, título, natureza do trabalho na metade direita, orientador |
| Ficha catalográfica | sim | **não** (`\tplcatalogfalse`) |
| Folha de aprovação | sim | **não** (`\tplapprovalfalse`) |
| Resumo | com a referência do documento | sem a referência |
| Palavras-chave | separadas por ponto | separadas por vírgula |
| Citações | `(Silva, 2020)` | `(SILVA, 2020)` |
| Natureza do trabalho | Monografia apresentada à... | "Trabalho de Conclusão de Curso, sob a orientação do(a)..." |

Dados que variam por trabalho vêm do `.env`: `UNIVERSITY` ("Pontifícia Universidade Católica de
São Paulo"), `SCHOOL` ("Faculdade de Ciências Exatas e Tecnologia"), `PROGRAM` ("Bacharelado em
Ciência da Computação") e `ADVISOR` ("Professor Dr. Nome do Orientador"). Vários autores: escreva
os nomes separados por vírgula em `AUTHOR`. As legendas ficam **acima** da figura e da tabela,
como a ABNT manda (o TCC antigo as punha abaixo). Os testes do PDF dispensam a folha de aprovação
para este template (`OMITS` no `.meta`).

## Ganchos disponíveis para um template

| Gancho | Para quê |
| --- | --- |
| `\templateclassoptions` | opções da classe (`oneside`, `openany`, `chapter=TITLE`) |
| `\templatecitestyle` | caixa do sobrenome na citação |
| `\templatekeywords` | palavras-chave dos metadados do PDF |
| `\templatework` | tipo do trabalho (`Monografia`, `Trabalho de Conclusão de Curso`) |
| `\templatepreamble` | natureza do trabalho na folha de rosto |
| `\templatecover`, `\templatetitlepage` | capa e folha de rosto próprias |
| `\iftplcatalog`, `\iftplapproval` | liga ou desliga a ficha catalográfica e a aprovação |
| `\templatesetup` | fonte, espaçamento, listas, tabelas |

## Criar o seu template

1. Copie a pasta `thesis-toolkit/templates/pucsp/computer-science/` (simples) ou `thesis-toolkit/templates/poli-usp/pece/mba-software-engineering/`
   (completo) para `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/` (a sub-instituição só se existir)
   e renomeie o que precisar; cada tipo de arquivo fica na sua subpasta (`tex/`, `env/`, `meta/`, `css/`, `word/`).
2. Mantenha `\input{thesis-toolkit/templates/abnt/generic/tex/template}` no topo se quiser herdar dele.
3. Defina as macros de todo template:
   - `\templateclassoptions`: opções extras da classe `abntex2`, separadas por vírgula
     (por exemplo `oneside,openany,chapter=TITLE`);
   - `\templatesetup`: roda no `thesis/main.tex` depois de todos os `thesis-toolkit/latex/*.tex`, então pode
     sobrescrevê-los;
   - `\templatecitestyle` (opcional): `abnt-cite-style=Mixed` dá `(Silva, 2020)`;
     `abnt-cite-style=AUTHORYEAR` dá `(SILVA, 2020)`.
4. Troque o `\templatename` no `thesis/main.tex` pelo nome do arquivo e compile.
5. Crie `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/tex/main.tex` (cópia do `thesis/main.tex` com o seu `\templatename`) e
   `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/env/starter.env` (campos da instituição), para o `make thesis:setup T=<nome>` funcionar.
6. Crie o tema de cores em `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/css/theme.css`
   (copie um existente e ajuste as sete variáveis): é o que o `make thesis:setup` copia para
   `thesis/theme.css`.
7. Faça o modelo Word em `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/word/model.docx` e abra um pull request
   ([como contribuir](../../../../.github/CONTRIBUTING.md)).

## O esqueleto dos capítulos

Em `thesis/content/chapters/` fica o esqueleto do *Modelo* (Introdução, Revisão Bibliográfica,
Desenvolvimento, Análise de Resultados, Considerações Finais, cada um terminando em
"Considerações do Capítulo"), igual para todo template. Edite, renomeie ou apague à
vontade. A introdução inclui a seção
[1.5, uso de IA generativa](17-generative-ai.md).

O PDF de saída leva o template no nome:
`Monograph_<Autor>_<template>_<data-hora>.pdf`.
