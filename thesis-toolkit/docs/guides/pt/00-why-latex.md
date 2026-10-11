# Por que LaTeX, e quando o Word basta

Resumo: o Word é mais rápido para começar. O [LaTeX](https://www.latex-project.org/) é mais barato para terminar. Uma
monografia é um trabalho de meses, com regras de formatação chatas e rígidas, então o
custo de terminar pesa mais. Este guia mostra os dois lados e o porquê da escolha deste
repositório. Voltar ao [índice](README.md).

## A ideia em três frases

1. No Word, você escreve e formata ao mesmo tempo, com o mouse, e o arquivo guarda o
   resultado visual.
2. No LaTeX, você escreve o conteúdo e declara a estrutura ("isto é um capítulo", "isto
   é uma figura"); o formato vem de regras escritas uma única vez.
3. Trocar uma regra (margem, fonte, espaçamento) no LaTeX é mudar uma linha. No Word é
   revisar o documento inteiro, e sempre sobra um parágrafo diferente dos outros.

## Comparação direta

| Assunto | Word | LaTeX (este repositório) |
| --- | --- | --- |
| Começar | Abre e escreve. Sem instalação | Precisa de [Docker](https://www.docker.com/) e de um primeiro [`make`](https://www.gnu.org/software/make/) que baixa alguns GB |
| Curva de aprendizado | Baixa para texto simples | Média. Os comandos que você usa por dia cabem em uma página |
| Formato ABNT | Depende de você aplicar estilos sem erro | Já vem pronto e conferido contra as Diretrizes da USP |
| Consistência | Boa só se você usa estilos; qualquer ajuste manual escapa | Total: o formato não é editado à mão |
| Sumário, listas, numeração | Campos automáticos, mas quebram com estilo mal aplicado | Sempre automáticos e corretos após cada compilação |
| Referências e citações | Gerenciador de fontes do Word, estilo ABNT limitado | [BibTeX](https://ctan.org/pkg/bibtex) com estilo ABNT; uma entrada serve a vários trabalhos |
| Equações | Editor próprio, razoável | Referência mundial em qualidade e controle |
| Figuras e tabelas | Arrastar e soltar, rápido | Código, mais lento para o primeiro layout, depois reaproveitável |
| Documento grande | Fica lento e instável com muitas imagens e campos | Compila em segundos a minutos e não corrompe |
| Versionamento | Binário. Comparar versões é difícil | Texto puro. [Git](https://git-scm.com/) mostra cada mudança, linha a linha |
| Colaboração | Comentários e controle de alterações excelentes | Boa com Git; revisão por comentário é menos amigável |
| Revisão pelo orientador | Todo orientador abre `.docx` | Entrega-se o PDF; ajustes viram comentários ou issues |
| Reprodutibilidade | O resultado muda com a versão do Word e as fontes instaladas | O mesmo código gera o mesmo PDF em qualquer máquina (Docker) |
| Automação | Macros, frágeis | Pipeline do [GitHub](https://github.com/) gera e valida o PDF a cada tag |
| Custo | Licença | Gratuito |
| Risco de perder trabalho | Arquivo corrompido, "versão final 3 revisada.docx" | Histórico completo no Git |

## Onde o Word ganha

- **Primeiro rascunho e revisão colaborativa.** Se o orientador quer corrigir direto
  no arquivo com controle de alterações, o Word é a ferramenta natural.
- **Documentos curtos e únicos.** Uma carta, um relatório de duas páginas: o LaTeX não
  compensa.
- **Quem não pode instalar nada.** Em computador restrito, o Word já está lá. (Mesmo
  assim há saída: a pipeline do GitHub compila sem instalar nada.)
- **Layout livre.** Cartaz, folheto e qualquer coisa visual são mais fáceis no Word.

Por isso o repositório também traz um [modelos em Word](../../../templates/)
com estilos e campos automáticos, para quem precisar entregar nesse formato.

## Onde o LaTeX ganha

- **As regras da ABNT são o seu maior risco.** Margens de 3 e 2 cm, entrelinha 1,5,
  fonte 12, número só a partir da introdução, título de capítulo em caixa alta,
  legenda acima e fonte abaixo. No Word cada uma é uma chance de erro; aqui já vêm
  resolvidas e [testadas no PDF](16-tests-and-releases.md).
- **Mudar de ideia é barato.** O orientador pede entrelinha diferente, troca o curso,
  muda a norma: edita-se um arquivo, não cinquenta páginas.
- **Referências sem retrabalho.** Cite com uma chave; a lista final, a ordem e a
  pontuação saem sozinhas. Apagou uma citação, a referência some da lista.
- **Nada quebra no meio do caminho.** Sem imagem que pula, sem numeração que desalinha
  no dia anterior à entrega.
- **Histórico.** Cada versão fica salva. Se uma alteração estragou algo, volta-se com
  um comando.
- **Automação.** Uma tag no Git gera o PDF, roda os testes de conformidade e publica a
  release compactada, sem ninguém abrir o programa.
- **Habilidade que sobra.** Quem aprende LaTeX e Git para a monografia usa as duas
  coisas no mestrado, em artigos e em engenharia de software.

## Os custos reais do LaTeX (sem esconder)

1. **A primeira semana é mais lenta.** Você vai errar uma chave `}` e ler uma mensagem
   de erro estranha. O [tutorial](02-tutorial.md) lista os tropeços comuns.
2. **O orientador pode não aceitar LaTeX.** Pergunte antes. Se exigir Word, use o
   [modelos em Word](../../../templates/).
3. **Figuras complexas pedem preparo.** O fluxo é: gerar a imagem (PDF ou PNG),
   incluir no texto. Diagramas [Mermaid](https://mermaid.js.org/) e [BPMN](https://www.bpmn.org/) já entram direto.
4. **Mensagens de erro do LaTeX são ásperas.** O log do `make` aponta o arquivo e a
   linha; os [materiais de estudo](13-learning-resources.md) ajudam.

## Como decidir em um minuto

- O orientador aceita PDF e você vai passar meses no texto: **use LaTeX**.
- O orientador exige `.docx` para comentar: **escreva no Word usando o modelo, com
  estilos, e converta só se precisar**.
- Dúvida: faça o `make` uma vez ([primeiros passos](01-getting-started.md)). Se o PDF
  sair e você conseguir mudar o título e recompilar, o LaTeX serve para você.

## Quem escolhe o quê neste repositório

| Decisão | Quem decide | Onde |
| --- | --- | --- |
| Ferramenta de escrita | Você | LaTeX (`thesis/content/`) ou Word (`thesis-toolkit/templates/poli-usp/pece/mba-software-engineering/word/model.docx`) |
| Template de formatação | Você, no `thesis/main.tex` | [templates](04-templates.md) |
| [Python](https://www.python.org/) ou shell para os comandos | Quem roda | [compilação e CI](10-build-and-ci.md) |
| Docker ou [TeX Live](https://www.tug.org/texlive/) local | Quem roda | [compilação e CI](10-build-and-ci.md) |
