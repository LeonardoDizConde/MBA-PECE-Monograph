# Compilação, qualidade e CI

Como rodar os alvos do Make, os lints, o hook de commit e a pipeline do [GitHub](https://github.com/). Voltar ao
[índice](README.md). Instalação: [primeiros passos](01-getting-started.md). Termos:
[glossário](14-glossary.md).

## Duas escolhas, independentes

Cada tarefa existe em **duas implementações** com os mesmos comandos e o mesmo resultado,
e roda em **dois modos**. Quem roda decide.

| Implementação | Onde | Como escolher | Precisa de |
| --- | --- | --- | --- |
| **[Python](https://www.python.org/)** (padrão) | `thesis-toolkit/tools/scripts/python/` | `make <alvo>` ou `python thesis-toolkit/tools/scripts/python/dev.py <comando>` | Python 3.9+ |
| **Shell** | `thesis-toolkit/tools/scripts/shell/dev.sh` | `make IMPL=shell <alvo>` ou `sh thesis-toolkit/tools/scripts/shell/dev.sh <comando>` | Shell POSIX (Linux, macOS, [WSL](https://learn.microsoft.com/windows/wsl/), [Git Bash](https://gitforwindows.org/)). Para quem não quer baixar o Python |

| Modo | Como | Precisa de |
| --- | --- | --- |
| **Docker** (padrão) | `make <alvo>` | Docker; nenhum [LaTeX](https://www.latex-project.org/) instalado |
| **Nativo** | `make thesis:native:<comando>`, `--runner native` ou `DEV_RUNNER=native` | [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), `chktex`, `biber`, `latexindent`; **sem Docker** |

Para não repetir `IMPL=...`, exporte `DEV_IMPL=shell` (ou `python`). O `sh thesis-toolkit/tools/scripts/dev`
e o [git](https://git-scm.com/) hook leem a mesma variável; sem ela, o launcher usa Python se existir, senão
shell. `make thesis:check` (ou `make thesis:native:check`) mostra o que falta.

As duas implementações leem as mesmas imagens e versões de
[`thesis-toolkit/tools/scripts/tools.env`](../../../tools/scripts/tools.env), geram o mesmo `thesis/.cache/env.tex` e o mesmo
PDF. `DEV_DRY_RUN=1` mostra os comandos sem executá-los, o que ajuda a comparar. A
pipeline do GitHub usa o **shell**: não instala nada.

## Comandos

`make thesis:help` **mostra a lista de comandos**. Os nomes usam `:` para agrupar
(`build:main`, `lint:md`, `install:test`). Com o modo nativo, `make thesis:native:<comando>`
(por exemplo `make thesis:native:build:main`).

**Todos os comandos têm o prefixo `thesis:`** (`make thesis:build:main`, `make thesis:lint`,
`make thesis:update`...) e moram em `thesis-toolkit/tools/make/thesis.mk`. Nenhum nome sem prefixo
existe (nada de `make build:main`), então nada colide com o que o seu projeto já tem. O
`setup-root` instala um `Makefile` só com `-include thesis-toolkit/tools/make/thesis.mk`, ou
acrescenta essa linha ao seu. Os argumentos (`T=`, `B=`, `F=`, `O=`, `PDF=`, `REF=`, `IMPL=`) só
valem quando passados na linha de comando: variáveis de mesmo nome do seu Makefile são ignoradas.
Sem tocar em Makefile: `make -f thesis-toolkit/tools/make/thesis.mk thesis:build:main`. Sem Make:
`sh thesis-toolkit/tools/scripts/dev <comando>`. Sem Python instalado, o Make escolhe sozinho a
implementação em shell (ou force com `make IMPL=shell thesis:build:main`).

| Comando | O que faz |
| --- | --- |
| `make thesis:env` | Cria o `.env` a partir do `.env.example` (nunca sobrescreve) |
| `make thesis:setup T=<template>` | Troca o `thesis/main.tex` pelo do template (`thesis-toolkit/templates/`) e cria o `.env` se não existir. Sem `T=`, abre um menu com setas. O `thesis/main.tex` anterior vai para `thesis/.local/backup/<AAAAMMDDHHMM>/` |
| `make thesis:restore B=<id>` | Volta o `thesis/main.tex` de um backup (o atual também ganha backup). Sem `B=`, abre um menu com setas |
| `make thesis:update [REF=<ref>]` | Atualiza o `thesis-toolkit/` a partir do repositório de `TOOLKIT_REPOSITORY` em `tools.env` (qualquer fork ou nome): baixa o branch, a tag ou o commit (padrão `main`), copia por cima do seu (o que só existe no seu, como templates próprios, fica), mescla a raiz e cria o que faltar em `thesis/`, que **nunca** é sobrescrita. Recusa se houver alterações não commitadas em `thesis-toolkit/` ([instalar](01-getting-started.md#instalar-o-toolkit)) |
| `make thesis:template` | Lista os templates e marca o do `thesis/main.tex`, o único lugar que o define ([templates](04-templates.md)) |
| `make thesis:optimize [F=<pdf> [O=<saida>]]` | Reduz PDFs com o Ghostscript: sem `F`, todos os de `thesis-toolkit/docs/` no lugar; com `F`, só esse arquivo ([abaixo](#tamanho-do-pdf-ghostscript)) |
| `make thesis:build:main` | Compila o `thesis/main.tex`: `latexmk` (pdflatex e `bibtexu` até estabilizar, veja `thesis-toolkit/tools/config/latexmkrc`) e Ghostscript num container só, e copia para `thesis/output/` com autor, template e data |
| `make thesis:build:all` | Compila o `thesis/main.tex` e depois os exemplos (para na primeira falha) |
| `make thesis:build:diagrams` | Converte `.mmd` ([Mermaid](https://mermaid.js.org/)) e `.bpmn` em PDF. `build:main` e `build:examples` já fazem isso ([componentes](08-components.md#diagramas-mermaid)) |
| `make thesis:build:examples` | Compila `thesis-toolkit/docs/examples/<nome>/example.pdf`. `build:main` não toca em `thesis-toolkit/docs/examples/` |
| `make thesis:test:pdf` | Testa o PDF contra regras da ABNT e mostra o relatório ([testes](16-tests-and-releases.md)). Precisa de Python e `make thesis:install:test` |
| `make thesis:test:examples` | Os mesmos testes aplicáveis a qualquer página, nos PDFs de exemplo |
| `make thesis:clean` | Remove os auxiliares do LaTeX |
| `make thesis:clean:all` | `clean` mais a remoção de `thesis/.cache/` (não mexe em `thesis/output/`) |
| `make thesis:lint` | `lint:md`, `lint:tex`, `lint:bib`, `lint:py`, `lint:sh` e `lint:ps1` |
| `make thesis:lint:sh` | `shellcheck` nos scripts em shell (`.sh`, `dev`, hook), num container |
| `make thesis:lint:ps1` | PSScriptAnalyzer nos `.ps1`; só roda se houver `pwsh` com o módulo (senão avisa e segue) |
| `make thesis:lint:md` | `markdownlint-cli2` em todo Markdown (`thesis-toolkit/tools/config/markdownlint-cli2.jsonc`) |
| `make thesis:lint:md:fix` | Corrige o que o [markdownlint](https://github.com/DavidAnson/markdownlint) sabe corrigir. Altera arquivos, por isso fica fora do `lint` |
| `make thesis:lint:tex` | `chktex` em `thesis/main.tex` e em cada `thesis-toolkit/docs/examples/*/example.tex`. Só detecta; vários avisos pedem julgamento |
| `make thesis:lint:bib` | Valida `thesis/content/ref.bib` com `biber --tool`. Sem correção automática de propósito ([citações](09-citations-and-references.md)) |
| `make thesis:lint:py` | `ruff check` e `ruff format --check` em `thesis-toolkit/tools/scripts/python/`, num container |
| `make thesis:lint:py:local` | O mesmo [ruff](https://docs.astral.sh/ruff/), instalado no computador (`make thesis:install:lint`) |
| `make thesis:format:tex` | Reformata espaços e indentação do `.tex` com o `latexindent` (indenta com espaços, pois a tabulação vazaria para o código dos `\verbatiminput`). Só formatação |
| `make thesis:shell` | Shell interativo dentro do container do TeX Live (só Docker) |
| `make thesis:check`, `make thesis:native:check` | Confere os requisitos do modo e o Make |
| `make thesis:check:versions` | Confere se o ruff tem a mesma versão em todo lugar |
| `make thesis:install:hooks` | Ativa o git hook de pre-commit |
| `make thesis:install:lint` | Instala as bibliotecas de `requirements.txt` (só o ruff, opcional) |
| `make thesis:install:test` | Instala [pytest](https://docs.pytest.org/) e [PyMuPDF](https://pymupdf.readthedocs.io/) para os testes do PDF |
| `make thesis:compose:<serviço>` | O mesmo dentro do Docker Compose, sem instalar nada: `main`, `examples`, `all`, `optimize`, `test`, `lint`, `shell` ([Docker Compose](#docker-compose)) |

Sem o Make, use os mesmos nomes: `sh thesis-toolkit/tools/scripts/dev build:main` (escolhe pela `DEV_IMPL`) ou direto
na implementação. `--help` lista tudo. O alvo `pdf` equivale a `build`.

## O que cada implementação contém

As duas têm a mesma divisão de responsabilidades: um ponto de entrada fino (leitura da
linha de comando) e **uma biblioteca por assunto**, com os mesmos nomes.

| Assunto | Python (`thesis-toolkit/tools/scripts/python/devtools/`) | Shell (`thesis-toolkit/tools/scripts/shell/lib/`) |
| --- | --- | --- |
| constantes, imagens e versões | `settings.py` | `settings.sh` |
| erro e perguntas simples | `common.py` | `common.sh` |
| executar ferramentas (Docker ou nativo), limpar `thesis/.cache` | `runner.py` | `runner.sh` |
| `.env`, variáveis de ambiente, `thesis/.cache/env.tex` | `environment.py` | `environment.sh` |
| templates e o do `thesis/main.tex` | `templates.py` | `templates.sh` |
| `.mmd` e `.bpmn` em PDF | `diagrams.py` e `bpmn_render.py` | `diagrams.sh` |
| compilar, otimizar, exemplos, limpar | `build.py` | `build.sh` |
| `format:tex` e lints | `lint.py` | `lint.sh` |
| `shell`, `check`, `install:hooks` | `setup.py` | `setup.sh` |
| `check:versions` | `versions.py` | `versions.sh` |
| entrada e subcomandos | `dev.py` e `cli.py` | `dev.sh` |

**Por que `devtools/` é um pacote.** Os módulos se importam entre si (`build` usa
`runner`, `environment` e `diagrams`), e um pacote deixa isso explícito e testável. O
`dev.py` fica de fora como ponto de entrada fino, e é o único arquivo executável. Atalhos
soltos ao lado dele (como existia o `check_versions.py`) duplicam a entrada e foram
removidos: todo comando entra por `dev.py <comando>`. Os testes ficam em
`thesis-toolkit/tests/`, fora do pacote, porque são código de verificação, não ferramenta.

**Shell compatível.** `dev.sh` e `lib/*.sh` são POSIX `sh` puro: sem recursos exclusivos
do bash (arrays, `[[ ]]`, `local`). Foram exercitados em `dash`, `bash --posix` e `sh`.
Usam só utilitários POSIX (`sed`, `awk`, `grep`, `find`, `sort`, `tr`, `wc`, `cp`, `rm`,
`mkdir`, `mktemp`, `printf`, `date`). Rodam onde houver `sh`: Linux, macOS, WSL e Git Bash,
em qualquer emulador de terminal. No Windows sem `sh` (CMD ou [PowerShell](https://learn.microsoft.com/powershell/) puros), use a
implementação em Python.

**[BPMN](https://www.bpmn.org/) sem JavaScript.** O `bpmn_render.py` desenha em Python puro (biblioteca padrão). O
shell o chama com o `python3` do container do TeX Live, então o computador não precisa de
Python no modo Docker.

Arquivos criados no container pertencem ao root. No Linux o usuário comum não os apagaria,
então a limpeza do `thesis/.cache` também roda no container. Na pipeline (`CI` definida) a
limpeza é pulada, porque a máquina é descartável.

### Lint do Python (ruff)

O `thesis-toolkit/tools/scripts/python/pyproject.toml` liga **todas** as regras do ruff e desliga só as que não
se aplicam, cada uma com o motivo. Também limita complexidade e tamanho das funções.
`make thesis:lint:py` roda `ruff check` e `ruff format --check` na imagem `ghcr.io/astral-sh/ruff`,
sem instalar nada, e faz parte do `make thesis:lint` nas duas implementações. Para o ruff no
editor: `make thesis:install:lint`, depois `make thesis:lint:py:local`.

## Versões consistentes e git hook

As imagens Docker das ferramentas (TeX Live, markdownlint, [shellcheck](https://www.shellcheck.net/), Python) ficam em
`thesis-toolkit/tools/scripts/tools.env` fixadas por **tag e digest** (`nome:tag@sha256:...`): o mesmo
`.tex` gera sempre o mesmo PDF, e uma tag movida no registro não muda o que roda. Para atualizar,
troque a tag e o digest juntos; no repositório do toolkit o [Renovate](https://docs.renovatebot.com/) abre o PR sozinho.


A versão do ruff aparece em mais de um arquivo e eles precisam concordar.
`make thesis:check:versions` compara:

| O quê | Onde |
| --- | --- |
| ruff (versão exata) | `thesis-toolkit/tools/scripts/python/requirements.txt` (`ruff==X`), `RUFF_VERSION` e a tag de `RUFF_IMAGE` em `thesis-toolkit/tools/scripts/tools.env` |

Sai com erro se divergirem. A implementação em Python também avisa (sem falhar) quando o
seu Python difere do indicado em [`.tool-versions`](../../../../.tool-versions). A pipeline roda
a conferência antes de compilar.

O **git hook** `thesis-toolkit/tools/scripts/hooks/pre-commit` roda `check:versions` e `lint` antes de cada
commit e cancela o commit se algo falhar. Ative uma vez por clone com `make thesis:install:hooks`
(configura `core.hooksPath`, **só se ele ainda não estiver definido**: se você já usa outro caminho,
como o do husky, nada é trocado e o comando mostra como chamar o hook do toolkit do seu). A implementação vem de `DEV_IMPL` e o modo de `DEV_RUNNER`.
Para pular uma vez: `git commit --no-verify`.

## Docker Compose

Para compilar e testar **sem instalar Python, Make nem TeX**, só com Docker:

```bash
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm main        # compila o thesis/main.tex
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm examples    # compila thesis-toolkit/docs/examples
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm all         # os dois
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm optimize    # reduz os PDFs de thesis-toolkit/docs/
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm test        # testes de conformidade ABNT
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm lint        # chktex e biber
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm shell       # bash no container
make thesis:compose:main                                          # atalho para o primeiro
```

A pasta [`thesis-toolkit/tools/docker/`](../../../tools/docker/README.md) tem o `Dockerfile` (imagem em dois estágios, sem
privilégios, com o TeX Live e os testes), o `compose.yaml` (um serviço por tarefa), o
`.env.example`, a configuração do hadolint e um README com variáveis, segurança e limites.
Todos os serviços rodam com sistema de arquivos somente leitura, sem capacidades extras e
**sem rede**.

- **Compose x [`make`](https://www.gnu.org/software/make/):** o `make` monta um `docker run` por ferramenta (imagens menores e
  específicas, como a do ruff, a do markdownlint e a do mermaid-cli). O Compose usa **uma**
  imagem para tudo que roda sobre TeX e Python. Escolha pelo que você já tem instalado.
- **Limite:** o Compose não renderiza Mermaid (`.mmd`), que exige Node e [Chromium](https://www.chromium.org/). O BPMN
  funciona. Documentos com `.mmd` compilam por `make thesis:build:main`.
- **Linux:** passe o seu usuário ao construir a imagem para os arquivos não virarem de root:
  `USER_UID=$(id -u) USER_GID=$(id -g) docker compose -f thesis-toolkit/tools/docker/compose.yaml build`.
- **Outros runtimes (Podman):** aceitam a mesma linha de comando. Em tese funciona; não foi
  testado e o projeto não depende disso.

## Atalhos nos editores

**[VS Code](https://code.visualstudio.com/).** `.vscode/launch.json` vira configurações do painel Executar e Depurar
(Ctrl+Shift+D): escolha uma e aperte F5. As tarefas que executam ferramentas **perguntam a
implementação e o modo**, e o terminal confirma com uma linha `[modo: ...]`.

| Escolha | Roda | Mostra |
| --- | --- | --- |
| Python ou shell, Docker | `make IMPL=<x> <alvo>` | `[modo: Python + Docker]` |
| Python ou shell, nativo | `make IMPL=<x> thesis:native:<comando>` | `[modo: Python nativo]` |

As demais (criar `.env`, conferir versões, ativar o hook) não usam container. Também há
*Abrir a pasta thesis/output/*, *Windows: conferir requisitos* e *Depurar: shell dentro do
container* (só Docker).

**[IntelliJ](https://www.jetbrains.com/idea/), [PyCharm](https://www.jetbrains.com/pycharm/) e demais IDEs da JetBrains.** `.idea/runConfigurations/` traz uma
configuração de execução para cada tarefa, que aparece na lista de execução ao abrir a
pasta. O IDE não pergunta a cada execução como o VS Code, então as variações são
configurações separadas, agrupadas por prefixo (`Thesis / Setup`, `Build`, `Lint`, `Test`, `Check`,
`Docker Compose`): por exemplo, *Thesis / Build / PDF (Python, Docker)*, *PDF (Shell, Docker)*,
*PDF (Python, native TeX Live)* e *PDF (Shell, native TeX Live)*; os arquivos se chamam
`thesis_<grupo>_<ação>.xml`, para não colidir com configurações suas. Cada uma é um comando `make`
rodando no terminal do IDE (o terminal precisa achar `make`). Só essa pasta é versionada;
o restante do `.idea/` continua ignorado.

## Tamanho do PDF (Ghostscript)

O `make` recomprime a saída do `latexmk` com o Ghostscript, que já vem na imagem do TeX
Live (`optimize_pdf` em `thesis-toolkit/tools/scripts/python/devtools/use_cases/build.py` e o passo equivalente no shell).
Para um documento quase só de texto a redução é de cerca de 65%, porque refaz o
subconjunto das muitas variantes da fonte Latin Modern que o pdflatex embute. A
predefinição (`GHOSTSCRIPT_PDF_PRESET` no Python, `GHOSTSCRIPT_PRESET` no shell) é
`/ebook` (menor) ou `/printer` (mais seguro com figuras de qualidade de impressão ou
digitalizações).

Um detalhe pouco óbvio: o Ghostscript 10 grava por padrão *streams* de referência
cruzada e, nesse modo, descarta em silêncio o dicionário `/Info` (título, autor, assunto
do `\hypersetup`). As duas implementações forçam `-dCompatibilityLevel=1.4` para manter
os metadados, ao custo de um pouco de compressão. Um teste confere isso
([testes](16-tests-and-releases.md)).

**Todo PDF gerado pelas ferramentas já sai otimizado:** o `make` (monografia) e o
`make thesis:build:examples` passam pelo Ghostscript. Para os demais PDFs de `thesis-toolkit/docs/` (referências,
anexos, exportações do Markdown PDF), rode `make thesis:optimize`. Sem argumentos, ele
otimiza **no lugar** todo PDF de `thesis-toolkit/docs/` e só substitui o original se o resultado for
menor, mostrando o antes e o depois de cada um. Para um arquivo só:
`make thesis:optimize F=thesis-toolkit/docs/rascunho.pdf [O=saida.pdf]`; sem `O`, grava
`<nome>-optimized.pdf` ao lado. O arquivo precisa estar dentro do repositório, porque no
Docker só ele é visível.

## Pipeline do GitHub

Dois workflows em `.github/workflows/`:

| Workflow | Quando roda | Testes de conformidade |
| --- | --- | --- |
| `thesis-build-pdf.yml` | Manual (Actions, Thesis: Build PDF, Run workflow), **pull request do dono do repositório** que muda texto, `thesis-toolkit/latex/`, `templates/`, `tools/` ou `tests/`, ou uma tag que você envia. **Não** roda em push na `main`/merge | No disparo manual, mostram o relatório **sem bloquear**. No PR (relatório como comentário) e na tag, **bloqueiam**. O campo `template` só aceita nomes de templates que existem |
| `thesis-build-pdf.yml` (tag `v*`) | Você envia uma tag `v*` (`git tag v1.0.0 && git push origin v1.0.0`) | Compila o template do `thesis/main.tex`, **bloqueia** se algum teste falhar e, passando, publica a release da **sua tese** (zip, tar.gz, PDF, relatório e `SHA256SUMS`; [testes e releases](16-tests-and-releases.md)) |
| `toolkit-release.yml` | Só no repositório do toolkit: tag `v*` | Roda a suíte do toolkit e publica a release do **toolkit** (`thesis-toolkit-<tag>.zip/.tar.gz` + `SHA256SUMS`). É a "última release" que `make thesis:update` baixa. **Não é distribuído** |

Passos para o `thesis-build-pdf.yml`:

1. Em **Settings, Secrets and variables, Actions, Variables**, crie as variáveis do seu
   trabalho com os nomes do [`.env.example`](../../../../thesis/.env.example): `AUTHOR`, `YEAR`,
   `TITLE`, `UNIVERSITY`, `SCHOOL`, `PROGRAM`, `ADVISOR`, `AREA`, `LOCAL` e `VERSION`.
   Elas viram variáveis de ambiente do job, que o `thesis-toolkit/tools/scripts/shell/dev.sh` lê com
   prioridade sobre o `.env.example`
   ([metadados](05-metadata-env.md#variáveis-de-ambiente-pipeline)). Variável vazia usa o
   texto de exemplo. Se preferir, escreva os valores no bloco `env:` do workflow.
2. Em **Actions, Thesis: Build PDF, Run workflow**. O campo `template` vem como `current`: o do
   `thesis/main.tex` (o padrão do toolkit é o `abnt/generic`). Só aqui dá para pedir outro (`all` ou um nome).
3. Ao terminar, baixe o PDF em **Artifacts**.

Os artefatos vivem **um dia** e somem, então nada acumula no repositório nem na cota. Em
pull request do dono e tag, a pipeline compila **só** o template do `thesis/main.tex`
([templates](04-templates.md)); os demais templates são conferidos estaticamente pelos testes do toolkit.

### Por que a pipeline é rápida

O tempo é dominado pela instalação do TeX Live e pela compilação. A pipeline roda **nativa, sem
Docker** (`DEV_RUNNER=native`) e corta o resto:

- **sem `setup-*` na compilação:** usa o shell, então não instala Python (o
  `ubuntu-latest` já traz `sh` e `node`);
- **ferramentas instaladas no runner:** TeX Live e Ghostscript pelo `apt`, e o mermaid-cli pelo
  `npm`, na versão da tag de `MERMAID_IMAGE` em `tools.env`. O Mermaid e o BPMN rodam em paralelo;
- **logs fora do terminal:** a saída das ferramentas vai para `thesis/.local/logs/`
  (artefato `build-log-<template>`); o terminal mostra só as etapas e, se algo falhar, o final do log;
- **sem limpeza:** com `CI` definida, o `thesis/.cache` não é apagado;
- **artefato sem recompressão** (`compression-level: 0`), pois o PDF já é comprimido;
- **só o necessário:** sem `.mmd` nem `.bpmn`, a imagem do mermaid-cli nem é baixada;
- **testes fora do caminho crítico:** o job `validate` roda depois do `build` e não
  bloqueia a geração do PDF, que já está disponível quando o `build` termina.
