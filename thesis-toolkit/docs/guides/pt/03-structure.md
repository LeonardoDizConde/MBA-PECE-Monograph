# Estrutura do projeto

Onde fica cada coisa. Voltar ao [índice](README.md). Para o passo a passo, veja o
[tutorial](02-tutorial.md).

## A regra de bolso

- **Tudo o que é seu fica em `thesis/`**: o texto (`thesis/content/`), os dados (`thesis/.env`), o
  template escolhido (`thesis/main.tex`), as imagens (`thesis/assets/`) e os PDFs gerados
  (`thesis/output/`).
- **Tudo o que é do toolkit fica em `thesis-toolkit/`**: [LaTeX](https://www.latex-project.org/) comum, templates, ferramentas,
  testes e documentação. Você só mexe ali se quiser mudar o comportamento do repositório.
- **A raiz guarda só essas duas pastas** e os arquivos que [Git](https://git-scm.com/), IDEs e [`make`](https://www.gnu.org/software/make/) exigem (instalados
  por `setup-root`, veja abaixo).

## Pastas

| Caminho | O que é |
| --- | --- |
| `thesis/main.tex` | Ponto de entrada. Carrega `thesis-toolkit/latex/`, define o template e ordena os elementos |
| `thesis/.env` | Seus dados. Fica fora do Git ([metadados](05-metadata-env.md)) |
| `thesis/content/` | **O que você escreve**: capítulos, pré-textuais, pós-textuais e `ref.bib` |
| `thesis/assets/` | Imagens e diagramas (`thesis/assets/diagrams/`: `.mmd` [Mermaid](https://mermaid.js.org/) e `.bpmn` [BPMN](https://www.bpmn.org/)) |
| `thesis/output/` | PDFs finais. Fora do Git |
| `thesis-toolkit/latex/` | O LaTeX comum: pacotes, página, metadados, seletor de template e `components/` (figura, tabela, citação...) |
| `thesis-toolkit/templates/` | Um template por instituição, com seu `main.tex` e `.env` de partida ([templates](04-templates.md)) |
| `thesis-toolkit/tools/scripts/` | Ferramentas por trás dos alvos do Make: `python/` (pacote `devtools/`) e `shell/` (`dev.sh` e `lib/`), com os mesmos comandos, organizados em casos de uso, portas e adaptadores; `help/`, `hooks/`, `tools.env`, o launcher `dev` e o `setup-root` ([compilação e CI](10-build-and-ci.md)) |
| `thesis-toolkit/tools/docker/` | `Dockerfile` e `compose.yaml`: compilar, testar e abrir um shell só com [Docker](https://www.docker.com/) ([compilação e CI](10-build-and-ci.md#docker-compose)) |
| `thesis-toolkit/tools/config/` | Configuração das ferramentas: `latexmkrc`, `latexindent.yaml`, `markdownlint-cli2.jsonc` |
| `thesis-toolkit/tests/` | Testes de conformidade do PDF (ABNT) e das ferramentas ([testes](16-tests-and-releases.md)) |
| `thesis-toolkit/docs/` | Documentação: guias em `pt/` (fonte), `en/` e `es/` (mesma numeração), `reference/` (diretrizes e evidências), `templates/` (modelos [Word](https://www.microsoft.com/microsoft-365/word) e CSS) e `examples/`, uma demonstração compilável por componente (`make thesis:build:examples`) |
| `thesis-toolkit/starter/` | Molde da pasta `thesis/` (`content/`, `assets/`, `.env.example`). `setup-root`, `make thesis:setup` e `make thesis:env` criam `thesis/` a partir dele, sem sobrescrever nada |
| `thesis-toolkit/repo-files/` | Fonte dos arquivos da raiz (`.github/workflows/`, `.vscode/`, `.idea/`, `Makefile`, `.tool-versions`, `.vfox.toml`; sem `.gitignore`/`.gitattributes`: as regras ficam em `thesis-toolkit/` e `thesis/`), instalados na raiz por `setup-root.sh` (Linux/macOS) ou `setup-root.ps1`/`.bat` (Windows) |
| `thesis-toolkit/LICENSE` | Licença do toolkit (0BSD: edição e redistribuição livres, sem compromisso do autor). Não é a licença do seu trabalho |
| `.github/workflows/` | Pipelines: gerar o PDF (do template do `thesis/main.tex`) e validá-lo e criar releases ([compilação e CI](10-build-and-ci.md#pipeline-do-github)) |
| `.vscode/`, `.idea/runConfigurations/` | Atalhos de execução para o [VS Code](https://code.visualstudio.com/) e para os IDEs da JetBrains ([IntelliJ](https://www.jetbrains.com/idea/), [PyCharm](https://www.jetbrains.com/pycharm/)) |

Os arquivos da raiz (`Makefile`, `.tool-versions`, `.github/` e demais) vêm de
`thesis-toolkit/repo-files/`. Rode uma vez `sh thesis-toolkit/tools/scripts/setup-root.sh` (ou
`thesis-toolkit\tools\scripts\setup-root.bat`, no Windows); o mesmo script cria a `thesis/`.
O modelo dos seus dados é o [`thesis/.env.example`](../../../../thesis/.env.example).

## `thesis-toolkit/latex/` e `thesis-toolkit/templates/`

O LaTeX do toolkit fica em `latex/`: os arquivos de preâmbulo na raiz da pasta e os componentes em
`latex/components/`, agrupados por assunto ([arquitetura](18-architecture.md)).

| Pasta ou arquivo | Função |
| --- | --- |
| `thesis-toolkit/latex/packages.tex` | Todo `\usepackage` num lugar só |
| `thesis-toolkit/latex/page-template.tex` | Fontes, títulos, legendas, espaçamento ([layout](07-layout-and-typography.md)) |
| `thesis-toolkit/latex/components.tex` | Só liga, com `\input`, os componentes de `components/` |
| `thesis-toolkit/latex/template.tex` | Seletor de template e os ganchos que ele pode sobrescrever |
| `thesis-toolkit/latex/env.tex`, `thesis-toolkit/latex/metadata.tex` | Ponte do `.env` para o [abnTeX2](https://www.abntex.net.br/) |
| `thesis-toolkit/latex/components/front-matter/` | Folha de rosto (`front-page.tex`) e palavras-chave (`keywords.tex`) ([pré-textuais](06-front-matter.md)) |
| `thesis-toolkit/latex/components/illustrations/` | Figura, tabela, quadro, algoritmo, diagrama (Mermaid e BPMN) e tabela com grade (`grid.tex`) ([componentes](08-components.md)) |
| `thesis-toolkit/latex/components/citations-and-references/` | Citação longa (`quotation.tex`) e a lista de referências (`references.tex`) ([citações](09-citations-and-references.md)) |
| `thesis-toolkit/latex/components/todo.tex` | Notas de rascunho (`\todo`) |
| `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/` | Um curso por pasta, dividido por tipo de arquivo: `tex/` (`template.tex`, `main.tex`), `env/` (`starter.env`), `meta/` (`template.meta`), `css/` (`theme.css`) e `word/` (`model.docx`) |

## `thesis/content/` e os elementos da ABNT (Diretrizes 3.1)

Ordem no `thesis/main.tex`, com o arquivo de cada elemento:

| Elemento | Seção | Arquivo |
| --- | --- | --- |
| Capa | 3.1.1.1 | gerada pelo abntex2 a partir dos metadados |
| Folha de rosto | 3.1.2.1.1 | gerada (`thesis-toolkit/latex/components/front-matter/front-page.tex`) |
| Ficha catalográfica e autorização | 3.1.2.1.2 | `front-matter/CatalogCard.tex` |
| Errata (opcional; a "Versão Corrigida" a substitui) | 3.1.2.1.3 | `front-matter/Errata.tex` |
| Folha de aprovação | 3.1.2.1.4 | `front-matter/ApprovalSheet.tex` |
| Dedicatória (sem título) | 3.1.2.1.5 | `front-matter/Dedication.tex` |
| Agradecimentos | 3.1.2.1.6 | `front-matter/Acknowledgements.tex` |
| Epígrafe (sem título) | 3.1.2.1.7 | `front-matter/Epigraph.tex` |
| Resumo e Abstract | 3.1.2.1.8 e 3.1.2.1.9 | `front-matter/AbstractPortuguese.tex`, `AbstractEnglish.tex` |
| Listas e Sumário | 3.1.2.1.10 e 3.1.2.1.11 | `thesis/main.tex` (as listas estão comentadas; ligue as que passam de 5 itens) |
| Introdução até Considerações Finais | 3.1.2.2 | `chapters/01-introduction` até `05-final-considerations` |
| Referências | 3.1.2.3.1 | `ref.bib` |
| Glossário | 3.1.2.3.2 | `back-matter/Glossary.tex` |
| Apêndice e Anexo | 3.1.2.3.3 e 3.1.2.3.4 | `back-matter/Appendix.tex`, `Annex.tex` |
| Índice | 3.1.2.3.5 | `back-matter/Index.tex` |

A introdução tem seis seções: 1.1 Motivações, 1.2 Objetivo, 1.3 Justificativas,
1.4 Método de Pesquisa, **1.5 Uso de Inteligência Artificial (IA) Generativa** e
1.6 Estrutura do Trabalho ([uso de IA](17-generative-ai.md)).

Elementos opcionais estão comentados no `thesis/main.tex`: tire o `%` do `\input` para usar.
Os capítulos são ordenados pelo prefixo da pasta; para adicionar um, crie a pasta e o
`\input`.

As demonstrações das regras (numeração, listas, equações, figuras, tabelas, quadros,
algoritmos, notas, citações, diagramas) ficam em `thesis-toolkit/docs/examples/`, não no texto.
`make thesis:build:examples` gera um PDF de 2 páginas para cada uma.
