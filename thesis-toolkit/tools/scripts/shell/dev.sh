#!/bin/sh
# Ferramentas de desenvolvimento em SHELL (POSIX sh): compila, valida e configura
# o trabalho acadêmico. Mesmos comandos da versão em Python (thesis-toolkit/tools/scripts/python); o shell é para
# quem não quer instalar o Python (veja o Makefile e o README).
#
# Uso:  sh thesis-toolkit/tools/scripts/shell/dev.sh [--runner docker|native] <comando> [argumento]
#       (sem argumentos, lista os comandos)
#
# Este arquivo só lê a linha de comando e despacha. A lógica está em lib/, organizada como o
# pacote thesis-toolkit/tools/scripts/python/devtools/ (Clean Architecture: o de dentro não conhece o de fora):
#
#   settings.sh, common.sh   núcleo: constantes, imagens e versões (tools.env), fail e perguntas
#   ports/runner.sh          run_tool: o contrato para rodar ferramentas (Docker ou nativas)
#   adapters/menu.sh         menu de terminal com setas
#   use_cases/               um arquivo por tarefa: environment (.env e env.tex), templates,
#                            backups (restore), scaffold (setup), diagrams, build, lint, setup
#                            (shell, check, hooks) e versions
#
# Compatibilidade: só usa o que o POSIX garante (sh, sed, awk, grep, find, sort, tr, wc,
# cp, mv, rm, mkdir, mktemp, printf, date, basename e dirname). Funciona em Linux, macOS,
# WSL e Git Bash, em qualquer terminal que consiga rodar "sh". No Windows sem sh (CMD ou
# PowerShell puros), use a implementação em Python.
#
# Requisitos: Docker (ou, no modo nativo, TeX Live). Nenhum Python é preciso no modo Docker.
# Com --runner native (ou DEV_RUNNER=native) as ferramentas (latexmk, gs...) são as
# instaladas no computador, sem Docker. DEV_DRY_RUN=1 só mostra os comandos.

set -u

# Windows: o cmd e o PowerShell usam a página de código 850 e estragam acentos em UTF-8.
# Troca para UTF-8 (65001) só quando a saída é um terminal e o chcp existe (Git Bash, WSL
# com interop). Em Linux e macOS o comando não existe e nada acontece.
if [ -t 1 ] && command -v chcp.com >/dev/null 2>&1; then
    chcp.com 65001 >/dev/null 2>&1
fi

SCRIPT_DIRECTORY=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH='' cd -- "$SCRIPT_DIRECTORY/../../../.." && pwd)
cd "$ROOT" || exit 1
# Caminho que o Docker entende (no Git Bash do Windows, "D:/pasta" em vez de "/d/pasta").
MOUNT=$(pwd -W 2>/dev/null || pwd)
# Impede que o Git Bash do Windows converta "/work" em um caminho do Windows.
MSYS_NO_PATHCONV=1
export MSYS_NO_PATHCONV

# A ordem importa: cada biblioteca usa as anteriores.
for library in settings common ports/runner adapters/menu use_cases/environment use_cases/templates \
    use_cases/backups use_cases/scaffold use_cases/diagrams use_cases/build use_cases/lint \
    use_cases/setup use_cases/versions; do
    # shellcheck source=/dev/null
    . "$SCRIPT_DIRECTORY/lib/$library.sh"
done

# --- Linha de comando ---------------------------------------------------------

