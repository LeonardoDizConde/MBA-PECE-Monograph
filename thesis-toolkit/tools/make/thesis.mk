# Comandos do thesis-toolkit para o GNU Make. TODOS têm o prefixo "thesis:" (thesis:build:main,
# thesis:lint, thesis:update...) e "make thesis:help" mostra a lista. Nenhum alvo sem o prefixo existe,
# para não colidir com nada que o seu projeto já tenha. Este arquivo só ACRESCENTA alvos:
#   - não define .DEFAULT_GOAL (o alvo padrão do seu Makefile não muda);
#   - as variáveis começam com THESIS_;
#   - os argumentos (T=, B=, F=, O=, PDF=, REF=, IMPL=, PYTHON=) só valem quando passados na linha
#     de comando; variáveis com o mesmo nome no seu Makefile ou no ambiente são ignoradas.
#
# Como usar (escolha um):
#   1. Sem tocar no seu Makefile:   make -f thesis-toolkit/tools/make/thesis.mk thesis:build:main
#   2. Incluindo no seu Makefile:   -include thesis-toolkit/tools/make/thesis.mk
#      (o setup-root acrescenta essa linha ao Makefile que já existe, ou cria um só com ela)
# Rode sempre da raiz do repositório. Lista de comandos: make thesis:help
# Guia: thesis-toolkit/docs/guides/pt/10-build-and-ci.md

# Lê o argumento $(1) só se ele veio da linha de comando (make thesis:setup T=abnt/generic).
THESIS_ARG = $(if $(filter command line,$(origin $(1))),$($(1)))

# No Windows o interpretador se chama "python"; no Linux e no macOS, "python3".
# Para forçar outro: make PYTHON=py thesis:... ou THESIS_PYTHON=/caminho/python no ambiente.
ifeq ($(OS),Windows_NT)
THESIS_PYTHON ?= $(or $(call THESIS_ARG,PYTHON),python)
else
THESIS_PYTHON ?= $(or $(call THESIS_ARG,PYTHON),python3)
endif

# Implementação: python (padrão, se houver Python instalado) ou shell (não precisa de Python).
# Para forçar: make IMPL=shell thesis:... (ou THESIS_IMPL / DEV_IMPL no ambiente).
THESIS_IMPL ?= $(or $(call THESIS_ARG,IMPL),$(DEV_IMPL))
ifeq ($(THESIS_IMPL),)
# O teste usa o código de saída (e não a saída de erro): em alguns sh a mensagem "not found" de um
# comando inexistente escapa do redirecionamento. "&& echo ok" só imprime se o Python rodou.
ifeq ($(strip $(shell $(THESIS_PYTHON) -c "pass" >/dev/null 2>&1 && echo ok)),ok)
THESIS_IMPL := python
else
THESIS_IMPL := shell
endif
endif

ifeq ($(THESIS_IMPL),python)
THESIS_DEV = $(THESIS_PYTHON) thesis-toolkit/tools/scripts/python/dev.py
else ifeq ($(THESIS_IMPL),shell)
THESIS_DEV = sh thesis-toolkit/tools/scripts/shell/dev.sh
else
$(error IMPL='$(THESIS_IMPL)' is invalid: use python or shell)
endif

# Texto SEM acentos de propósito: o make imprime os bytes como estão, e o cmd e o
# PowerShell do Windows (página de código 850) estragariam os acentos em UTF-8.
define THESIS_HELP_TEXT

