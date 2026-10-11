# Docker

Compilar, otimizar e testar a monografia só com Docker, sem instalar Python, Make nem TeX.
Voltar ao [README principal](../../../README.md). Guia completo:
[compilação e CI](../../docs/guides/pt/10-build-and-ci.md#docker-compose).

## Conteúdo

| Arquivo | Para quê |
| --- | --- |
| `Dockerfile` | Imagem `thesis-tools`: TeX Live, Ghostscript, pytest e PyMuPDF, rodando sem privilégios |
| `compose.yaml` | Um serviço por tarefa sobre essa imagem |
| `Dockerfile.dockerignore` | Contexto de build mínimo (só o arquivo de dependências dos testes entra) |
| `.env.example` | Variáveis do Compose (`TEXLIVE_IMAGE`, `IMAGE_TAG`, `USER_UID`, `USER_GID`). Copie para `.env` |
| `hadolint.yaml` | Regras do linter de Dockerfile |

## Uso

Da raiz do repositório:

```bash
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm main        # compila o thesis/main.tex
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm examples    # compila thesis-toolkit/docs/examples
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm all         # os dois
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm optimize    # reduz os PDFs de thesis-toolkit/docs/
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm test        # testes de conformidade ABNT
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm lint        # chktex e biber
docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm shell       # bash dentro do container
```

Com Make: `make thesis:compose:main`, `compose:examples`, `compose:all`, `compose:optimize`,
`compose:test`, `compose:lint`, `compose:shell`. O primeiro uso constrói a imagem; os
seguintes reaproveitam o cache.

O `thesis/.env` e o `thesis/main.tex` valem como sempre: o repositório é montado em `/work`.

## Variáveis

Copie `thesis-toolkit/tools/docker/.env.example` para `thesis-toolkit/tools/docker/.env` (o Compose o lê sozinho).

| Variável | Padrão | Para quê |
| --- | --- | --- |
| `TEXLIVE_IMAGE` | `texlive/texlive:latest@sha256:…` (fixada) | Imagem base. Mantenha igual à de `thesis-toolkit/tools/scripts/tools.env` |
| `IMAGE_TAG` | `local` | Etiqueta da imagem gerada (`thesis-tools:<etiqueta>`) |
| `USER_UID`, `USER_GID` | `1000` | Dono dos arquivos gravados em `/work`. Em Linux use `$(id -u)` e `$(id -g)`; em Windows e macOS deixe o padrão |

Em Linux, depois de mudar o UID, reconstrua: `docker compose -f thesis-toolkit/tools/docker/compose.yaml build`.

## Segurança

Todos os serviços herdam as mesmas restrições (âncora `x-tool` no `compose.yaml`):

- usuário `monograph`, sem privilégios de administrador;
- sistema de arquivos do container somente leitura; só `/work` (o repositório) e `/tmp`
  (memória) aceitam gravação;
- `cap_drop: ALL` e `no-new-privileges`: sem capacidades extras do Linux;
- `network_mode: none`: compilar e testar não usam rede, então o container não tem nenhuma;
- `init: true`: um processo init limpa processos zumbis.

## O que a imagem não faz

- **Mermaid:** o `mmdc` (mermaid-cli) precisa de Node e de um Chromium, que não vão nesta
  imagem para ela continuar pequena. Documentos com `.mmd` compilam por `make thesis:build:main`
  (que usa a imagem do mermaid-cli) e não pelo Compose. O BPMN funciona, pois é Python puro.
- **lint:md e lint:py:** usam imagens próprias (markdownlint e ruff). Rode por `make`.

## Boas práticas e verificação

- A imagem base é fixada por etiqueta em `thesis-toolkit/tools/scripts/tools.env`; troque lá e aqui juntos.
- `hadolint` confere o `Dockerfile`:
  `MSYS_NO_PATHCONV=1 docker run --rm -v "$(pwd -W 2>/dev/null || pwd):/work" -w /work hadolint/hadolint hadolint --config thesis-toolkit/tools/docker/hadolint.yaml thesis-toolkit/tools/docker/Dockerfile`.
  No Git Bash e no Cmder, `-v "$PWD:/work"` faz o Git Bash converter o caminho e o Docker criar uma
  pasta vazia `<repositório>;C` ao lado do repositório; o `MSYS_NO_PATHCONV=1` com `pwd -W` evita isso.
- `docker compose -f thesis-toolkit/tools/docker/compose.yaml config` valida o `compose.yaml` e mostra o resultado
  já interpolado.

## Outros runtimes de container

O Podman aceita a mesma linha de comando do Docker (`podman compose`, ou o pacote
`podman-docker`, que cria o comando `docker`). Em tese o Compose acima roda nele. Não foi
testado aqui, e o projeto não depende disso.
