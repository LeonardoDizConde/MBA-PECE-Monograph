# Arquitetura e como estender

O mapa das decisões do repositório e as receitas para mexer nele: criar um componente, um
template, um diagrama, um teste ou um comando, e, no fim, as notas de implementação (o porquê
de decisões que antes eram comentários longos nos arquivos). Voltar ao [índice](README.md).

## Decisões em uma tabela

| Assunto | Decisão | Detalhes |
| --- | --- | --- |
| Template | Definido só no `thesis/main.tex` (`\templatename`). Nem `.env`, nem variável de ambiente, nem a pipeline o trocam | [templates](04-templates.md) |
| Componentes | Um arquivo por componente em `thesis-toolkit/latex/components/`. O `components.tex` só os liga | [componentes](08-components.md) |
| Diagramas | [Mermaid](https://mermaid.js.org/) (`.mmd`) e [BPMN](https://www.bpmn.org/) 2.0 (`.bpmn`) viram PDF antes de compilar. O BPMN é desenhado em **[Python](https://www.python.org/) puro** (`bpmn_render.py`): sem JavaScript, sem navegador | [componentes](08-components.md#diagramas-bpmn) |
| Linguagem | Python, por ser a mais usada em ensino e pesquisa, legível e sem dependências para compilar ([por quê](#por-que-python-e-não-go-node-ou-outra-linguagem)) | [abaixo](#por-que-python-e-não-go-node-ou-outra-linguagem) |
| Ferramentas | Python e shell, mesmos comandos e **mesma divisão em bibliotecas por assunto** (`devtools/*.py` e `lib/*.sh`). O shell é POSIX puro, para quem não quer baixar o Python | [compilação e CI](10-build-and-ci.md#o-que-cada-implementação-contém) |
| Modo | [Docker](https://www.docker.com/) (padrão) ou [TeX Live](https://www.tug.org/texlive/) nativo | [compilação e CI](10-build-and-ci.md) |
| Imagens e versões | Um arquivo só: `thesis-toolkit/tools/scripts/tools.env` | [compilação e CI](10-build-and-ci.md#versões-consistentes-e-git-hook) |
| PDFs | Todo PDF gerado passa pelo [Ghostscript](https://www.ghostscript.com/); `make thesis:optimize` cobre os de `thesis-toolkit/docs/` | [compilação e CI](10-build-and-ci.md#tamanho-do-pdf-ghostscript) |
| Qualidade | Testes em frases "Dado, quando, então" medem o PDF pronto contra a ABNT e geram relatório. Não bloqueiam o PDF; bloqueiam a release | [testes e releases](16-tests-and-releases.md) |
| Docker | `thesis-toolkit/tools/docker/Dockerfile` e `thesis-toolkit/tools/docker/compose.yaml`: compilar e testar só com Docker | [compilação e CI](10-build-and-ci.md#docker-compose) |
| IDEs | [VS Code](https://code.visualstudio.com/) (`.vscode/`) e JetBrains (`.idea/runConfigurations/`) com os mesmos atalhos | [compilação e CI](10-build-and-ci.md#atalhos-nos-editores) |
| Releases | Uma tag `v*` gera, valida e publica pacotes compactados | [testes e releases](16-tests-and-releases.md#releases-a-partir-de-uma-tag) |
| Exemplos | Em `thesis-toolkit/docs/examples/`, um por componente | [estrutura](03-structure.md) |
| Pipeline | Shell, sem `setup-*` na compilação, projetada para velocidade | [compilação e CI](10-build-and-ci.md#pipeline-do-github) |
| Raiz | Só `thesis/` (o seu trabalho), `thesis-toolkit/` (configuração, ferramentas e documentação), `Makefile`, `.tool-versions` e `README.md` | [estrutura](03-structure.md) |
| [Word](https://www.microsoft.com/microsoft-365/word) | Modelo `.docx` com estilos, numeração e campos reais, em sincronia com o template do curso | [por que LaTeX](00-why-latex.md) |
| IA generativa | Seção 1.5 da introdução, no LaTeX e no Word | [uso de IA](17-generative-ai.md) |

## Por que Python e não Go, Node ou outra linguagem

As ferramentas de `thesis-toolkit/tools/scripts/` poderiam estar em qualquer linguagem. Python venceu por seis
razões, e todas servem a um público que está começando em TI e a um ambiente acadêmico.

1. **É a linguagem do ensino e da pesquisa.** Quem faz uma monografia hoje provavelmente já
   viu Python em alguma disciplina. O repositório fala a língua do leitor, em vez de
   exigir uma terceira ferramenta só para entender os scripts.
2. **Continuidade com o trabalho.** Se a sua monografia analisa dados, o próximo passo
   natural é usar `pandas`, `numpy`, `matplotlib` ou um notebook Jupyter. Um script que
   gera a tabela ou o gráfico do capítulo 4 mora ao lado das ferramentas e na mesma
   linguagem. O template **não** usa essas bibliotecas; o tom do repositório é que as
   deixa à mão.
3. **Legível.** A sintaxe se lê quase como pseudocódigo. Um iniciante abre `build.py` e
   acompanha o que acontece; em Go precisaria de tipos e compilação, em shell de
   convenções de aspas e expansão que enganam até quem tem prática.
4. **Zero dependências para compilar.** Só a biblioteca padrão. Nada de `npm install`, de
   `go mod` ou de ambiente virtual para gerar o PDF. As bibliotecas (`pytest`, `PyMuPDF`,
   `ruff`) entram só para testar e checar estilo.
5. **Já está onde precisa.** O container do TeX Live traz `python3`, então até o
   desenhista de BPMN roda dentro dele sem instalar nada. Python também é a linguagem de
   `pytest` e `PyMuPDF`, que sustentam os testes de conformidade ABNT.
6. **Portátil.** O mesmo código roda em Windows, macOS e Linux, sem compilar por sistema.

**Trade-offs, sem esconder:**

| Alternativa | O que ganharia | Por que não |
| --- | --- | --- |
| **Go** | Executável único e rápido, sem interpretador | Menos comum entre iniciantes e na academia; precisa de compilação; a velocidade é irrelevante, pois o tempo gasto é do LaTeX |
| **Node e TypeScript** | Ecossistema web (o Mermaid e o bpmn-js são JavaScript) | Exige `npm` e dependências para rodar; dobra o número de linguagens que o leitor precisa ler |
| **Shell** | Existe em toda máquina Unix, sem instalar nada | Frágil para lógica (aspas, expansão, portabilidade). **Fica como alternativa**, para quem não quer instalar o Python |
| **Make puro** | Já é o ponto de entrada | Ótimo para encadear tarefas, ruim para lógica como ler o `.env` ou medir um PDF |

O custo real do Python é ter o interpretador instalado (3.9 ou mais novo). Quem não quer
isso usa a implementação em shell, com os mesmos comandos e o mesmo resultado, ou o Docker
Compose, que não exige nada no computador.

## Como o `make` chega ao PDF

```text
make thesis:build:main
  Makefile escolhe a implementação (IMPL ou DEV_IMPL) e o modo (native:)
  build:  .env e thesis/main.tex       gera  thesis/.cache/env.tex          (metadados e template)
          .mmd e .bpmn          gera  thesis/.cache/diagrams/*.pdf   (em paralelo)
          latexmk e Ghostscript gera  thesis/output/Monograph_<...>.pdf  (um container)
```

O `thesis/.cache/` é descartável: apagado no fim, exceto na pipeline. O `thesis/main.tex` inclui
`thesis/.cache/env.tex` (autor, título) e `thesis-toolkit/latex/template.tex` (carrega o template que o próprio
`thesis/main.tex` escolheu).

## Receitas

### Criar um componente LaTeX

1. Escreva `thesis-toolkit/latex/components/<assunto>/<nome>.tex` com a macro ou o ambiente. Comente o uso no
   topo, como os outros.
2. Acrescente `\input{thesis-toolkit/latex/components/<assunto>/<nome>}` em `thesis-toolkit/latex/components.tex`. A ordem
   importa se um componente usa outro.
3. Dependências de pacote vão em `thesis-toolkit/latex/packages.tex`, nunca no componente.
4. Crie `thesis-toolkit/docs/examples/<nome>/` com `example.tex` e `snippet.tex` (copie uma existente),
   rode `make thesis:build:examples` e descreva o uso em [componentes](08-components.md).

### Criar um template

Uma pasta `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/` com `tex/` (`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) e `word/` (`model.docx`, o modelo Word), e o
`\templatename` no `thesis/main.tex` ([templates](04-templates.md), [contribuir](../../../../.github/CONTRIBUTING.md)).

### Adicionar um diagrama

Coloque `.mmd` ou `.bpmn` em `thesis/assets/diagrams/`, com nome único entre os dois tipos, e use
`\figuramermaid` ou `\figurabpmn`. O [`make`](https://www.gnu.org/software/make/) converte sozinho.

### Adicionar um teste de conformidade

Veja [testes e releases](16-tests-and-releases.md#acrescentar-uma-regra). Todo teste novo
vem com um caso em `test_checks_self.py` que prova que ele reprova um PDF ruim.

### Adicionar um comando às ferramentas

O comando precisa existir **nas duas implementações**, com o mesmo nome, a mesma saída e o
mesmo código de saída:

1. **Python:** uma função `command_<nome>` no módulo certo de `thesis-toolkit/tools/scripts/python/devtools/use_cases/` e
   uma linha em `SIMPLE_COMMANDS` do `adapters/cli.py` (ou um subcomando próprio, se receber
   argumentos). Rode `make thesis:lint:py`.
2. **Shell:** uma função `command_<nome>` na biblioteca certa de `thesis-toolkit/tools/scripts/shell/lib/use_cases/`
   (mesmo assunto do módulo Python), uma linha em `usage` e uma no `case` final do
   `dev.sh`. Nova biblioteca entra na lista do laço `for library` do `dev.sh`.
3. Um alvo no `Makefile` (e em `.PHONY`).
4. Imagens e versões novas vão em `thesis-toolkit/tools/scripts/tools.env`, nunca duplicadas.
5. Rode `make thesis:test:pdf`: o `test_parity.py` confere que os nomes dos comandos e as opções passadas a
   cada ferramenta são as mesmas nas duas implementações. `make thesis:check:versions` confere as versões.

Ferramentas externas rodam sempre pelo `run_tool` (shell e Python), que cuida de Docker x
nativo. No Docker, junte passos num único `sh -c` para não pagar um container por passo.

### Mudar uma versão ou imagem

Edite `thesis-toolkit/tools/scripts/tools.env`. Se for o [ruff](https://docs.astral.sh/ruff/), altere também o `ruff==X` do
`thesis-toolkit/tools/scripts/python/requirements.txt`; `make thesis:check:versions` e a pipeline falham se
divergirem.

### Mexer nas imagens Docker

O `thesis-toolkit/tools/docker/Dockerfile` usa a mesma imagem de TeX Live de `thesis-toolkit/tools/scripts/tools.env`; se uma mudar,
mude a outra (o `compose.yaml` aceita `TEXLIVE_IMAGE` por variável de ambiente). O contexto
de build é mínimo (`thesis-toolkit/tools/docker/Dockerfile.dockerignore`): só o arquivo de dependências dos
testes entra na imagem; o repositório é montado em `/work` na execução.

### Atualizar o modelo em Word

O modelo `thesis-toolkit/templates/poli-usp/pece/mba-software-engineering/word/model.docx` usa estilos do Word (Título 1 a 3 com
numeração multinível, Legenda, Citação longa, Referência), campos (sumário, listas de
ilustrações e de tabelas, número de página, referências cruzadas), notas de rodapé e duas
seções (pré-textual sem número, textual com número no canto superior direito). Para mudar
o visual, edite os **estilos**, não os parágrafos. Ao abrir, o Word pergunta se deve
atualizar os campos: responda que sim.

## Armadilhas conhecidas

- **Ghostscript 10 e metadados.** Sem `-dCompatibilityLevel=1.4` ele descarta título e
  autor do PDF ([detalhe](10-build-and-ci.md#tamanho-do-pdf-ghostscript)).
- **Arquivos do container são do root.** No Linux, a limpeza do `thesis/.cache` também roda no
  container.
- **O desenhista de BPMN não é o bpmn-js.** Ele cobre o núcleo da notação e não desenha
  ícones de tipo de tarefa nem alguns marcadores de evento. Confira o PDF gerado
  ([componentes](08-components.md#diagramas-bpmn)).
- **Diagramas sem espaço no nome:** o shell passa a lista por argumentos.
- **O `.env` não define o template,** de propósito: só o `thesis/main.tex`.
- **Folhas "APÊNDICES" e "ANEXOS" sem número impresso:** desvio conhecido do template;
  veja [testes e releases](16-tests-and-releases.md#exceção-conhecida).
- **Arquivo `.docx` aberto no Word fica bloqueado** no Windows. Feche o Word antes de
  substituir o modelo.

## Notas de implementação

O **porquê** de decisões que antes viviam como comentários longos nos arquivos. Os arquivos guardam só o essencial e apontam para cá.

### `thesis/main.tex`

- **Estrutura.** Segue a ordem da norma: pré-textuais, textuais, pós-textuais. Os comentários
  `% Seção X.Y` apontam para o item correspondente das Diretrizes da USP
  ([`thesis-toolkit/docs/reference/guidelines-usp-5th-ed.pdf`](../../reference/guidelines-usp-5th-ed.pdf)), a
  referência detalhada da ABNT neste repositório.
- **Classe.** `abntex2` já implementa capa, folha de rosto, listas e sumário conforme as NBR
  14724 e 6027. Citações: `abntex2cite` no modo alfabético (autor-data), Seção 5.1.
- **Ordem do começo do arquivo.** `\templatename`, `thesis-toolkit/latex/env` e `thesis-toolkit/latex/template` vêm antes
  do `\documentclass`, porque o template define as opções da classe.
- **`\templatesetup` por último.** Roda depois de todos os `thesis-toolkit/latex/*.tex` para poder
  sobrescrevê-los.
- **Errata x Versão Corrigida.** A Errata (3.1.2.1.3) é opcional e é substituída pela "Versão
  Corrigida" quando esta é adotada. Não use as duas.
- **Lista de símbolos.** O abntex2 não tem ambiente para ela; monte-a à mão (tabela com o
  símbolo e o significado, na ordem de aparição).
- **Lista de quadros.** `\listadequadros` (ambiente `quadro`, `thesis-toolkit/latex/components/illustrations/box.tex`)
  fica entre a lista de figuras e a de tabelas; vista em uso real em trabalhos de 2026.
- **Exemplos de formatação** (numeração, alíneas, siglas, equações, figuras, tabelas, quadros,
  algoritmos, pendências e citações) não ficam num capítulo do `thesis/main.tex`: estão em
  `thesis-toolkit/docs/examples/`, cada pasta isolada e compilável com `make thesis:build:examples`.

### Ganchos de template (`thesis-toolkit/latex/template.tex`)

Um template sobrescreve só o que sua instituição faz diferente. O `thesis/main.tex` e o
`thesis-toolkit/latex/metadata.tex` nunca citam um template pelo nome; dependem destes ganchos, com valor
padrão da ABNT:

| Gancho | Para quê |
| --- | --- |
| `\templateclassoptions` | opções da classe (`oneside`, `openany`, `chapter=TITLE`) |
| `\templatecitestyle` | caixa do sobrenome na citação (`Mixed` ou `AUTHORYEAR`) |
| `\templatekeywords` | palavras-chave dos metadados do PDF |
| `\templatework` | tipo do trabalho na folha de rosto ("Monografia", "Trabalho de Conclusão de Curso") |
| `\templatepreamble` | natureza do trabalho na folha de rosto |
| `\templatecover`, `\templatetitlepage` | capa e folha de rosto, quando a instituição tem as suas |
| `\iftplcatalog`, `\iftplapproval` | ficha catalográfica e folha de aprovação (a PUC-SP as dispensa) |
| `\templatesetup` | ajustes de fonte, espaçamento, listas e tabelas |

Cada template tem um arquivo `.meta` (instituição, curso, descrição, `OMITS`) que o
`make thesis:template` mostra e que os testes do PDF leem para saber que elementos dispensar.

### Avisos do `chktex` silenciados

O `lint:tex` roda o `chktex` com estes avisos desligados (`CHKTEX_MUTED_WARNING_NUMBERS`):

| Nº | Aviso | Por que silenciar |
| --- | --- | --- |
| 1 | Command terminated with space | dispara em quase toda macro seguida de linha em branco |
| 6 | No italic correction | dispara em todo `\itshape` usado como declaração de fonte (`thesis-toolkit/latex/page-template.tex`), onde não há texto depois |
| 8 | Wrong length of dash | discorda da convenção portuguesa do traço duplo para aposto |
| 12 | Interword spacing | sem efeito, pois `\frenchspacing` já iguala os espaços |
| 26 | Space in front of punctuation | falso positivo quando um nome de arquivo com ponto (`.env`, `thesis/.cache/...`) aparece no texto |
| 27 | Could not execute [LaTeX](https://www.latex-project.org/) command | falso positivo: tenta abrir um arquivo chamado `#3` dentro de `\examplepage` |
| 36 | Space in front of parenthesis | falso positivo em "palavra(s)" |

Também são ignoradas as mensagens "Unable to open the TeX file" para `\input{#3}` e
`\input{\templatefile}`, macros que o `chktex` não consegue expandir.

### Do `.env` ao LaTeX

Os valores do `.env` viram macros `\envAuthor` e companhia em `thesis/.cache/env.tex`, com os
caracteres especiais já escapados em **uma passada só** (`\`, `&`, `%`, `$`, `#`, `_`, `{`, `}`,
`~`, `^`). Uma passada só importa: escapar em duas, como `\` e depois `{`, estragaria o que o
primeiro escape inseriu. As duas implementações ([Python](https://www.python.org/) e shell) produzem o mesmo arquivo.

### Ghostscript

Os parâmetros do passo de recompressão estão em
[compilação e CI](10-build-and-ci.md#tamanho-do-pdf-ghostscript). O ponto crítico:
`-dCompatibilityLevel=1.4` preserva o `/Info` (título e autor) que o [Ghostscript](https://www.ghostscript.com/) 10 apagaria.

### Makefile

- **Alvos com `:`.** O [GNU Make](https://www.gnu.org/software/make/) exige a barra invertida na definição (`build\:main:`). A
  linha de comando usa `make thesis:build:main` normalmente. O padrão `native\:%` repassa tudo depois
  do primeiro `:` ao comando (`make thesis:native:lint:tex` roda `lint:tex` no modo nativo).
- **Ajuda sem acentos.** O [`make`](https://www.gnu.org/software/make/) imprime os bytes como estão, e o cmd e o [PowerShell](https://learn.microsoft.com/powershell/) do
  Windows usam a página de código 850, que estragaria os acentos em UTF-8. Por isso o texto de
  `make thesis:help` é só ASCII. As ajudas em inglês e espanhol saem pelas ferramentas
  (`make thesis:help:en`, `make thesis:help:es`), que trocam a página de código do console para UTF-8.
- **`$(info)`.** Imprime em qualquer sistema, sem depender de Python nem de `awk`.
- **`IMPL`.** `python` por padrão; `DEV_IMPL` fixa a escolha no terminal.

### Ferramentas em shell

- **POSIX puro:** sem arrays, `[[ ]]`, `local` nem `echo -e`; testado em `dash` (o `sh` do
  Ubuntu), `bash --posix` e `sh`.
- **Acentos no Windows:** o `dev.sh`, o launcher e o hook trocam a página de código para
  UTF-8 (`chcp.com 65001`) quando a saída é um terminal e o comando existe.
- **Nome de arquivo sem acento:** `iconv //TRANSLIT` depende do idioma do sistema e vira `?`
  no locale `C`, e as listas `[á-ã]` do `sed` quebram nele. Cada letra acentuada é trocada à
  mão, uma a uma.
- **Um container por tarefa:** passos de compilação viram um `sh -c` só, para não pagar a
  inicialização de um container por passo.

### Desenhista de BPMN (`bpmn_render.py`)

- **Por que não o bpmn-js.** É JavaScript e precisa de navegador. O desenhista em Python lê o
  XML (modelo e posições) e escreve um PDF de uma página.
- **Fonte.** Helvetica, uma das 14 fontes padrão de qualquer leitor de PDF: não há o que
  embutir. As larguras vêm da tabela AFM, para quebrar linhas dentro das caixas.
- **Escala.** 1 unidade do [BPMN](https://www.bpmn.org/) é 1 pixel CSS (1/96 pol.), e o PDF usa pontos (1/72 pol.), daí
  o fator 0,75.
- **Escopo.** Núcleo da notação; ícones de tipo de tarefa e marcadores de repetição ficam de
  fora ([componentes](08-components.md#diagramas-bpmn)).

### Pipelines (`.github/workflows/`)

- **`thesis-build-pdf.yml`.** Dispara manualmente e em pull requests que mexem no texto ou nas
  ferramentas. O job `validate` roda depois do `build`, com `continue-on-error`, para que a
  geração do PDF nunca dependa dos testes; em PR, comenta o relatório (comentário
  atualizado, não um por push). Artefatos duram um dia.
- **Tag `v*` em `thesis-build-pdf.yml`.** `build`, depois `validate` (bloqueante) e depois `release`. O pacote vem
  de `git archive` (só arquivos versionados), o PDF vai solto porque já é comprimido, e o
  `SHA256SUMS` cobre PDF, zip e tar.gz. Tag com hífen vira pré-release.
- **Rapidez.** Shell sem `setup-python` no build; imagem do [TeX Live](https://www.tug.org/texlive/) baixada em paralelo com os
  diagramas; `latexmk` e Ghostscript num container só; `thesis/.cache` não é limpo (a máquina é
  descartável); artefato sem recompressão.
- **`concurrency`.** A mesma ref cancela a execução anterior no build; a release não cancela.

### Docker

Detalhes de segurança, variáveis e limites em [`thesis-toolkit/tools/docker/README.md`](../../../tools/docker/README.md). Em
resumo: imagem em dois estágios, usuário sem privilégios, raiz somente leitura, sem rede e sem
capacidades extras.

### Convenções de comentário no repositório

- Comentário explica o **porquê** em uma ou duas linhas; a história e os trade-offs vivem
  aqui.
- Cabeçalho de arquivo diz o que ele é e aponta para o guia.
- Nada de bloco longo repetindo o que a documentação já diz.