thesis-toolkit: comandos disponiveis (implementacao: $(THESIS_IMPL))

  Compilar
    make thesis:build:main          compila o thesis/main.tex e gera o PDF em thesis/output/
    make thesis:build:examples      compila os exemplos de thesis-toolkit/docs/examples/
    make thesis:build:all           compila o thesis/main.tex e os exemplos
    make thesis:build:diagrams      converte os diagramas Mermaid e BPMN em PDF
    make thesis:optimize            reduz o tamanho dos PDFs de thesis-toolkit/docs/ (F=arq.pdf O=saida.pdf)

  Qualidade
    make thesis:lint                roda todos os lints (md, tex, bib, py)
    make thesis:lint:md             Markdown        make thesis:lint:md:fix   corrige o que der
    make thesis:lint:tex            LaTeX (chktex)  make thesis:lint:bib      bibliografia (biber)
    make thesis:lint:py             Python (ruff)   make thesis:lint:py:local ruff instalado
    make thesis:format:tex          reformata os .tex
    make thesis:test:pdf            testa o PDF contra as regras da ABNT (PDF=arq.pdf)
    make thesis:test:examples       testes que valem para qualquer pagina, nos exemplos
    make thesis:docs:rules          regera a tabela de regras do guia 16 a partir dos testes

  Preparar e atualizar
    make thesis:env                 cria o thesis/.env a partir do thesis/.env.example
    make thesis:template            lista os templates (a escolha e no thesis/main.tex)
    make thesis:setup T=<template>  troca o thesis/main.tex (e o tema) pelo do template e cria o .env
    make thesis:restore B=<id>      volta o thesis/main.tex de um backup (thesis/.local/backup/)
    make thesis:update [REF=<ref>]  atualiza o thesis-toolkit (ultima release; YES=1 sem perguntar)
    make thesis:check               confere os requisitos (Docker, TeX Live, Make)
    make thesis:check:versions      confere se as versoes declaradas concordam
    make thesis:install:hooks       ativa o git hook de pre-commit
    make thesis:install:test        instala pytest e PyMuPDF (testes do PDF)
    make thesis:install:lint        instala o ruff (lint do Python no computador)

  Limpar e depurar
    make thesis:clean               remove os auxiliares do LaTeX
    make thesis:clean:all           remove tambem o thesis/.cache/
    make thesis:shell               abre um shell dentro do container (so Docker)

  Modos
    make IMPL=shell thesis:<comando>   usa a implementacao em shell (sem Python)
    make thesis:native:<comando>       usa o TeX Live instalado, sem Docker (ex.: thesis:native:build:main)
    make thesis:compose:<servico>      Docker Compose, sem instalar nada: main, examples, all,
                                       optimize, test, lint, shell (thesis-toolkit/tools/docker/compose.yaml)

  Ajuda
    make thesis:help                                         esta lista
    make thesis:help:en | thesis:help:es | thesis:help:pt    ajuda em ingles, espanhol e portugues

Guia completo: thesis-toolkit/docs/guides/pt/10-build-and-ci.md
endef

.PHONY: thesis\:help thesis\:help\:pt thesis\:help\:en thesis\:help\:es thesis\:env \
	thesis\:template thesis\:setup thesis\:restore thesis\:update thesis\:optimize \
	thesis\:build\:main thesis\:build\:examples thesis\:build\:all thesis\:build\:diagrams \
	thesis\:clean thesis\:clean\:all thesis\:format\:tex thesis\:lint thesis\:lint\:md \
	thesis\:lint\:md\:fix thesis\:lint\:tex thesis\:lint\:bib thesis\:lint\:py \
	thesis\:lint\:py\:local thesis\:test\:pdf thesis\:test\:examples thesis\:docs\:rules \
	thesis\:shell thesis\:check thesis\:check\:versions thesis\:install\:hooks \
	thesis\:install\:test thesis\:install\:lint

# $(info) imprime em qualquer sistema (cmd, PowerShell, sh), sem depender de Python nem de awk.
thesis\:help:
	$(info $(THESIS_HELP_TEXT))
	@:

thesis\:help\:pt thesis\:help\:en thesis\:help\:es:
	$(THESIS_DEV) $(patsubst thesis:%,%,$@)

thesis\:env:
	$(THESIS_DEV) env

thesis\:template:
	$(THESIS_DEV) template

thesis\:setup:
	$(THESIS_DEV) setup $(call THESIS_ARG,T)

thesis\:restore:
	$(THESIS_DEV) restore $(call THESIS_ARG,B)

