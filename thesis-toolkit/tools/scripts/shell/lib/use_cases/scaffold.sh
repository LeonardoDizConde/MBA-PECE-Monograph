# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/scaffold.sh: setup <template>, o ponto de partida de um trabalho
# Biblioteca carregada (".") pelo dev.sh, não executada. Espelha devtools/use_cases/scaffold.py.

# Cria thesis/ com os arquivos de thesis-toolkit/starter/ que ainda não existem (nunca
# sobrescreve nada). Espelha devtools/use_cases/thesis_directory.py.
create_thesis_directory() {
    skeleton_created=
    skeleton_list=$(mktemp) || return 1
    (cd "$THESIS_SKELETON_DIRECTORY" && find . -type f | sed 's#^\./##' | sort) >"$skeleton_list"
    while IFS= read -r skeleton_path; do
        [ -e "$THESIS_DIRECTORY/$skeleton_path" ] && continue
        mkdir -p "$(dirname -- "$THESIS_DIRECTORY/$skeleton_path")" &&
            cp -- "$THESIS_SKELETON_DIRECTORY/$skeleton_path" "$THESIS_DIRECTORY/$skeleton_path" || {
            rm -f "$skeleton_list"
            return 1
        }
        skeleton_created=1
    done <"$skeleton_list"
    rm -f "$skeleton_list"
    [ -z "$skeleton_created" ] || echo "thesis/ created (or completed) from thesis-toolkit/starter/."
}

# Templates que têm main e .env de partida em thesis-toolkit/templates/.
list_setup_templates() {
    for template_name in $(list_templates); do
        if [ -f "thesis-toolkit/templates/$template_name/tex/main.tex" ] && [ -f "thesis-toolkit/templates/$template_name/env/starter.env" ]; then
            echo "$template_name"
        fi
    done
}

# Menu com setas dos templates: imprime o nome escolhido (falha sem terminal ou se cancelado).
choose_template_interactively() {
    chosen_line=$(choose_from_menu "Which template?" "$(list_setup_templates)") || return 1
    printf '%s\n' "${chosen_line%% *}"
}

print_setup_usage() {
    echo "usage: make thesis:setup T=<template>   (or: dev setup <template>)"
    echo "Overwrites thesis/main.tex with the template's and creates the .env (never overwrites an existing one)."
    echo "templates:"
    for template_name in $(list_setup_templates); do
        institution=$(template_metadata "$template_name" INSTITUTION)
        echo "  $template_name  $institution" | sed 's/ *$//'
    done
}

# Troca o thesis/main.tex pelo do template (guardando o anterior em thesis/.local/backup/<AAAAMMDDHHMM>/)
# e cria o .env; nunca sobrescreve um .env existente, que tem os dados do aluno.
command_setup() {
    if [ $# -eq 0 ]; then
        template_name=$(choose_template_interactively) || {
            print_setup_usage
            return 2
        }
    else
        template_name=$1
    fi
    create_thesis_directory || return 1
    available=$(list_setup_templates)
    found=
    for candidate in $available; do
        [ "$candidate" = "$template_name" ] && found=1
    done
    [ -n "$found" ] || fail "the template '$template_name' has no main in thesis-toolkit/templates/. Available: $(echo "$available" | paste -sd, - | sed 's/,/, /g')."
    theme_source="thesis-toolkit/templates/$template_name/css/theme.css"
    backup_needed=
    if [ -f thesis/main.tex ] && ! cmp -s thesis/main.tex "thesis-toolkit/templates/$template_name/tex/main.tex"; then
        backup_needed=1
    fi
    if [ -f "$theme_source" ] && [ -f thesis/theme.css ] && ! cmp -s thesis/theme.css "$theme_source"; then
        backup_needed=1
    fi
    if [ -n "$backup_needed" ]; then
        create_backup || return 1
    fi
    cp "thesis-toolkit/templates/$template_name/tex/main.tex" thesis/main.tex || return 1
    echo "thesis/main.tex now uses the template '$template_name'."
    if [ -f "$theme_source" ]; then
        cp "$theme_source" thesis/theme.css || return 1
        echo "thesis/theme.css now uses the template's theme (Markdown -> PDF)."
    fi
    if [ -e thesis/.env ]; then
        echo "thesis/.env already exists and was kept (delete it to recreate)."
    else
        cp "thesis-toolkit/templates/$template_name/env/starter.env" thesis/.env || return 1
        echo "thesis/.env created. Fill in your name, title, advisor, etc."
    fi
    echo "Next step: make thesis:build:main"
}
