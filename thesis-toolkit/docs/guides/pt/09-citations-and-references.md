# Citações e referências

Seções 4 a 7 das Diretrizes. O sistema é autor-data ("alfabético", seção 5.1), pelo
`abntex2cite` no modo `[alf]` e o estilo `abntex2-alf` ([BibTeX](https://ctan.org/pkg/bibtex) clássico, não [Biber](https://github.com/plk/biber)). As
referências ficam em `thesis/content/ref.bib`. Voltar ao [índice](README.md).

## Como citar

| Você quer | Escreva | Resultado |
| --- | --- | --- |
| Entre parênteses | `\cite{chave}` | `(Silva, 2020)` ou `(SILVA, 2020)`, conforme o template |
| No fluxo do texto | `\citeonline{chave}` | `Silva (2020)` |
| Com página (citação direta exige página) | `\cite[p.~12]{chave}` | `(Silva, 2020, p. 12)` |
| Citação curta (até 3 linhas) | no parágrafo, entre aspas duplas | |
| Citação longa | `\begin{citacao}...\end{citacao}` | recuo de 4 cm, fonte menor, sem aspas |
| *Apud* | veja `thesis-toolkit/docs/examples/citations/` | |
| Expressões latinas (`ibid.`, `op. cit.`) | só em nota de rodapé; evite | 4.8 |

Toda obra citada precisa estar nas referências, e vice-versa (seção 4).

### Caixa do nome do autor

Os exemplos da 5ª edição usam caixa mista: `(Cervo; Bervian; Da Silva, 2007, p. 32)`. O
estilo antigo da NBR 10520 usa caixa alta: `(SILVA, 2020)`. Quem escolhe é o template
(`\templatecitestyle`, em [templates](04-templates.md)): o `abnt/generic` usa caixa mista; o
`poli-usp/pece/mba-software-engineering`, caixa alta (30 de 47 monografias do curso).

Como isso funciona, porque não é óbvio. O estilo bibliográfico tem a opção
`abnt-cite-style`. O `abntex2-options.bib` da distribuição define os dois valores com
chaves que diferem só na caixa (`AUTHORYEAR` e `AuthorYEAR`); como o BibTeX não distingue
maiúsculas de minúsculas, ele avisa "Repeated entry" e descarta uma. Por isso o pacote
carrega com `no-abnt-option-file` e as duas opções (`abnt-cite-style=Mixed` e
`abnt-cite-style=AUTHORYEAR`) ficam em `thesis/content/abnt-options.bib`, lido junto do `ref.bib`
(`\bibliography{thesis/content/ref,thesis/content/abnt-options}` no `thesis/main.tex`). **Mantenha esse
arquivo.** Ele é separado do `ref.bib` porque o `make thesis:lint:bib` (`biber --tool`) rejeita
chaves com `=`.

## A lista de referências

- Título `REFERÊNCIAS`, centralizado, sem número (2.3).
- Ordem alfabética, espaço simples, uma linha em branco entre entradas, alinhada à
  esquerda (NBR 6023); sobrenomes em caixa alta e título em **negrito**, como nos exemplos
  das Diretrizes (seção 6).
- Uma nota de rodapé no título cita a norma (3.1.2.3.1), adicionada em
  `thesis-toolkit/latex/components/citations-and-references/references.tex` (`\bibsection`): "Referências elaboradas conforme a
  ABNT NBR 6023 (Associação Brasileira de Normas Técnicas, 2018)." Pergunte à biblioteca
  qual edição vale.
- Documento online: `Disponível em: <URL>. Acesso em: 8 abr. 2013.`

### Tipos de entrada do `ref.bib`

Use os tipos clássicos do BibTeX (`book`, `article`, `inproceedings`, `phdthesis`,
`mastersthesis`, `techreport`, `misc`, `manual`) com `address` (não `location`) e `year`.
**Não** rode `biber --tool` para "limpar" o arquivo: ele renomeia campos para o [BibLaTeX](https://ctan.org/pkg/biblatex) e
apaga todos os comentários, e a compilação com BibTeX clássico quebra. O `make thesis:lint:bib`
só valida.

As três entradas do topo (`exampleauthor2020`, ...) são demonstração para
`thesis-toolkit/docs/examples/`. Apague-as no seu trabalho.

### Acentos, autores institucionais e o motor

- **Acentos funcionam.** O `thesis-toolkit/tools/config/latexmkrc` roda o `bibtexu` (BibTeX em UTF-8). O
  `bibtex` clássico corta strings no meio de letra acentuada (erro "Invalid UTF-8 byte
  sequence") e não põe acento em caixa alta (`GONçALVES`). Com `bibtexu` saem certos
  `GONÇALVES, J.; ÁLVARES, Â.`. Escreva em UTF-8, sem `{'a}`.
- **Autor institucional:** nome em caixa alta e chaves duplas,
  `author = {{INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA}}`, para a lista mostrá-lo em
  maiúsculas (NBR 6023). A citação no texto repete essa forma.
- **Mesmo autor e ano** ganha `a` e `b` sozinho (`Lopes, 2013a; Lopes, 2013b`). **Sem
  autor** cita a primeira palavra do título e reticências. **Quatro ou mais autores** usam
  `et al.`
- Não existe "Citado na página" sob cada referência: não faz parte da NBR 6023. Para achar
  referências não citadas, use o pacote `backref` temporariamente.

## Conferido contra as Diretrizes

Um documento com todos os casos (dois, três e quatro autores; sem autor; institucional;
mesmo autor e ano; nomes acentuados; citações diretas longas e curtas; notas de rodapé)
foi compilado com o template `abnt/generic` e comparado com as seções 4 a 7.
