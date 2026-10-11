# Layout e tipografia

Onde ficam as escolhas visuais (`thesis-toolkit/latex/page-template.tex`) e por quê. Os números de
seção são os das Diretrizes da USP, 5ª edição. Voltar ao [índice](README.md).

## Página (2.2)

| Item | Valor |
| --- | --- |
| Papel | A4 |
| Cor do texto | preta (cores só em ilustrações; os links também são pretos) |
| Texto corrente | 12 pt |
| Citação longa, nota de rodapé, número de página, legenda, fonte | 10 a 11 pt |
| Margens (digital) | esquerda e superior 3 cm; direita e inferior 2 cm |
| Entrelinha | 1,5 no texto; simples em citação longa, nota, referências, legenda, fonte, ficha catalográfica e natureza do trabalho (2.2.1) |
| Número da página | canto superior direito, a partir da Introdução; as folhas contam desde a folha de rosto (2.2.2) |

As margens padrão do abntex2 já casam com as Diretrizes, então nada é sobrescrito. No
layout frente e verso, o número passa ao canto superior esquerdo no verso.

Estas regras são conferidas por testes no PDF pronto: veja
[testes e releases](16-tests-and-releases.md).

## Fonte

As Diretrizes não definem família. O template usa Helvetica (`\usepackage[scaled=1]{helvet}`
com `\familydefault` sem serifa), substituta livre e compatível do Arial, que 81% das
monografias anteriores usam. Para trocar, edite `thesis-toolkit/latex/packages.tex` (carregar a fonte)
e `thesis-toolkit/latex/page-template.tex` (`\familydefault`).

## Títulos

Seções primárias começam em página nova e a numeração é progressiva até o quinto nível;
o título fica à esquerda, depois do número (2.3). Os tamanhos foram reduzidos dos padrões
do abntex2 (cerca de 25, 17 e 14 pt) para a faixa de 12 a 14 pt do curso.

| Nível | Definição em `page-template.tex` |
| --- | --- |
| 1 Capítulo | `\large` (cerca de 14 pt), negrito, caixa alta |
| 1.1 Seção | `\normalsize`, negrito |
| 1.1.1 Subseção | negrito itálico |
| 1.1.1.1 Subsubseção | normal |
| 1.1.1.1.1 | itálico |

A hierarquia é visível em todos os níveis, como a 2.3 exige, e o sumário repete o mesmo
destaque, tudo em 12 pt (`\cft...font` no mesmo arquivo). As páginas "Apêndices" e
"Anexos" usam o estilo de capítulo.

O negrito vale só para o título impresso (`\chaptitlefont`, `\setsecheadstyle`...), e
não para `\ABNTEXchapterfont` e `\ABNTEXsectionfont`, porque estas também formatam o
nome do autor na capa e o sumário, que não podem ficar em negrito.

Dois ajustes herdados do memoir:

- `\afterchapskip` é fixo em 40 pt entre título e texto e não acompanha o título menor;
  foi fixado em 10 pt.
- `\cftlastnumwidth` (coluna do número no sumário) vem dimensionada para "1.1.1.1";
  foi reduzida para 2 em, suficiente para "10.10".

Títulos sem numeração (RESUMO, SUMÁRIO, AGRADECIMENTOS, REFERÊNCIAS, APÊNDICE) ficam
centralizados com o destaque das seções primárias (2.3), padrão do abntex2.

## Legendas (2.6 e 2.7)

O título vai acima da figura ou tabela, com rótulo e número separados do título por um
traço longo (`\captionsetup{labelsep=endash}`, `position=top`). A "Fonte:" e a "Legenda:"
opcional vão abaixo, em tamanho reduzido. A numeração é sequencial; as Diretrizes também
permitem numerar por capítulo. Os ambientes estão em [componentes](08-components.md).

## Parágrafos

Base: `\parindent` de 1,3 cm e `\parskip` de 0 (o recuo separa os parágrafos). O valor de
1,3 cm é o do modelo canônico do abntex2: a NBR 14724 e as Diretrizes não fixam o recuo
de primeira linha nem o espaço entre parágrafos, e 1,25 cm (a tabulação do Word) também
é comum. Todos os templates usam esse padrão.

## Número de página e título da capa

O número fica sozinho no cabeçalho, no canto superior direito (no verso, em `twoside`, no
esquerdo). O estilo do abntex2 também imprime o título do capítulo nas folhas de
continuação, o que as Diretrizes não pedem e invade a margem superior; o toolkit não o
imprime. O título da capa e o da folha de rosto saem em 14 pt, negrito, como nos modelos
em Word.

## Sobrescrever para um template

Não edite o `page-template.tex` por preferência de curso. Sobrescreva no
`\templatesetup` de um template ([templates](04-templates.md)).