usage() {
    cat <<'EOF'
usage: sh thesis-toolkit/tools/scripts/shell/dev.sh [--runner docker|native] <command>

  env               create the .env from the .env.example
  env:tex           generate only thesis/.cache/env.tex from the .env
  template          list the templates and mark the one in thesis/main.tex (the choice lives only there)
  setup [template]  replace thesis/main.tex with the template's (thesis-toolkit/templates/) and create the .env
  restore [id]      restore thesis/main.tex from a backup in thesis/.local/backup/ (the current one is backed up too)
  update [ref]      update thesis-toolkit from the official repository (branch, tag or commit)
  build:main        compile thesis/main.tex and save the PDF in thesis/output/
  build:examples    compile the PDFs in thesis-toolkit/docs/examples/
  build:all         compile thesis/main.tex and the examples
  build:diagrams    convert the Mermaid (.mmd) and BPMN (.bpmn) diagrams to PDF
  optimize [pdf [output]]  reduce PDFs (Ghostscript): one file, or all of thesis-toolkit/docs/
  clean             remove the LaTeX auxiliary files
  clean:all         clean everything, including thesis/.cache/
  format:tex        reformat the .tex files
  lint              run all the lints
  lint:md           check the Markdown files
  lint:md:fix       fix what can be fixed in the Markdown files
  lint:tex          check the .tex files (chktex)
  lint:bib          validate thesis/content/ref.bib (biber)
  lint:py           check the Python code (ruff)
  lint:sh           check the shell scripts (shellcheck)
  lint:ps1          check the PowerShell scripts (PSScriptAnalyzer, if present)
  shell             open a shell inside the container
  check             check Docker (or native TeX Live) and Make
  check:versions    check that the ruff version agrees across files
  install:hooks     enable the pre-commit git hook (thesis-toolkit/tools/scripts/hooks/)
EOF
}

while [ $# -gt 0 ]; do
    case $1 in
        --runner)
            [ $# -ge 2 ] || fail "--runner needs a value (docker or native)."
            RUNNER=$2
            shift 2
            ;;
        --runner=*)
            RUNNER=${1#--runner=}
            shift
            ;;
        *) break ;;
    esac
done
case $RUNNER in docker | native) ;; *) fail "invalid runner '$RUNNER': use docker or native." ;; esac

if [ $# -eq 0 ]; then
    usage
    exit 2
fi
command_name=$1
shift
LOG_NAME=$(printf '%s' "$command_name" | tr : -)

case $command_name in
    env | env:tex | template | setup | restore | update | check:versions | install:hooks | help:pt | help:en | help:es) ;;
    -h | --help | help) usage; exit 0 ;;
    *)
        if is_native; then
            echo "[mode: Shell native] tools installed on this computer, no Docker"
        else
            echo "[mode: Shell + Docker] the shell builds the docker run command"
        fi
        ;;
esac

case $command_name in
    env) command_env ;;
    help:pt | help:en | help:es) cat "$SCRIPT_DIRECTORY/../help/${command_name#help:}.txt" ;;
    env:tex) command_env_tex ;;
    template) command_template ;;
    setup) command_setup "$@" ;;
    restore) command_restore "$@" ;;
    update)
        if [ -n "${DEV_DRY_RUN:-}" ]; then
            exec sh "$SCRIPT_DIRECTORY/../update.sh" "$@" --dry-run
        fi
        exec sh "$SCRIPT_DIRECTORY/../update.sh" "$@"
        ;;
    build:diagrams) command_diagrams ;;
    build:main) command_build ;;
    build:examples) command_examples ;;
    build:all) command_build_all ;;
    optimize) command_optimize "$@" ;;
    clean) command_clean ;;
    clean:all) command_cleanall ;;
    format:tex) command_format_tex ;;
    lint) command_lint ;;
    lint:md) command_lint_md ;;
    lint:md:fix) command_lint_md_fix ;;
    lint:tex) command_lint_tex ;;
    lint:bib) command_lint_bib ;;
    lint:py) command_lint_py ;;
    lint:sh) command_lint_sh ;;
    lint:ps1) command_lint_ps1 ;;
    shell) command_shell ;;
    check) command_check ;;
    check:versions) command_check_versions ;;
    install:hooks) command_install_hooks ;;
    *)
        echo "unknown command: $command_name" >&2
        usage >&2
        exit 2
        ;;
esac
