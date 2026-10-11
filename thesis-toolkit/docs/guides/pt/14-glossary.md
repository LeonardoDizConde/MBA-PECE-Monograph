# Glossário técnico

O que cada termo significa neste repositório, em poucas palavras. Use Ctrl+F para achar o
seu. Voltar ao [índice](README.md).

## Dia a dia

| Termo | O que é |
| --- | --- |
| **Compilar** (*build*) | Transformar o código-fonte (`.tex`, `.bib`, `.env`) no PDF. No [Word](https://www.microsoft.com/microsoft-365/word) você vê o resultado enquanto digita (WYSIWYG); no LaTeX você escreve comandos e o compilador monta o documento. Aqui: [`make`](https://www.gnu.org/software/make/). O `latexmk` repete a montagem até sumário e referências estabilizarem |
| **Compilar os exemplos** | `make thesis:build:examples`: gera um PDF por demonstração de `thesis-toolkit/docs/examples/`. Não faz parte da entrega |
| **Lint** | Programa que **lê** os arquivos sem executá-los e aponta problemas de forma ou erros prováveis. Não gera o produto. `make thesis:lint` roda os de Markdown, LaTeX, bibliografia e [Python](https://www.python.org/) |
| **Corrigir automaticamente** (*fix*) | Alguns linters consertam o que apontam (`make thesis:lint:md:fix`). Altera arquivos, por isso fica separado do `lint` |
| **Formatar** | Arrumar espaços e indentação sem mudar o sentido (`make thesis:format:tex`) |
| **Validar** | Conferir se um arquivo respeita um formato (`make thesis:lint:bib` valida o `ref.bib`) |
| **Teste** | Verificação automática com resultado passa ou falha. `make thesis:test:pdf` mede o PDF pronto contra regras da ABNT ([testes](16-tests-and-releases.md)) |
| **Otimizar PDF** | Recomprimir o PDF com o [Ghostscript](https://www.ghostscript.com/) para ficar menor (`make thesis:optimize`) |
| **Limpar** | Apagar temporários da compilação (`make thesis:clean`; `make thesis:clean:all` também apaga `thesis/.cache/`). Seu texto nunca é apagado |
| **Placeholder** | Texto provisório entre colchetes (`[NOME COMPLETO DO AUTOR]`) que você substitui |

## Linha de comando

| Termo | O que é |
| --- | --- |
| **Terminal e shell** | A janela onde se digitam comandos, e o programa que os interpreta ([PowerShell](https://learn.microsoft.com/powershell/), CMD, Bash, Zsh) |
| **Comando** | Uma instrução digitada, como `make thesis:lint` |
| **PATH** | Lista de pastas onde o sistema procura programas. "Não está no PATH" significa que o terminal não acha o programa pelo nome |
| **Make e Makefile** | O Make executa receitas do `Makefile`. Cada receita é um **alvo**: `make thesis:build:main` roda o alvo `pdf`. É só um atalho e é opcional |
| **Implementação** (`python`, `shell`) | As ferramentas de `thesis-toolkit/tools/scripts/` existem em duas linguagens com os mesmos comandos. O shell é para quem não quer instalar o Python. Escolha com `make IMPL=shell thesis:build:main` ou `DEV_IMPL` |
| **`dev.py`, `dev.sh`** | Os programas que fazem o trabalho de cada alvo. Rodam sem o Make: `sh thesis-toolkit/tools/scripts/dev <comando>` |
| **Biblioteca** | Código pronto de terceiros. `thesis-toolkit/tools/scripts/python/requirements.txt` e `requirements-test.txt` listam as do projeto |
| **Versão fixa** (*pin*) | Escrever a versão exata (`ruff==0.16.10`) em vez de "a mais nova", para o resultado ser reproduzível |
| **Gerenciador de versões** | [asdf](https://asdf-vm.com/), [mise](https://mise.jdx.dev/), [vfox](https://vfox.dev/), pyenv ou uv instalam e alternam versões de linguagens. O `.tool-versions` diz a versão do Python |
| **Código de saída** | Número que o programa devolve ao terminar: 0 deu certo, outro valor falhou. É como Make, hook e pipeline sabem se algo falhou |
| **`DEV_DRY_RUN`** | Variável que faz as ferramentas só mostrarem os comandos, sem executar |

## Docker e modos de execução

| Termo | O que é |
| --- | --- |
| **[Docker](https://www.docker.com/)** | Roda programas em ambientes isolados e idênticos em qualquer computador |
| **Imagem** | O pacote pronto de um ambiente (`texlive/texlive` traz o [TeX Live](https://www.tug.org/texlive/) inteiro). Baixa uma vez, alguns GB |
| **Container** | Uma execução descartável de uma imagem. `docker run` cria, roda e remove (`--rm`) |
| **Volume** (`-v`) | Compartilha uma pasta do computador com o container, para ele ler seu texto e gravar o PDF |
| **Modo Docker** | As ferramentas rodam em containers; você só precisa do Docker |
| **Modo nativo** | As ferramentas ([latexmk](https://ctan.org/pkg/latexmk), [chktex](https://ctan.org/pkg/chktex)) estão instaladas e rodam direto, sem Docker |
| **`--runner`** | Opção que escolhe entre `docker` e `native` |

## LaTeX e o documento

| Termo | O que é |
| --- | --- |
| **LaTeX** | Sistema em que você descreve a estrutura em texto e ele cuida da tipografia ([por que LaTeX](00-why-latex.md)) |
| **TeX Live** | A distribuição que reúne o LaTeX e milhares de pacotes |
| **Classe** (`abntex2`) | Define o tipo de documento e o layout geral. O [abnTeX2](https://www.abntex.net.br/) implementa as normas da ABNT |
| **Pacote** (`\usepackage`) | Extensão que acrescenta recursos. Os usados estão em `thesis-toolkit/latex/packages.tex` |
| **Preâmbulo** | A parte antes de `\begin{document}` onde se configura estilo. Aqui é dividido em `thesis-toolkit/latex/` (comum) e `thesis-toolkit/latex/components/` (por parte do trabalho) |
| **Macro** | Comando que começa com barra invertida (`\chapter`, `\cite`) |
| **Ambiente** | Bloco com início e fim (`\begin{figura}...\end{figura}`) |
| **Componente** | Macros e ambientes prontos para elementos ABNT, um arquivo cada em `thesis-toolkit/latex/components/` ([componentes](08-components.md)) |
| **Template** | Conjunto de escolhas de formatação sobre a base: `abnt/generic` e `poli-usp/pece/mba-software-engineering`. Definido só no `thesis/main.tex` ([templates](04-templates.md)) |
| **`pdflatex` e `latexmk`** | O primeiro compila uma vez; o segundo repete (e roda o [BibTeX](https://ctan.org/pkg/bibtex)) até estabilizar |
| **Arquivos auxiliares** | `.aux`, `.toc`, `.log`, `.bbl`: temporários da compilação, em `thesis/.cache/`. O `.log` mostra os erros |
| **BibTeX, `bibtexu`, [Biber](https://github.com/plk/biber)** | Programas que montam as referências a partir do `ref.bib`. O projeto usa `bibtexu` (entende acentos); o Biber só valida |
| **Chave de citação** | Nome de uma entrada do `.bib` (`silva2020`), usado em `\cite{silva2020}` |
| **Ghostscript** (`gs`) | Programa que recomprime o PDF |
| **Metadados do PDF** | Título, autor e assunto gravados dentro do PDF |
| **[Mermaid](https://mermaid.js.org/) e `mmdc`** | Linguagem de texto para diagramas e o programa que a converte em PDF ([componentes](08-components.md#diagramas-mermaid)) |
| **[BPMN](https://www.bpmn.org/)** | Notação padrão (OMG, ISO/IEC 19510) para processos de negócio. O `.bpmn` é um XML gravado por modeladores como o Camunda Modeler. O `devtools/adapters/bpmn_render.py` o converte em PDF, em Python puro ([componentes](08-components.md#diagramas-bpmn)) |
| **UTF-8** | Codificação que guarda acentos corretamente. Todos os arquivos do projeto usam |
| **LF e CRLF** | Dois jeitos de marcar fim de linha (Linux e macOS usam LF; Windows costuma usar CRLF). O `.gitattributes` fixa o que importa |

## Word

| Termo | O que é |
| --- | --- |
| **Estilo** | Conjunto de formatação com nome ("Título 1"). Aplicar estilo, em vez de formatar à mão, é o que permite sumário e numeração automáticos |
| **Campo** | Trecho do Word que se recalcula (sumário, número de página, referência cruzada). Atualiza com F9 |
| **Legenda e SEQ** | A legenda numera figuras e tabelas com um campo SEQ; as listas de ilustrações e de tabelas se montam a partir dela |
| **Referência cruzada** | Campo que aponta para uma figura, tabela ou título e se atualiza sozinho |
| **Seção do Word** | Trecho com cabeçalho e numeração próprios. No modelo, a parte pré-textual não imprime número e a textual imprime |
| **Controle de alterações** | Recurso do Word que registra cada edição para o orientador aceitar ou recusar |

## Configuração e ambiente

| Termo | O que é |
| --- | --- |
| **`.env`** | Arquivo seu, fora do [Git](https://git-scm.com/), com autor, título, orientador. Modelo: `.env.example` ([metadados](05-metadata-env.md)) |
| **Variável de ambiente** | Par nome=valor visível a um programa (`AUTHOR=Ana`). Na pipeline é como os dados chegam; vence o `.env` |
| **Cache** (`thesis/.cache/`) | Pasta temporária da compilação, apagada ao fim e recriável |
| **Artefato** | Arquivo produzido por uma pipeline e disponível para download (o PDF). Expira em um dia |
| **Dockerfile** | Receita que monta uma imagem. O `thesis-toolkit/tools/docker/Dockerfile` parte do TeX Live e acrescenta [pytest](https://docs.pytest.org/) e [PyMuPDF](https://pymupdf.readthedocs.io/) |
| **[Docker Compose](https://docs.docker.com/compose/)** | Arquivo (`thesis-toolkit/tools/docker/compose.yaml`) que descreve vários comandos prontos, um por serviço (`pdf`, `test`, `shell`), sobre a mesma imagem |
| **`tools.env`** | Arquivo com as imagens Docker e versões, lido por Python e shell |

## Git, qualidade e automação

| Termo | O que é |
| --- | --- |
| **Git e repositório** | Sistema que guarda o histórico de versões; o repositório é a pasta versionada |
| **Fork** | Cópia sua de um repositório alheio no [GitHub](https://github.com/) |
| **Commit** | Um ponto salvo do histórico, com mensagem |
| **Tag** | Nome fixo para um commit (`v1.0.0`). Enviar uma tag `v*` dispara a release |
| **Release** | Publicação no GitHub com arquivos para baixar: PDF, código-fonte compactado e SHA256SUMS ([testes e releases](16-tests-and-releases.md)) |
| **SHA256SUMS** | Lista de impressões digitais dos arquivos da release. Serve para conferir que o download não foi alterado |
| **`.gitignore`** | Lista do que o Git ignora (`.env`, `thesis/output/`, `thesis/.cache/`) |
| **Git hook e pre-commit** | Script que o Git roda antes de cada commit e que cancela o commit se falhar. Aqui confere versões e roda o lint (`make thesis:install:hooks`) |
| **Pipeline e CI** | Sequência automática de passos num servidor ([GitHub Actions](https://docs.github.com/actions)) |
| **Workflow** | O arquivo que descreve uma pipeline (`.github/workflows/*.yml`) |
| **Job e step** | Um job é um conjunto de passos (*steps*) executados juntos |
| **Runner** | O servidor que executa a pipeline; neste projeto também o modo `docker` ou `native` |
| **[ruff](https://docs.astral.sh/ruff/)** | Linter e formatador do Python do projeto (`make thesis:lint:py`) |
| **[CTRF](https://ctrf.io/)** | *Common Test Report Format*: JSON simples e comum a várias ferramentas de teste. O relatório do PDF é montado a partir dele |
| **Dado, quando, então** | Jeito de escrever um teste como frase: dado uma situação, quando algo acontece, então este é o resultado |
| **IDE e `.idea`** | Editor de código ([IntelliJ](https://www.jetbrains.com/idea/), [PyCharm](https://www.jetbrains.com/pycharm/)). A pasta `.idea/runConfigurations/` traz botões de execução prontos |
| **pytest e PyMuPDF** | Executor dos testes e biblioteca que lê o PDF para medi-lo |
| **chktex e [latexindent](https://ctan.org/pkg/latexindent)** | Linter do LaTeX (`make thesis:lint:tex`) e formatador do `.tex` (`make thesis:format:tex`) |
| **[markdownlint](https://github.com/DavidAnson/markdownlint)** | Linter dos `.md` (`make thesis:lint:md`) |

## Normas e escrita acadêmica

| Termo | O que é |
| --- | --- |
| **ABNT e NBR** | Associação Brasileira de Normas Técnicas e suas normas (NBR 6023 referências, 10520 citações, 14724 trabalhos acadêmicos) |
| **Diretrizes da USP** | Documento oficial sobre como apresentar dissertações e teses; o template `abnt/generic` as implementa |
| **Pré-textuais, textuais, pós-textuais** | O que vem antes do texto (capa, resumo, sumário), o texto (capítulos) e o que vem depois (referências, apêndices) |
| **Autor-data** | Citação `(Silva, 2020)`, em oposição à numérica |
| **Citação direta, indireta e *apud*** | Transcrição literal, paráfrase e citação de um autor por meio de outro |
| **Alínea** | Item de lista rotulado `a)`, `b)` |
| **Ficha catalográfica** | Ficha com os dados bibliográficos, feita pela biblioteca da sua Unidade |
| **IA generativa** | Ferramenta que produz texto, código ou imagens a partir de instruções (chatbots, assistentes de código). O uso deve ser declarado na seção 1.5 ([uso de IA](17-generative-ai.md)) |
| **Prompt** | A instrução que você dá a uma IA generativa |
