# Documentação

Tudo o que não é a monografia em si. Voltar ao [README principal](../../../../README.md).

## Índice

- [Por onde começar](#por-onde-começar)
- [Guias](#guias-guides)
- [Referência](#referência-reference)
- [Modelos](#modelos-templates)
- [Exemplos](#exemplos-examples)

## Por onde começar

Os guias são numerados para leitura em ordem. Termos técnicos estão no
[glossário (14)](14-glossary.md).

**Estou decidindo se uso LaTeX.** Leia [por que LaTeX (00)](00-why-latex.md): os
custos e os ganhos, sem esconder nada.

**Estou avaliando o repositório.** Leia só estes cinco:

1. [Primeiros passos (01)](01-getting-started.md): o que instalar e a primeira
   compilação.
2. [Templates (04)](04-templates.md): o que `abnt/generic` e `poli-usp/pece/mba-software-engineering`
   entregam e como criar o seu.
3. [Estrutura (03)](03-structure.md): onde fica cada parte.
4. [Compilação e CI (10)](10-build-and-ci.md): Make, ferramentas, lints, pipeline.
5. [Testes e releases (16)](16-tests-and-releases.md): como o PDF é validado e
   publicado.

**Vou escrever.** Siga o [tutorial (02)](02-tutorial.md).

## Guias (`guides/`)

| Nº | Quero... | Leia |
| --- | --- | --- |
| 00 | Decidir entre [Word](https://www.microsoft.com/microsoft-365/word) e LaTeX | [por que LaTeX](00-why-latex.md) |
| 01 | Instalar e gerar meu primeiro PDF | [primeiros passos](01-getting-started.md) |
| 02 | Seguir o trabalho todo e evitar armadilhas | [tutorial](02-tutorial.md) |
| 03 | Saber qual arquivo guarda qual parte | [estrutura](03-structure.md) |
| 04 | Escolher entre ABNT estrita e o layout do curso, ou criar o meu | [templates](04-templates.md) |
| 05 | Preencher nome, título, orientador e versão | [metadados e `.env`](05-metadata-env.md) |
| 06 | Entender capa, folha de rosto, resumo, listas, sumário | [elementos pré-textuais](06-front-matter.md) |
| 07 | Mudar fontes, margens, títulos, espaçamento | [layout e tipografia](07-layout-and-typography.md) |
| 08 | Inserir figuras, tabelas, quadros, algoritmos, diagramas | [componentes](08-components.md) |
| 09 | Citar e listar referências | [citações e referências](09-citations-and-references.md) |
| 10 | Rodar alvos, lints, atalhos e a pipeline | [compilação e CI](10-build-and-ci.md) |
| 11 | Escrever um documento fora da ABNT (proposta, ata) | [documentos intermediários](11-intermediate-docs.md) |
| 12 | Exportá-lo para PDF | [Markdown PDF](12-markdown-pdf.md) |
| 13 | Aprender LaTeX e [Git](https://git-scm.com/), achar manuais | [materiais de estudo](13-learning-resources.md) |
| 14 | Entender os termos técnicos | [glossário](14-glossary.md) |
| 15 | Entender as decisões e estender o repositório | [arquitetura e como estender](15-architecture-and-extending.md) |
| 16 | Validar o PDF e publicar uma release | [testes e releases](16-tests-and-releases.md) |
| 17 | Declarar o uso de IA generativa | [uso de IA](17-generative-ai.md) |
| 18 | Ver a organização do toolkit (SOLID, DRY, Clean Architecture) | [arquitetura](18-architecture.md) |

## Em inglês e espanhol

Para estudantes de intercâmbio: [`en/`](../en/README.md) (English) e [`es/`](../es/README.md) (Español),
com todos os guias e o guia de contribuição.

## Referência (`reference/`)

Material de consulta, mantido como está.

- [requisitos das Diretrizes](../../reference/guidelines-requirements.md): as Diretrizes USP
  (5ª ed.) uma a uma. O template `abnt/generic` foi conferido contra elas e os
  [testes](16-tests-and-releases.md) usam as mesmas regras.
- [guidelines-usp-5th-ed.pdf](../../reference/guidelines-usp-5th-ed.pdf): o documento oficial.

## Modelos (`templates/`)

Pontos de partida que **não** entram na compilação LaTeX:

- [`word/`](../../../templates/): modelo em **Word** com
  recursos reais do programa. Estilos de título (1 a 3) com numeração multinível,
  sumário e listas de ilustrações e de tabelas automáticos, legendas numeradas por campo,
  referências cruzadas, notas de rodapé, duas seções (pré-textual sem número, textual com
  número no canto superior direito), alíneas numeradas, propriedades do documento e
  texto alternativo em figuras. Segue o template `poli-usp/pece/mba-software-engineering` e inclui a
  seção 1.5 (uso de IA generativa). Ao abrir, aceite atualizar os campos.
- `proposal.md`: esqueleto de proposta de monografia.
- `base.css` (layout) e, por instituição, `templates/<...>/css/theme.css` (cores; o em uso é
  `thesis/theme.css`): estilos para documentos em
  Markdown para PDF **sem ABNT** ([documentos intermediários](11-intermediate-docs.md)).

## Exemplos (`examples/`)

Uma demonstração compilável por componente, cada uma com `example.tex`, `snippet.tex` e o
PDF de 2 páginas. Rode `make thesis:build:examples` para regerar. Os PDFs são otimizados.
