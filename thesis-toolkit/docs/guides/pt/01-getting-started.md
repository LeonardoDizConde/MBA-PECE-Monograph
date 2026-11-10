# Primeiros passos

Objetivo: instalar o mínimo e gerar o primeiro PDF. Depois, leia o
[tutorial](02-tutorial.md). Dúvida sobre um termo (Docker, container, PATH,
compilar)? Veja o [glossário](14-glossary.md). Ainda em dúvida entre [Word](https://www.microsoft.com/microsoft-365/word) e LaTeX?
Leia [por que LaTeX](00-why-latex.md). Voltar ao [índice](README.md).

## O que instalar

Você precisa de duas coisas, e de uma terceira se quiser.

1. **Docker.** Ele roda o LaTeX dentro de um container (uma caixa isolada), então você
   não instala LaTeX nem MiKTeX. Instale o
   [Docker Desktop](https://docs.docker.com/desktop/) (Windows, macOS) ou o
   [Docker Engine](https://docs.docker.com/engine/install/) (Linux). Abra o Docker e
   teste com `docker run hello-world`. No Linux, adicione seu usuário ao grupo `docker`
   ([passos](https://docs.docker.com/engine/install/linux-postinstall/)) para o [`make`](https://www.gnu.org/software/make/)
   não pedir `sudo`.
2. **[Python](https://www.python.org/) ou um shell.** São as duas linguagens em que os comandos foram escritos, com
   o mesmo resultado. Escolha uma:
   - **shell** (`thesis-toolkit/tools/scripts/shell`): para quem não quer baixar o Python. Exige um shell
     POSIX (Linux, macOS, [WSL](https://learn.microsoft.com/windows/wsl/) ou [Git Bash](https://gitforwindows.org/) no Windows) e nada mais. É o mais rápido de
     preparar e o usado pela pipeline do [GitHub](https://github.com/);
   - **Python** (`thesis-toolkit/tools/scripts/python`, padrão do `make`): só a biblioteca padrão, versão 3.9
     ou mais nova. A versão indicada está em [`.tool-versions`](../../../../.tool-versions).
3. **GNU Make (opcional).** Atalho para digitar menos: `make` em vez de um comando
   longo. macOS e Linux costumam ter. Windows: `choco install make`,
   `scoop install make` ou `winget install ezwinports.make`. Sem Make, use
   `sh thesis-toolkit/tools/scripts/dev <comando>`.

Confira tudo com `make thesis:check` (ou `sh thesis-toolkit/tools/scripts/dev check`). No Windows,
`scripts\windows-check.bat` faz o mesmo sem exigir linguagem nenhuma.

## Escolher shell ou Python

```bash
make IMPL=shell thesis:build:main     # shell, sem Python
export DEV_IMPL=shell   # fixa a escolha neste terminal e no git hook
make thesis:build:main
```

Sem a variável, o `make` usa Python. O `sh thesis-toolkit/tools/scripts/dev` usa Python se existir e, senão,
shell. Detalhes em [compilação e CI](10-build-and-ci.md).

## Sem Docker: TeX Live no computador

Se você já tem [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), `chktex`, `biber` e `latexindent`, rode sem
container:

```bash
make thesis:native:build:main              # ou --runner native, ou DEV_RUNNER=native
make thesis:native:check            # lista o que falta
```

Para os lints de Markdown e Python, o modo nativo usa `markdownlint-cli2` e `ruff`
instalados. Para diagramas [Mermaid](https://mermaid.js.org/), usa `mmdc`. O [BPMN](https://www.bpmn.org/) só precisa de `python3` (o
desenhista é Python puro). Todos são opcionais.

Não quer instalar nada? Compile no GitHub: veja
[compilação e CI](10-build-and-ci.md#pipeline-do-github).

## Só com Docker Compose

Se você já tem o Docker e não quer instalar Python, Make nem nada, o Compose faz tudo:

```bash
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm main       # gera o PDF
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm test       # testes de conformidade ABNT
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm shell      # bash dentro do container
make thesis:compose:main                                          # o mesmo, com Make
```

A imagem (`thesis-toolkit/tools/docker/Dockerfile`) parte do TeX Live e acrescenta [pytest](https://docs.pytest.org/) e [PyMuPDF](https://pymupdf.readthedocs.io/).
Detalhes em [compilação e CI](10-build-and-ci.md#docker-compose).

## A versão certa do Python

Só importa para a implementação em Python. O projeto fixa a versão em `.tool-versions`.
Qualquer 3.9 ou mais novo funciona; `make thesis:check:versions` avisa se a sua for outra.

| Ferramenta | Para quê | Comando |
| --- | --- | --- |
| [mise](https://mise.jdx.dev/) | Recomendada. Lê o `.tool-versions` | `mise install` |
| [asdf](https://asdf-vm.com/) | Criou o formato; Linux e macOS | `asdf plugin add python && asdf install` |
| [vfox](https://vfox.dev/) | Multiplataforma, boa no Windows | `vfox add python && vfox install` |

Alternativas só de Python: [pyenv](https://github.com/pyenv/pyenv) (Windows:
[pyenv-win](https://github.com/pyenv-win/pyenv-win)), [uv](https://docs.astral.sh/uv/)
ou o [instalador oficial](https://www.python.org/downloads/). O pyenv lê o
`.python-version`, que o projeto não traz: rode `pyenv local <versão>`.

## Instalar o toolkit

O toolkit é a pasta `thesis-toolkit/`. A pasta do trabalho, `thesis/`, **nasce dele**, e os poucos
arquivos que ferramentas e IDEs exigem na raiz (`.vscode/`, `Makefile`...) são instalados pelo
`setup-root`. Há dois cenários.

### Em um projeto zerado

1. Crie o repositório a partir deste (botão *Use this template*, no GitHub), faça um fork ou clone.
2. Na raiz, rode o `setup-root` (uma vez):

   ```bash
   sh thesis-toolkit/tools/scripts/setup-root.sh        # Linux, macOS, Git Bash
   thesis-toolkit\tools\scripts\setup-root.bat          # Windows (ou setup-root.ps1, no PowerShell)
   ```

   Ele instala na raiz `.github/workflows/`, `.vscode/`, `.idea/runConfigurations/`, `Makefile`,
   `.tool-versions` e `.vfox.toml`, e cria `thesis/` (`content/`, `assets/`, `.env.example`,
   `.gitignore` e o `main.tex` do template `abnt/generic`). Não precisa de Python: sem ele o script usa o
   Docker, e sem os dois só deixa de mesclar arquivos que já existem.
3. Escolha o template e preencha seus dados: `make thesis:setup T=<template>`, edite `thesis/.env` e rode
   `make thesis:build:main` ([primeira compilação](#primeira-compilação)).

### Em um projeto que já existe

Para quem já tem um repositório (código, outros documentos, talvez `Makefile`, `.vscode/` e
`.idea/` próprios) e quer acrescentar a monografia nele.

1. **Traga a pasta `thesis-toolkit/`** para a raiz do seu repositório. Três formas:
   - copiar a pasta (baixe o ZIP de uma *release* ou do repositório);
   - `git subtree add --prefix=thesis-toolkit <url-do-toolkit> main --squash` (atualiza depois com
     `git subtree pull`);
   - submódulo: `git submodule add <url-do-toolkit> thesis-toolkit`.
2. **Veja o que vai acontecer, sem gravar nada:**

   ```bash
   sh thesis-toolkit/tools/scripts/setup-root.sh --dry-run     # Windows: setup-root.ps1 -DryRun
   ```

3. **Rode sem `--dry-run`.** Nada do que você já tem é sobrescrito:

   | O que já existe na raiz | O que o `setup-root` faz |
   | --- | --- |
   | `Makefile` (ou `GNUmakefile`) | **Não é sobrescrito.** Ganha só uma linha no fim: `-include thesis-toolkit/tools/make/thesis.mk`. Os comandos do toolkit têm o prefixo `thesis:` (`make thesis:build:main`), então não colidem com os seus alvos, e o seu alvo padrão não muda |
   | `.vscode/settings.json`, `launch.json`, `extensions.json` | **Mescla**: acrescenta só as chaves, configurações (por `name`) e extensões que faltam. Os seus valores e comentários ficam |
   | `.idea/` | Só acrescenta os `runConfigurations/` novos (nomes `thesis_*.xml`, para não colidir com os seus). Um arquivo de mesmo nome e conteúdo diferente é **mantido** sem perguntar; nenhum outro arquivo do `.idea/` é tocado |
   | `.gitignore`, `.gitattributes` | **Não são tocados.** As regras do toolkit moram em arquivos próprios, que o [Git](https://git-scm.com/) lê por pasta: `thesis-toolkit/.gitignore`, `thesis-toolkit/.gitattributes` e `thesis/.gitignore` |
   | `.tool-versions`, `.vfox.toml`, `.github/workflows/` | Se não existe, instala. Se existe e difere, **pergunta** (sem terminal, mantém o seu) |
   | `thesis/` | Cria só o que falta; nenhum arquivo existente é sobrescrito. Se `thesis/` já existe e **não** parece uma tese deste toolkit (tem arquivos, mas nem `main.tex` nem `.env.example`), **pergunta** antes de criar qualquer coisa nela; sem terminal, não cria nada (`--force` cria) |

   O `CONTRIBUTING.md`, o `CODE_OF_CONDUCT.md` e o modelo de pull request são só deste repositório
   e **não** são instalados.

   **Sem Python?** A mesclagem dos `.vscode/*.json` roda dentro do Docker (imagem `python:3.13-alpine`
   de `thesis-toolkit/tools/scripts/tools.env`): o contêiner roda **sem rede** e sem privilégios, enxerga a raiz **somente leitura** e só
   devolve o resultado, que o script grava no arquivo de destino. Sem Python e sem Docker, o
   arquivo é mantido como está (o script avisa) e você o junta à mão.

   Com `--force` (`-Force`), tudo o que difere é sobrescrito, **exceto o seu Makefile**: use só
   para atualizar o que veio do toolkit.
4. **Não quer editar o seu Makefile?** Use o do toolkit sem incluí-lo:
   `make -f thesis-toolkit/tools/make/thesis.mk thesis:build:main`. E todos os comandos existem
   também sem o Make: `sh thesis-toolkit/tools/scripts/dev build:main`.
5. **Já tem uma monografia em LaTeX?** Copie os capítulos para `thesis/content/chapters/`, a
   bibliografia para `thesis/content/ref.bib` e as figuras para `thesis/assets/`; depois
   `make thesis:setup T=<template>` e ajuste os `\input` do `thesis/main.tex`.
6. **Atualizar o toolkit:** `make thesis:update` (ou `make thesis:update REF=<release|branch|commit>`;
   sem `REF`, usa a **última release**). Ele mostra o que muda, **pede confirmação**
   (`YES=1` ou `--yes` dispensa; sem terminal é obrigatório), guarda os arquivos substituídos em
   `thesis/.local/backup/toolkit-<AAAAMMDDHHMM>/` e baixa o toolkit do repositório de `TOOLKIT_REPOSITORY`
   (`thesis-toolkit/tools/scripts/tools.env`; `--repo DONO/REPO` ou `THESIS_TOOLKIT_REPOSITORY` trocam),
   copia por cima do `thesis-toolkit/` (templates que só existem no seu ficam), roda o `setup-root`
   em modo seguro e **não toca no seu `thesis/`**. Recusa se houver alterações não commitadas em
   `thesis-toolkit/`; veja antes com `DEV_DRY_RUN=1 make thesis:update`. Sem Make:
   `sh thesis-toolkit/tools/scripts/update.sh` (Windows: `update.ps1`).
7. **Remover:** apague `thesis-toolkit/` e os arquivos que o `--dry-run` listou como `[novo]`; do
   seu Makefile, apague a linha `-include thesis-toolkit/...` (o `-include` já não quebra o `make`
   se a pasta sumir). Nas mesclagens do `.vscode/`, as configurações do toolkit têm `name` com
   prefixo numérico (`1.` a `13.`).

> **Todos os comandos do toolkit têm o prefixo `thesis:`** (`make thesis:help`, `make thesis:build:main`,
> `make thesis:update`...), em projeto zerado ou não: nada colide com o que o seu projeto já tem.
> `make thesis:help` lista os comandos.

## Primeira compilação

```bash
sh thesis-toolkit/tools/scripts/setup-root.sh   # uma vez: raiz e pasta thesis/ (Windows: thesis-toolkit\tools\scripts\setup-root.bat)
make thesis:setup T=pucsp/computer-science   # troca o thesis/main.tex pelo do template e cria o .env
# edite o .env com os seus dados (veja 05-metadata-env.md)
make thesis:build:main                 # gera thesis/output/Monograph_<Autor>_<template>_<data-hora>.pdf
```

`make thesis:setup` sem `T=` lista os templates. Ele **sobrescreve o `thesis/main.tex`** (o anterior fica em
`thesis/.local/backup/<AAAAMMDDHHMM>/`, veja `make thesis:restore`) e cria o `.env` já com os dados da instituição; um `.env` que já existe
nunca é tocado. Prefere fazer à mão? `make thesis:env` cria o `.env` a partir do `.env.example` e você
escolhe o template em `\newcommand{\templatename}{...}` no `thesis/main.tex`
([setup e mains de exemplo](04-templates.md#ponto-de-partida-make-setup)).

A primeira execução baixa a imagem do TeX Live (alguns GB). As seguintes usam o cache
do Docker. Escreva o texto em `thesis/content/` ([estrutura](03-structure.md)).

## Windows

A implementação em Python dispensa Git Bash e WSL; a de shell exige um deles.

| Mensagem | Causa e solução |
| --- | --- |
| "o comando 'docker' não foi encontrado" | Docker não instalado ou fora do `PATH`. Instale e reabra o terminal |
| "Cannot connect to the Docker daemon" ou pipe não encontrado | Docker Desktop fechado. Abra e tente de novo |
| "could not be found in this WSL 2 distro" | Integração com WSL desligada. Docker Desktop, Settings, Resources, WSL Integration, habilite a distro |
| Make não encontrado | É opcional. Use `python thesis-toolkit/tools/scripts/python/dev.py <comando>` |
| Aviso de versão do Python | Só informa que a sua difere da indicada |

No Windows o Python se chama `python` (Linux e macOS: `python3`). O Makefile escolhe e
aceita `make PYTHON=py thesis:build:main` (ou `THESIS_PYTHON`) para forçar outro.

## Antes de entregar

- Preencha todo `[PLACEHOLDER ENTRE COLCHETES]` do `.env`. O `TITLE` usa maiúscula só na
  primeira letra, nos nomes próprios e nos científicos (Diretrizes 3.1.2.1.4-b).
- Para sumirem as notas `\pendencia{}`, troque a linha do `todonotes` em
  `thesis-toolkit/latex/packages.tex` por `\usepackage[disable]{todonotes}`.
- Defina `VERSION="Corrigida"` no `.env` se for a versão pós-defesa.
- Peça à biblioteca da sua Unidade a ficha catalográfica e troque o placeholder em
  `thesis/content/front-matter/CatalogCard.tex`.
- Escreva a seção 1.5 da introdução (uso de IA generativa), mesmo que seja para dizer que
  não usou.
- Rode `make thesis:test:pdf` para conferir o PDF contra as regras da ABNT
  ([testes](16-tests-and-releases.md)).
- `thesis-toolkit/docs/` e `thesis-toolkit/docs/examples/` não fazem parte da monografia: não os entregue.
