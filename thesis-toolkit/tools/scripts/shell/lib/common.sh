# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/common.sh: mensagem de erro e perguntas simples sobre o ambiente
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

# --- Utilitários --------------------------------------------------------------

fail() {
    printf 'error: %s\n' "$*" >&2
    exit 1
}

is_native() {
    [ "$RUNNER" = native ]
}

is_dry_run() {
    [ -n "${DEV_DRY_RUN:-}" ]
}

is_ci() {
    [ -n "${CI:-}" ]
}

# Procura um executável no PATH, tentando nomes alternativos (gs no Windows).
