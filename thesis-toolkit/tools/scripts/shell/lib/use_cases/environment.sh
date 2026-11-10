# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/environment.sh: .env, variáveis de ambiente e a geração do thesis/.cache/env.tex
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

parse_environment_file() {
    while IFS= read -r raw_line || [ -n "$raw_line" ]; do
        line=$(printf '%s' "$raw_line" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')
        case $line in '' | '#'*) continue ;; esac
        case $line in *=*) ;; *) continue ;; esac
        key=${line%%=*}
        value=${line#*=}
        case $key in '' | [!A-Z]* | *[!A-Z0-9_]*) continue ;; esac
        value=$(printf '%s' "$value" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')
        case $value in
            \"*\")
                if [ ${#value} -ge 2 ]; then
                    value=${value#\"}
                    value=${value%\"}
                    value=$(printf '%s' "$value" | sed 's/\\\(["\\$`]\)/\1/g')
                fi
                ;;
            \'*\')
                if [ ${#value} -ge 2 ]; then
                    value=${value#\'}
                    value=${value%\'}
                fi
                ;;
        esac
        eval "V_$key=\$value"
    done <"$1"
}

# Camadas: padrões < .env (na pipeline, o .env.example) < variáveis de ambiente.
load_environment_layers() {
    V_VERSION=Original
    ENVIRONMENT_SOURCE=
    if [ -f thesis/.env ]; then
        ENVIRONMENT_SOURCE=thesis/.env
    elif is_ci; then
        ENVIRONMENT_SOURCE=thesis/.env.example
    fi
    if [ -n "$ENVIRONMENT_SOURCE" ]; then
        parse_environment_file "$ENVIRONMENT_SOURCE"
    fi
    for key in $REQUIRED_KEYS $OPTIONAL_KEYS; do
        process_value=$(printenv "$key" 2>/dev/null || true)
        if [ -n "$process_value" ]; then
            eval "V_$key=\$process_value"
        fi
    done
}

get_value() {
    eval "printf '%s' \"\${V_$1:-}\""
}

load_environment() {
    load_environment_layers
    missing_keys=
    for key in $REQUIRED_KEYS; do
        if [ -z "$(get_value "$key")" ]; then
            missing_keys="$missing_keys, $key"
        fi
    done
    if [ -n "$missing_keys" ]; then
        hint=
        [ -z "$ENVIRONMENT_SOURCE" ] && hint=" Rode 'make thesis:env' para criar o .env."
        fail "missing required values (${missing_keys#, }) in .env or in the environment variables.$hint"
    fi
    read_template_name >/dev/null || exit 1
}

# Escapa os caracteres especiais do LaTeX (uma passada só, como na versão em Python).
escape_latex() {
    LATEX_INPUT=$1 awk 'BEGIN {
        text = ENVIRON["LATEX_INPUT"]; length_of_text = length(text); result = ""
        for (index_of_character = 1; index_of_character <= length_of_text; index_of_character++) {
            character = substr(text, index_of_character, 1)
            if (character == "\\") result = result "\\textbackslash{}"
            else if (character == "&") result = result "\\&"
            else if (character == "%") result = result "\\%"
            else if (character == "$") result = result "\\$"
            else if (character == "#") result = result "\\#"
            else if (character == "_") result = result "\\_"
            else if (character == "{") result = result "\\{"
            else if (character == "}") result = result "\\}"
            else if (character == "~") result = result "\\textasciitilde{}"
            else if (character == "^") result = result "\\textasciicircum{}"
            else result = result character
        }
        print result
    }'
}

# "João da Silva" vira "Joao-Da-Silva" (nome de arquivo sem acentos). O iconv
# //TRANSLIT depende do idioma do sistema (no "C" vira "?") e as listas [á-ã] do sed
# quebram no "C"; por isso cada letra acentuada é trocada à mão, uma a uma.
build_file_name_slug() {
    printf '%s' "$1" |
        sed -e 's/á/a/g; s/à/a/g; s/â/a/g; s/ã/a/g; s/ä/a/g; s/å/a/g' \
            -e 's/Á/A/g; s/À/A/g; s/Â/A/g; s/Ã/A/g; s/Ä/A/g; s/Å/A/g' \
            -e 's/é/e/g; s/è/e/g; s/ê/e/g; s/ë/e/g' \
            -e 's/É/E/g; s/È/E/g; s/Ê/E/g; s/Ë/E/g' \
            -e 's/í/i/g; s/ì/i/g; s/î/i/g; s/ï/i/g' \
            -e 's/Í/I/g; s/Ì/I/g; s/Î/I/g; s/Ï/I/g' \
            -e 's/ó/o/g; s/ò/o/g; s/ô/o/g; s/õ/o/g; s/ö/o/g; s/ø/o/g' \
            -e 's/Ó/O/g; s/Ò/O/g; s/Ô/O/g; s/Õ/O/g; s/Ö/O/g; s/Ø/O/g' \
            -e 's/ú/u/g; s/ù/u/g; s/û/u/g; s/ü/u/g' \
            -e 's/Ú/U/g; s/Ù/U/g; s/Û/U/g; s/Ü/U/g' \
            -e 's/ý/y/g; s/ÿ/y/g' \
            -e 's/Ý/Y/g; s/Ÿ/Y/g' \
            -e 's/ç/c/g' \
            -e 's/Ç/C/g' \
            -e 's/ñ/n/g' \
            -e 's/Ñ/N/g' \
            -e 's/[^A-Za-z0-9]\{1,\}/ /g' |
        awk '{ for (i = 1; i <= NF; i++) printf "%s%s%s", (i > 1 ? "-" : ""), toupper(substr($i, 1, 1)), tolower(substr($i, 2)) }'
}

# Gera thesis/.cache/env.tex: uma macro \envXxx por chave, com os valores já escapados.
prepare_latex_environment() {
    load_environment
    mkdir -p "$CACHE_DIRECTORY"
    {
        echo '% Gerado por thesis-toolkit/tools/scripts/ a partir do .env - não edite.'
        for key in $REQUIRED_KEYS $OPTIONAL_KEYS; do
            macro_name=env$(printf '%s' "$key" | awk '{ print substr($0, 1, 1) tolower(substr($0, 2)) }')
            printf '\\newcommand{\\%s}{%s}%% chktex 44\n' "$macro_name" "$(escape_latex "$(get_value "$key")")"
        done
    } >"$CACHE_DIRECTORY/env.tex"
}

command_env() {
    create_thesis_directory || return 1
    if [ -e thesis/.env ]; then
        echo ".env already exists: edit it directly (the list of fields is in .env.example)."
        return 0
    fi
    cp thesis/.env.example thesis/.env || return 1
    echo ".env created from .env.example."
    echo "Edit it with your name, title, advisor, etc."
}

command_env_tex() {
    prepare_latex_environment || return 1
    echo "$CACHE_DIRECTORY/env.tex generated."
}
