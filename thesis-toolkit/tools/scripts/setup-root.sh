#!/bin/sh
# Instala na raiz do repositório os arquivos que o thesis-toolkit guarda em
# thesis-toolkit/repo-files/ (.github/workflows, .vscode, .idea/runConfigurations,
# .tool-versions, .vfox.toml e Makefile) e cria a pasta do trabalho, thesis/. Em Windows, o
# equivalente é setup-root.ps1.
#
# O que já existe na sua raiz é preservado, nunca sobrescrito:
#   .vscode/*.json  recebe só as chaves, configurações e extensões que faltam (os seus valores
#                   vencem). A mesclagem usa o Python 3.8+ do computador; sem ele, roda dentro
#                   do Docker (imagem PYTHON_IMAGE de tools.env, raiz montada somente leitura);
#                   sem os dois, o arquivo é mantido.
#   .idea/          recebe só os runConfigurations novos (thesis_*.xml); um de mesmo nome e
#                   conteúdo diferente é mantido sem perguntar; nenhum outro arquivo é tocado.
#   Makefile        se já existe, só ganha a linha "-include thesis-toolkit/tools/make/thesis.mk"
#                   (comandos com o prefixo thesis:, sem colidir com os seus). Se não existe,
#                   é criado um só com essa linha. Nenhum comando existe sem o prefixo.
#   .tool-versions, .vfox.toml, .github/workflows  difere? pergunta (sem terminal, mantém o seu).
# O .gitignore e o .gitattributes do toolkit não vêm para a raiz: ficam em thesis-toolkit/ e em
# thesis/ (molde: thesis-toolkit/starter/), para não se misturar com os seus.
# O CONTRIBUTING, o CODE_OF_CONDUCT e o modelo de pull request são só deste repositório.
#
# Se thesis/ já existe e não parece uma tese deste toolkit (tem arquivos, mas nem main.tex nem
# .env.example), pergunta antes de criar qualquer coisa nela (sem terminal, não cria; --force cria).
# thesis/ é criada a partir de thesis-toolkit/starter/ (content/, assets/, .env.example,
# .gitignore) e, se faltar, do thesis/main.tex do template abnt. Nessa parte só entra o que
# ainda não existe.
#
# Uso:  sh thesis-toolkit/tools/scripts/setup-root.sh [--force | --skip] [--dry-run] [--no-thesis]
#   (sem opção)  mescla o que dá; nos demais, pergunta quando o da raiz existe e é diferente
#   --force      sobrescreve os que diferem (inclusive os que seriam mesclados; o Makefile
#                próprio nunca é sobrescrito)
#   --skip       mantém os que diferem, sem perguntar (a mesclagem continua valendo)
#   --dry-run    só mostra o que faria
#   --no-thesis  só instala os arquivos da raiz (não cria a pasta thesis/)
# Arquivos iguais nunca são tocados. Arquivos que só existem na raiz nunca são apagados.

set -u

mode=ask
dry_run=
no_thesis=
for argument in "$@"; do
    case $argument in
        --force) mode=force ;;
        --skip) mode=skip ;;
        --dry-run) dry_run=1 ;;
        --no-thesis) no_thesis=1 ;;
        -h | --help)
            sed -n '2,33p' "$0" | sed 's/^# \{0,1\}//'
            exit 0
            ;;
        *)
            echo "unknown option: $argument (use --help)" >&2
            exit 2
            ;;
    esac
done

script_directory=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd) || exit 1
repository_root=$(CDPATH='' cd -- "$script_directory/../../.." && pwd) || exit 1
source_directory="$repository_root/thesis-toolkit/repo-files"
[ -d "$source_directory" ] || {
    echo "error: folder not found: $source_directory" >&2
    exit 1
}

copied=0
kept=0
unchanged=0
overwrite_all=

copy_file() {
    if [ -n "$dry_run" ]; then
        return 0
    fi
    mkdir -p "$(dirname -- "$2")" && cp -- "$1" "$2"
}

# Lê de /dev/tty para funcionar também quando a lista de arquivos vem por pipe.
ask_overwrite() {
    [ -z "${THESIS_NO_TTY:-}" ] || return 1
    [ -t 0 ] || [ -r /dev/tty ] || return 1
    printf '  %s already exists and differs. Overwrite? [y]es / [n]o / [a]ll: ' "$1" >&2
    { read -r answer </dev/tty; } 2>/dev/null || return 1
    case $answer in
        a | A | all | t | T | todos) overwrite_all=1; return 0 ;;
        y | Y | yes | s | S | sim) return 0 ;;
        *) return 1 ;;
    esac
}

# Pergunta se pode criar os arquivos do toolkit dentro de um thesis/ que já existe e é de outra coisa.
ask_overwrite_thesis() {
    [ -z "${THESIS_NO_TTY:-}" ] || return 1
    [ -t 0 ] || [ -r /dev/tty ] || return 1
    printf '  Create the toolkit files inside thesis/? [y/N]: ' >&2
    { read -r thesis_answer </dev/tty; } 2>/dev/null || return 1
    case $thesis_answer in
        y | Y | yes | s | S | sim) return 0 ;;
        *) return 1 ;;
    esac
}