thesis\:update:
	$(THESIS_DEV) update $(call THESIS_ARG,REF) $(if $(call THESIS_ARG,YES),--yes) $(if $(call THESIS_ARG,FORCE),--force)

thesis\:optimize:
	$(THESIS_DEV) optimize $(call THESIS_ARG,F) $(call THESIS_ARG,O)

thesis\:build\:main:
	$(THESIS_DEV) build:main

thesis\:build\:examples:
	$(THESIS_DEV) build:examples

thesis\:build\:all:
	$(THESIS_DEV) build:all

thesis\:build\:diagrams:
	$(THESIS_DEV) build:diagrams

thesis\:clean:
	$(THESIS_DEV) clean

thesis\:clean\:all:
	$(THESIS_DEV) clean:all

thesis\:format\:tex:
	$(THESIS_DEV) format:tex

thesis\:lint:
	$(THESIS_DEV) lint

thesis\:lint\:md:
	$(THESIS_DEV) lint:md

thesis\:lint\:md\:fix:
	$(THESIS_DEV) lint:md:fix

thesis\:lint\:tex:
	$(THESIS_DEV) lint:tex

thesis\:lint\:bib:
	$(THESIS_DEV) lint:bib

thesis\:lint\:py:
	$(THESIS_DEV) lint:py

# ruff instalado no computador (make thesis:install:lint), sem Docker.
thesis\:lint\:py\:local:
	ruff check --no-cache --config thesis-toolkit/tools/scripts/python/pyproject.toml thesis thesis-toolkit
	ruff format --no-cache --check --config thesis-toolkit/tools/scripts/python/pyproject.toml thesis thesis-toolkit

thesis\:shell:
	$(THESIS_DEV) shell

thesis\:check:
	$(THESIS_DEV) check

thesis\:check\:versions:
	$(THESIS_DEV) check:versions

thesis\:install\:hooks:
	$(THESIS_DEV) install:hooks

# Dependências do Python: só o ruff (lint no computador) e, para os testes do PDF, o
# pytest e o PyMuPDF. Compilar a monografia não exige nenhuma delas.
thesis\:install\:lint:
	$(THESIS_PYTHON) -m pip install -r thesis-toolkit/tools/scripts/python/requirements.txt

thesis\:install\:test:
	$(THESIS_PYTHON) -m pip install -r thesis-toolkit/tools/scripts/python/requirements-test.txt

# Testes de conformidade ABNT do PDF gerado (sempre em Python, qualquer IMPL).
#   make thesis:test:pdf               testa o PDF mais recente do template escolhido no main.tex
#   make thesis:test:pdf PDF=a.pdf     testa o arquivo indicado
thesis\:test\:pdf:
	$(THESIS_PYTHON) thesis-toolkit/tests/run.py --pdf-tests-only $(if $(call THESIS_ARG,PDF),--pdf $(call THESIS_ARG,PDF))

# Regenera a tabela de regras do guia 16 a partir das docstrings dos testes.
thesis\:docs\:rules:
	$(THESIS_PYTHON) thesis-toolkit/tests/rules_table.py --write

# Só as regras que valem para qualquer página (A4, fontes, tamanhos) nos exemplos.
thesis\:test\:examples:
	$(THESIS_PYTHON) thesis-toolkit/tests/run.py $(foreach f,$(wildcard thesis-toolkit/docs/examples/*/example.pdf),--pdf $(f))

# --- Docker Compose (sem instalar nada; veja thesis-toolkit/tools/docker/compose.yaml) ---------
# make thesis:compose:main | compose:examples | compose:all | compose:optimize | compose:test
#      | compose:lint | compose:shell
thesis\:compose\:%:
	docker compose -f thesis-toolkit/tools/docker/compose.yaml run --rm --build $*

# --- Ferramentas locais (TeX Live nativo, sem Docker) -------------------------
# make thesis:native:build:main, thesis:native:lint:tex, thesis:native:check ...
thesis\:native\:%:
	$(THESIS_DEV) --runner native $*
