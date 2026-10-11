# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/versions.sh: confere se as versões declaradas em lugares diferentes concordam
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

command_check_versions() {
    requirements_version=$(sed -n 's/^ruff==\([^[:space:]]*\).*/\1/p' thesis-toolkit/tools/scripts/python/requirements.txt | head -n 1)
    image_version=${TOOL_RUFF_IMAGE##*:}
    echo "== ruff"
    echo "  thesis-toolkit/tools/scripts/python/requirements.txt: ${requirements_version:-?}"
    echo "  thesis-toolkit/tools/scripts/tools.env (RUFF_VERSION): ${TOOL_RUFF_VERSION:-?}"
    echo "  thesis-toolkit/tools/scripts/tools.env (RUFF_IMAGE tag): $image_version"
    if [ -n "$requirements_version" ] && [ "$requirements_version" = "${TOOL_RUFF_VERSION:-}" ] && [ "$requirements_version" = "$image_version" ]; then
        echo "  [ok] all agree: $requirements_version"
        return 0
    fi
    echo "  [ERROR] versions differ" >&2
    return 1
}
