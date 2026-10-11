# Tutorial: da instalação ao PDF de entrega

Um passeio por todo o trabalho, na ordem em que você o faz. Cada passo aponta o guia com
os detalhes. Termos como *compilar* e *lint* estão no [glossário](14-glossary.md).
Voltar ao [índice](README.md).

## Cinco regras que evitam 90% dos problemas

1. **Você edita só três lugares:** o `.env` (seus dados), `thesis/content/` (seu texto) e, de
   vez em quando, o `thesis/main.tex` (template e elementos opcionais).
2. **Preferência não vai em `thesis-toolkit/latex/` nem em `thesis-toolkit/latex/components/`.** Se o curso quer algo diferente, isso é um
   template: veja [templates](04-templates.md).
3. **Opcional está comentado no `thesis/main.tex`:** dedicatória, epígrafe, listas, glossário,
   índice. Tire o `%` do `\input` para ligar.
4. **Compile sempre com [`make`](https://www.gnu.org/software/make/)** (ou os atalhos do [VS Code](https://code.visualstudio.com/)). Ele gera `thesis/.cache/env.tex`
   a partir do `.env` e roda o [BibTeX](https://ctan.org/pkg/bibtex) certo. Chamar `pdflatex` à mão pula as duas coisas.
5. **O texto é em português, em UTF-8.** Acentos funcionam em qualquer lugar, inclusive
   no `.bib`.

## 1. Preparar

1. Faça um fork ou use o repositório como template. Instale [Docker](https://www.docker.com/) e, se quiser, Make
   ([primeiros passos](01-getting-started.md)).
2. `make thesis:setup T=<template>` (`abnt/generic`, `poli-usp/pece/mba-software-engineering`, `pucsp/computer-science`...;
   `make thesis:template` lista). Ele troca o `thesis/main.tex` pelo do template e cria o `.env`
   ([setup](04-templates.md#ponto-de-partida-make-setup)). Se preferir à mão: `make thesis:env` e a
   linha `\newcommand{\templatename}{...}` do `thesis/main.tex`, o único lugar que define o template.
3. Preencha o `.env` ([metadados](05-metadata-env.md)). O `TITLE` tem maiúscula só na primeira
   letra, nos nomes próprios e nos científicos.
4. `make thesis:build:main`. O PDF cai em `thesis/output/Monograph_<Autor>_<template>_<data-hora>.pdf`.

## 2. O ciclo diário

Edite `thesis/content/`, rode `make thesis:build:main`, abra o PDF mais novo de `thesis/output/`. A compilação repete
[LaTeX](https://www.latex-project.org/) e BibTeX até sumário e referências estabilizarem, então um `make` basta. Você não
precisa saber LaTeX para começar; os [materiais de estudo](13-learning-resources.md)
têm tutoriais curtos para quando precisar.

## 3. Elementos pré-textuais

| Elemento | Arquivo | O que fazer |
| --- | --- | --- |
| Capa, folha de rosto | geradas do `.env` | Nada. Confira no PDF. `VERSION="Corrigida"` após a defesa |
| Ficha catalográfica e autorização | `thesis/content/front-matter/CatalogCard.tex` | Troque o placeholder pela ficha da biblioteca |
| Folha de aprovação | `ApprovalSheet.tex` | Nada. Nomes e data ficam em branco até a defesa |
| Dedicatória, epígrafe | `Dedication.tex`, `Epigraph.tex` | Opcionais; tire o comentário no `thesis/main.tex`. Não levam título |
| Agradecimentos | `Acknowledgements.tex` | Obrigatório citar CAPES ou FAPESP se financiaram |
| Resumo, Abstract | `AbstractPortuguese.tex`, `AbstractEnglish.tex` | Um parágrafo, 150 a 500 palavras, `\palavraschave{um, dois, três}` |
| Listas | `thesis/main.tex` | Ligue as que têm 5 ou mais itens; edite a de siglas |

Mais em [elementos pré-textuais](06-front-matter.md).

## 4. Capítulos

Ficam em `thesis/content/chapters/01-introduction` até `05-final-considerations`, a estrutura do
*Modelo* do curso. O conteúdo é LaTeX comum:

```latex
\section{Motivações}
\subsection{Contexto}
```

Numeração, sumário e estilo dos títulos são automáticos. Para um capítulo novo, crie
`thesis/content/chapters/NN-nome/Nome.tex` começando por `\chapter{Título}` e adicione o
`\input` no `thesis/main.tex`. Toda seção precisa de texto próprio, não só as subseções
(Diretrizes 2.3).

**Seção 1.5, uso de IA generativa.** A introdução tem uma seção obrigatória neste
modelo: "Uso de Inteligência Artificial (IA) Generativa". Declare se usou ferramentas de
IA e como, ou diga que não usou. Veja o guia [uso de IA](17-generative-ai.md).

## 5. Figuras, tabelas e quadros

Imagens ficam em `thesis/assets/`. Os ambientes cuidam de título, rótulo e fonte:

```latex
\begin{figura}{arch}{Arquitetura proposta}{O autor (2026).}
    \includegraphics[width=0.8\textwidth]{thesis/assets/architecture.png}
\end{figura}

Como mostra a Figura~\ref{fig:arch}, ...
```

- Os rótulos ganham prefixo: `fig:`, `tab:`, `qua:`, `alg:`.
- **Termine a fonte com ponto.** Sai como `Fonte: O autor (2026).`
- Tabela usa `tabela`, com os mesmos argumentos. No `abnt/generic` não há traços verticais; no
  template do curso a grade é automática (não digite `|`).
- Diagramas: `\figuramermaid` e `\figurabpmn`. Tabelas longas, algoritmos, notas e
  legenda explicativa: [componentes](08-components.md) e `thesis-toolkit/docs/examples/`.

## 6. Citações e referências

Adicione entradas em `thesis/content/ref.bib` (BibTeX clássico, UTF-8) e cite:

```latex
Segundo \citeonline{silva2020}, ...      % Silva (2020)
... como mostrado \cite{silva2020}.      % (Silva, 2020) ou (SILVA, 2020), conforme o template
\cite[p.~12]{silva2020}                  % citação direta: a página é obrigatória
```

- Apague as três entradas de demonstração no topo do `ref.bib`. **Mantenha**
  `thesis/content/abnt-options.bib`.
- Autor institucional: maiúsculas e chaves duplas, `author = {{ASSOCIAÇÃO ...}}`.
- `make thesis:lint:bib` valida o arquivo.

Mais em [citações e referências](09-citations-and-references.md).

## 7. Rascunho

`\pendencia{texto}` cria uma nota destacada na página. Antes de entregar, troque o
`todonotes` para `[disable]` em `thesis-toolkit/latex/packages.tex`
([componentes](08-components.md#notas-de-rascunho)).

## 8. Antes de entregar

1. Nenhum `[PLACEHOLDER]` sobrou no `.env` nem em `thesis/content/`.
2. `make thesis:lint` passa.
3. `make thesis:test:pdf` passa ([testes](16-tests-and-releases.md)).
4. A ficha catalográfica está no lugar e `VERSION` está certa.
5. Se a Unidade for rígida, releia o PDF contra os
   [requisitos das Diretrizes](../../reference/guidelines-requirements.md).
6. Entregue só o PDF. `thesis-toolkit/docs/` e `thesis-toolkit/docs/examples/` ficam de fora.

## 9. Publicar uma versão

Quando o PDF estiver pronto, crie uma tag e deixe a pipeline empacotar:

```bash
git tag v1.0.0 && git push origin v1.0.0
```

A release sai com o PDF, o código-fonte compactado e os testes já rodados
([testes e releases](16-tests-and-releases.md)).

## Problemas comuns

| Sintoma | Causa e solução |
| --- | --- |
| "`thesis/.cache/env.tex` nao encontrado" | Você rodou `pdflatex` ou `latexmk` direto. Use `make` |
| "`.env` não encontrado" ou valor faltando | Rode `make thesis:env`. Toda chave obrigatória precisa de valor |
| A compilação falha e o `thesis/.cache/` fica | Abra `thesis/.cache/main.log` e procure a primeira linha que começa com `!`. `make thesis:clean:all` zera |
| Trocar o template não muda nada | Só vale no `\newcommand{\templatename}{...}` do `thesis/main.tex`; `.env` e variáveis de ambiente não o definem |
| Páginas em branco no PDF | O `abnt/generic` é frente e verso como tese impressa; o do curso é só frente |
| `(?)` ou `??` em uma citação | Em geral é a primeira passada; o `make` repete. Se persistir, a chave não está no `ref.bib` |
| Acentos estranhos nas referências | O `.bib` precisa ser UTF-8. A compilação usa `bibtexu`, que entende acentos |
| Rascunhos pessoais no `git status` | Guarde em `thesis/.local/`, ignorada pelo [Git](https://git-scm.com/) |
| Quero mudar o visual do template do curso | Edite `thesis-toolkit/templates/poli-usp/pece/mba-software-engineering/tex/template.tex`: um bloco por regra, todos comentados |
