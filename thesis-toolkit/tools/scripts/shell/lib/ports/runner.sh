# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/ports/runner.sh: execução das ferramentas (Docker ou nativas), limpeza do thesis/.cache e download da imagem
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

find_native() {
    case $1 in
        gs) candidates="gs gswin64c gswin32c" ;;
        *) candidates=$1 ;;
    esac
    for candidate in $candidates; do
        if command -v "$candidate" >/dev/null 2>&1; then
            printf '%s' "$candidate"
            return 0
        fi
    done
    return 1
}

# run_tool IMAGEM executável [argumentos...]: roda uma ferramenta no container da
# IMAGEM (modo docker) ou direto no computador (modo native). Variáveis extras do
# ambiente vão em EXTRA_ENV ("CHAVE=valor CHAVE2=valor2"); INTERACTIVE=-it liga o terminal.
run_tool() {
    tool_image=$1
    tool_executable=$2
    shift 2
    if is_native; then
        if is_dry_run; then
            echo "+ $EXTRA_ENV $tool_executable $*"
            return 0
        fi
        tool_path=$(find_native "$tool_executable") ||
            fail "the tool '$tool_executable' was not found in PATH. Install it (see thesis-toolkit/docs/guides/en/01-getting-started.md) or use the Docker runner (--runner docker)."
        # shellcheck disable=SC2086  # EXTRA_ENV é uma lista de CHAVE=valor sem espaços
        if [ -n "${TOOL_LOG:-}" ]; then
            env $EXTRA_ENV "$tool_path" "$@" >>"$TOOL_LOG" 2>&1
        else
            env $EXTRA_ENV "$tool_path" "$@"
        fi
        return $?
    fi
    # Algumas imagens não põem o executável no PATH (ruff, mmdc).
    case "$tool_image:$tool_executable" in
        "${TOOL_RUFF_IMAGE:-}:ruff") tool_executable=/ruff ;;
        "${TOOL_MERMAID_IMAGE:-}:mmdc") tool_executable=$MERMAID_BINARY ;;
    esac
    docker_environment=
    for variable in $EXTRA_ENV; do
        docker_environment="$docker_environment -e $variable"
    done
    if is_dry_run; then
        echo "+ docker run --rm $INTERACTIVE$docker_environment -v $MOUNT:/work -w /work --entrypoint $tool_executable $tool_image $*"
        return 0
    fi
    command -v docker >/dev/null 2>&1 ||
        fail "the 'docker' command was not found. Install Docker (https://docs.docker.com/get-docker/) and try again, or use the native runner (--runner native) with TeX Live installed."
    # shellcheck disable=SC2086  # as opções do docker são palavras simples
    if [ -n "${TOOL_LOG:-}" ]; then
        docker run --rm $INTERACTIVE $docker_environment -v "$MOUNT:/work" -w /work \
            --entrypoint "$tool_executable" "$tool_image" "$@" >>"$TOOL_LOG" 2>&1
    else
        docker run --rm $INTERACTIVE $docker_environment -v "$MOUNT:/work" -w /work \
            --entrypoint "$tool_executable" "$tool_image" "$@"
    fi
}

# Arquivo de log desta execução (thesis/.local/logs/<comando>-<data>.log): criado na primeira
# chamada, reaproveitado até o fim. Chame direto (não dentro de $(...)) para o valor persistir.
ensure_log_file() {
    if [ -z "${LOG_FILE:-}" ]; then
        mkdir -p "$LOG_DIRECTORY"
        LOG_FILE=$LOG_DIRECTORY/${LOG_NAME:-dev}-$(date +%Y%m%d-%H%M%S).log
        echo "    log: $LOG_FILE"
    fi
}

# run_logged IMAGEM executável [argumentos...]: como run_tool, mas a saída da ferramenta vai
# para o log em vez do terminal; se ela falhar, o final do log aparece no terminal.
run_logged() {
    if is_dry_run; then
        run_tool "$@"
        return $?
    fi
    ensure_log_file
    log_command=$(shift; printf '%s' "$*")
    printf '$ %s\n' "$log_command" >>"$LOG_FILE"
    TOOL_LOG=$LOG_FILE
    run_tool "$@"
    logged_status=$?
    TOOL_LOG=
    if [ "$logged_status" -ne 0 ]; then
        tail -n "$LOG_TAIL_LINES" "$LOG_FILE" >&2
        echo "error: step failed; full output in $LOG_FILE" >&2
    fi
    return "$logged_status"
}

# Apaga thesis/.cache. No Docker os arquivos são do root do container (no Linux o usuário
# comum não os apagaria), então a remoção também acontece lá. Numa pipeline o
# computador é descartável, então nem se perde esse tempo.
remove_build_cache() {
    if is_ci; then
        return 0
    fi
    if is_native; then
        is_dry_run && echo "+ rm -rf $CACHE_DIRECTORY" || rm -rf "$CACHE_DIRECTORY"
    else
        run_tool "$TOOL_TEXLIVE_IMAGE" rm -rf "$CACHE_DIRECTORY"
    fi
}

# Começa a baixar a imagem do TeX Live (a maior) enquanto o resto do trabalho
# acontece; chame wait_for_pull antes do primeiro uso. Só vale no modo Docker.
start_pull() {
    PULL_PID=
    if is_native || is_dry_run || ! command -v docker >/dev/null 2>&1; then
        return 0
    fi
    docker pull -q "$TOOL_TEXLIVE_IMAGE" >/dev/null 2>&1 &
    PULL_PID=$!
}

wait_for_pull() {
    if [ -n "${PULL_PID:-}" ]; then
        wait "$PULL_PID" 2>/dev/null
    fi
    PULL_PID=
}