# --- Mesclagem de JSON: Python do computador, ou Docker se não houver Python -----------------

is_mergeable() {
    case $1 in
        .vscode/*.json) return 0 ;;
    esac
    return 1
}

# Arquivos que só entram quando ainda não existem (nunca perguntam, nunca sobrescrevem).
is_additive_only() {
    case $1 in
        .idea/*) return 0 ;;
    esac
    return 1
}

python_command=
# THESIS_SETUP_ROOT_NO_PYTHON=1 simula um computador sem Python (usado nos testes).
for candidate in python3 python; do
    [ -n "${THESIS_SETUP_ROOT_NO_PYTHON:-}" ] && break
    if command -v "$candidate" >/dev/null 2>&1 &&
        "$candidate" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' 2>/dev/null; then
        python_command=$candidate
        break
    fi
done

python_image=$(sed -n 's/^PYTHON_IMAGE=//p' "$script_directory/tools.env" 2>/dev/null | head -n 1 | tr -d '\r')
[ -n "$python_image" ] || python_image=python:3.13-alpine

docker_ready=
# THESIS_SETUP_ROOT_NO_DOCKER=1 simula um computador sem Docker (usado nos testes).
if [ -z "$python_command" ] && [ -z "${THESIS_SETUP_ROOT_NO_DOCKER:-}" ] && command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
    docker_ready=1
fi

work_directory=$(mktemp -d) || exit 1
list_file="$work_directory/list"
trap 'rm -rf "$work_directory"' EXIT HUP INT TERM

# Define merge_output ("merged N kept M", "unchanged kept M" ou "error ...").
merge_json_file() {
    merge_source=$1
    merge_target=$2
    merge_relative=$3
    merge_flag=
    [ -n "$dry_run" ] && merge_flag=--dry-run
    if [ -n "$python_command" ]; then
        # shellcheck disable=SC2086
        merge_output=$("$python_command" "$script_directory/python/merge_settings.py" $merge_flag "$merge_source" "$merge_target" 2>&1)
        return 0
    fi
    if [ -n "$docker_ready" ]; then
        # Raiz montada somente leitura: o contêiner só escreve em /out; depois copiamos o
        # resultado para o arquivo de destino (e só para ele).
        root_mount=$(cd "$repository_root" && { pwd -W 2>/dev/null || pwd; })
        out_mount=$(cygpath -m "$work_directory" 2>/dev/null || echo "$work_directory")
        rm -f "$work_directory/result"
        # shellcheck disable=SC2086
        merge_output=$(MSYS_NO_PATHCONV=1 docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --read-only --tmpfs /tmp \
            -v "$root_mount:/work:ro" -v "$out_mount:/out" -w /work "$python_image" \
            python3 thesis-toolkit/tools/scripts/python/merge_settings.py --output /out/result $merge_flag \
            "thesis-toolkit/repo-files/$merge_relative" "$merge_relative" 2>&1 | tail -n 1)
        case $merge_output in
            "merged "*)
                if [ -z "$dry_run" ]; then
                    cp -- "$work_directory/result" "$merge_target" || merge_output="error could not write $merge_relative"
                fi
                ;;
        esac
        return 0
    fi
    merge_output="error neither Python 3.8+ nor Docker available to merge; merge by hand or use --force"
}

report_merge() {
    case $merge_output in
        "merged "*)
            merge_added=${merge_output#merged }
            merge_added=${merge_added%% *}
            echo "  [merged]     $1 (+$merge_added item(s); what already existed was kept)"
            copied=$((copied + 1))
            ;;
        unchanged*)
            unchanged=$((unchanged + 1))
            ;;
        *)
            echo "  [kept]       $1 (could not merge: ${merge_output#error })"
            kept=$((kept + 1))
            ;;
    esac
}

# --- Makefile: acrescenta só um "-include"; nunca sobrescreve o do usuário -----------------------

makefile_include_marker='thesis-toolkit/tools/make/thesis.mk'

find_user_makefile() {
    for makefile_name in GNUmakefile Makefile makefile; do
        if [ -f "$repository_root/$makefile_name" ]; then
            echo "$makefile_name"
            return 0
        fi
    done
    return 1
}

add_makefile_include() {
    makefile_path="$repository_root/$1"
    if grep -F "$makefile_include_marker" "$makefile_path" >/dev/null 2>&1; then
        unchanged=$((unchanged + 1))
        return 0
    fi
    if grep -E '^thesis(:|\\:)' "$makefile_path" >/dev/null 2>&1; then
        echo "  [warning]    $1 already defines 'thesis:...' targets; the toolkit's may collide"
    fi
    echo "  [merged]     $1 (+1 line: -include $makefile_include_marker; thesis:* commands)"
    if [ -z "$dry_run" ]; then
        {
            printf '\n# thesis-toolkit (setup-root): comandos thesis:* (make thesis:help)\n'
            printf -- '-include %s\n' "$makefile_include_marker"
        } >>"$makefile_path" || return 1
    fi
    copied=$((copied + 1))
}

# --- Arquivos da raiz --------------------------------------------------------------------------

(cd "$source_directory" && find . -type f | sed 's#^\./##' | sort) >"$list_file"

while IFS= read -r relative_path; do
    source_file="$source_directory/$relative_path"
    target_file="$repository_root/$relative_path"

    if [ "$relative_path" = Makefile ]; then
        user_makefile=$(find_user_makefile)
        if [ -n "$user_makefile" ]; then
            if cmp -s "$source_file" "$repository_root/$user_makefile"; then
                unchanged=$((unchanged + 1))
            else
                add_makefile_include "$user_makefile" || exit 1
            fi
            continue
        fi
    fi

    if [ ! -e "$target_file" ]; then
        echo "  [new]        $relative_path"
        copy_file "$source_file" "$target_file" || exit 1
        copied=$((copied + 1))
    elif cmp -s "$source_file" "$target_file"; then
        unchanged=$((unchanged + 1))
    elif [ "$mode" != force ] && is_additive_only "$relative_path"; then
        # .idea/: um arquivo com o mesmo nome e conteúdo diferente é do usuário; nunca pergunta.
        echo "  [kept]       $relative_path (already exists and differs; yours was kept)"
        kept=$((kept + 1))
    elif [ "$mode" != force ] && is_mergeable "$relative_path"; then
        merge_json_file "$source_file" "$target_file" "$relative_path"
        report_merge "$relative_path"
    elif [ "$mode" = force ] || [ -n "$overwrite_all" ]; then
        echo "  [updated]    $relative_path"
        copy_file "$source_file" "$target_file" || exit 1
        copied=$((copied + 1))
    elif [ "$mode" = ask ] && ask_overwrite "$relative_path"; then
        echo "  [updated]    $relative_path"
        copy_file "$source_file" "$target_file" || exit 1
        copied=$((copied + 1))
    else
        echo "  [kept]       $relative_path (differs from thesis-toolkit/repo-files/; use --force to overwrite)"
        kept=$((kept + 1))
    fi
done <"$list_file"

# --- thesis/: cria o que falta a partir do esqueleto (nunca sobrescreve) ---------------------
# Se já existe uma pasta thesis/ que não parece ser de uma tese deste toolkit (tem arquivos, mas
# nem main.tex nem .env.example), pergunta antes de colocar arquivos nela.
thesis_directory="$repository_root/thesis"
if [ -z "$no_thesis" ] && [ -d "$thesis_directory" ] && [ ! -f "$thesis_directory/main.tex" ] &&
    [ ! -f "$thesis_directory/.env.example" ] && [ "$mode" != force ]; then
    foreign_entries=
    for entry in "$thesis_directory"/* "$thesis_directory"/.[!.]*; do
        [ -e "$entry" ] || continue
        case ${entry##*/} in
            .local | .cache | output | .gitignore) continue ;;
        esac
        foreign_entries=${entry##*/}
        break
    done
    if [ -n "$foreign_entries" ]; then
        echo "  [warning]    thesis/ already exists and does not look like a thesis folder of this toolkit (e.g. $foreign_entries)"
        if [ "$mode" = ask ] && ask_overwrite_thesis; then
            :
        else
            echo "  [kept]       thesis/ (nothing was created in it; use --force to create the toolkit files there)"
            no_thesis=1
        fi
    fi
fi
if [ -z "$no_thesis" ]; then
    skeleton_directory="$repository_root/thesis-toolkit/starter"
    if [ -d "$skeleton_directory" ]; then
        (cd "$skeleton_directory" && find . -type f | sed 's#^\./##' | sort) >"$list_file"
        while IFS= read -r relative_path; do
            target_file="$repository_root/thesis/$relative_path"
            [ -e "$target_file" ] && continue
            echo "  [new]        thesis/$relative_path"
            copy_file "$skeleton_directory/$relative_path" "$target_file" || exit 1
            copied=$((copied + 1))
        done <"$list_file"
    fi
    default_main="$repository_root/thesis-toolkit/templates/abnt/generic/tex/main.tex"
    if [ ! -e "$repository_root/thesis/main.tex" ] && [ -f "$default_main" ]; then
        echo "  [new]        thesis/main.tex (abnt template; switch with: make thesis:setup T=<template>)"
        copy_file "$default_main" "$repository_root/thesis/main.tex" || exit 1
        copied=$((copied + 1))
    fi
fi

suffix=
[ -n "$dry_run" ] && suffix=" (dry run: nothing was written)"
echo "done: $copied copied, $unchanged already identical, $kept kept$suffix."
