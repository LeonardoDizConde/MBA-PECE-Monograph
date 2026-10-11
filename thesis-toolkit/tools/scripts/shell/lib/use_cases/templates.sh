# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/templates.sh: templates de formatação e o que o thesis/main.tex escolhe
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

# --- .env, template e env.tex --------------------------------------------------

# O template é definido SÓ no thesis/main.tex (\newcommand{\templatename}{...}): nenhuma
# variável de ambiente nem .env o troca.

list_templates() {
    # O nome é o caminho até a pasta do curso: <instituição>/[<sub-instituição>/]<curso>.
    find thesis-toolkit/templates -type f -path '*/tex/template.tex' | while IFS= read -r template_file; do
        template_directory=${template_file%/tex/template.tex}
        printf '%s
' "${template_directory#thesis-toolkit/templates/}"
    done | sort
}

check_template_exists() {
    for existing_template in $(list_templates); do
        [ "$existing_template" = "$1" ] && return 0
    done
    fail "the template '$1' does not exist. Available: $(list_templates | paste -sd, - | sed 's/,/, /g')."
}

# Lê o template do thesis/main.tex, confere que existe e o imprime. Chame com
# nome=$(read_template_name) || exit 1
read_template_name() {
    configured_template=$(sed -n 's/^\\newcommand{\\templatename}{\([^}]*\)}.*/\1/p' thesis/main.tex | head -n 1 | tr -d '\r')
    [ -n "$configured_template" ] || fail "could not find \\newcommand{\\templatename}{...} in thesis/main.tex."
    check_template_exists "$configured_template"
    printf '%s' "$configured_template"
}

# Lê uma chave de thesis-toolkit/templates/<nome>/meta/template.meta (CHAVE=valor); vazio se não existir.
template_metadata() {
    sed -n "s/^$2=//p" "thesis-toolkit/templates/$1/meta/template.meta" 2>/dev/null | head -n 1 | tr -d '\r'
}

command_template() {
    configured_template=$(read_template_name) || exit 1
    echo "available templates (the one in thesis/main.tex is marked):"
    for template_name in $(list_templates); do
        if [ "$template_name" = "$configured_template" ]; then
            echo "  * $template_name (current)"
        else
            echo "    $template_name"
        fi
        for field in INSTITUTION:instituição COURSE:curso DESCRIPTION:sobre; do
            field_value=$(template_metadata "$template_name" "${field%%:*}")
            [ -z "$field_value" ] || echo "      ${field#*:}: $field_value"
        done
    done
    echo 'To switch, edit \newcommand{\templatename}{...} in thesis/main.tex.'
    echo "To add your institution's template: CONTRIBUTING.md."
}
