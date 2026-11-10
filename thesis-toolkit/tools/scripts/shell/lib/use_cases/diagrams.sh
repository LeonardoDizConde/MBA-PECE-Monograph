# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/diagrams.sh: converte diagramas Mermaid (.mmd) e BPMN (.bpmn) em PDF
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

# --- Diagramas (Mermaid e BPMN) -----------------------------------------------

# Lista os fontes de uma extensão: thesis/assets/diagrams (recursivo) e thesis-toolkit/docs/examples/*/.
find_diagram_sources() {
    {
        [ -d thesis/assets/diagrams ] && find thesis/assets/diagrams -type f -name "*.$1"
        for source_file in thesis-toolkit/docs/examples/*/*."$1"; do
            [ -f "$source_file" ] && echo "$source_file"
        done
    } | sort
}

check_unique_diagram_names() {
    duplicated=$(
        for source_file in "$@"; do
            base_name=$(basename "$source_file")
            printf '%s %s\n' "${base_name%.*}" "$source_file"
        done | sort | awk '$1 == previous_name { print $1 ": " previous_path " and " $2; next } { previous_name = $1; previous_path = $2 }'
    )
    [ -z "$duplicated" ] || fail "two diagrams share the same name ($duplicated). Rename one of them."
}

render_mermaid_sources() {
    if is_native; then
        # Pipelines (sem sandbox do Chromium) apontam um arquivo de configuração do puppeteer.
        puppeteer_arguments=
        [ -z "${MERMAID_NATIVE_PUPPETEER_CONFIG:-}" ] || puppeteer_arguments="-p $MERMAID_NATIVE_PUPPETEER_CONFIG"
        for source_file in "$@"; do
            base_name=$(basename "$source_file" .mmd)
            # shellcheck disable=SC2086  # o caminho da configuração não tem espaços
            run_logged "$TOOL_MERMAID_IMAGE" mmdc -i "$source_file" -o "$DIAGRAMS_DIRECTORY/$base_name.pdf" --pdfFit --quiet $puppeteer_arguments || return 1
        done
        return 0
    fi
    # Um container só para todos os arquivos (os nomes chegam como argumentos).
    run_logged "$TOOL_MERMAID_IMAGE" sh -c \
        'for source_file; do name=$(basename "$source_file" .mmd); '"$MERMAID_BINARY"' -i "$source_file" -o "thesis/.cache/diagrams/$name.pdf" --pdfFit --quiet -p '"$MERMAID_PUPPETEER_CONFIG"' || exit 1; done' \
        sh "$@"
}

# BPMN: o thesis-toolkit/tools/scripts/python/devtools/adapters/bpmn_render.py desenha o PDF só com a biblioteca padrão
# do Python. No Docker roda com o python3 do container do TeX Live, então o computador
# não precisa de Python; no modo nativo usa o python3 (ou python) instalado.
render_bpmn_sources() {
    bpmn_arguments=
    for source_file in "$@"; do
        base_name=$(basename "$source_file" .bpmn)
        bpmn_arguments="$bpmn_arguments $source_file $DIAGRAMS_DIRECTORY/$base_name.pdf"
    done
    python_name=python3
    if is_native && ! is_dry_run && ! command -v python3 >/dev/null 2>&1; then
        python_name=python
    fi
    # shellcheck disable=SC2086  # os caminhos não têm espaços (conferido ao listar)
    run_logged "$TOOL_TEXLIVE_IMAGE" "$python_name" "$BPMN_RENDERER" $bpmn_arguments
}

# Converte todos os .mmd e .bpmn em thesis/.cache/diagrams/<nome>.pdf; Mermaid e BPMN
# rodam ao mesmo tempo. Sem nenhum fonte, não faz nada (nem baixa imagem).
render_diagrams() {
    mermaid_sources=$(find_diagram_sources mmd)
    bpmn_sources=$(find_diagram_sources bpmn)
    all_sources=$(printf '%s\n%s\n' "$mermaid_sources" "$bpmn_sources" | sed '/^$/d')
    [ -n "$all_sources" ] || return 0
    case $all_sources in *' '*) fail "diagram names cannot contain spaces: rename the file." ;; esac
    # shellcheck disable=SC2086  # nomes sem espaços (conferido acima)
    check_unique_diagram_names $all_sources
    mkdir -p "$DIAGRAMS_DIRECTORY"
    # No Linux com Docker comum, o container do Mermaid roda com outro usuário e não grava numa pasta
    # criada pelo usuário do computador (EACCES). Sem efeito no Windows e no macOS.
    chmod a+rwx "$DIAGRAMS_DIRECTORY" 2>/dev/null || true
    is_dry_run || ensure_log_file
    if [ -n "$mermaid_sources" ]; then
        echo "==> Rendering Mermaid diagrams"
        # shellcheck disable=SC2086
        render_mermaid_sources $mermaid_sources &
        mermaid_pid=$!
    fi
    bpmn_exit_code=0
    if [ -n "$bpmn_sources" ]; then
        echo "==> Rendering BPMN diagrams"
        # shellcheck disable=SC2086
        render_bpmn_sources $bpmn_sources
        bpmn_exit_code=$?
    fi
    mermaid_exit_code=0
    if [ -n "$mermaid_sources" ]; then
        wait "$mermaid_pid"
        mermaid_exit_code=$?
    fi
    [ "$mermaid_exit_code" -eq 0 ] || return "$mermaid_exit_code"
    return "$bpmn_exit_code"
}

command_diagrams() {
    render_diagrams
}
