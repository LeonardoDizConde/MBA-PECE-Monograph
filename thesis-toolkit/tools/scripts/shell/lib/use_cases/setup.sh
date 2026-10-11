# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/setup.sh: shell no container, conferência de requisitos e git hooks
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

# --- Apoio: shell, requisitos, versões e hooks -------------------------------

command_shell() {
    is_native && fail "'shell' only exists in Docker mode (--runner docker)."
    INTERACTIVE=-it
    run_tool "$TOOL_TEXLIVE_IMAGE" bash
}

command_check() {
    echo "[ok] shell POSIX"
    check_status=0
    if is_native; then
        for executable in latexmk bibtexu gs chktex biber latexindent; do
            if find_native "$executable" >/dev/null; then
                echo "[ok] $executable"
            else
                echo "[missing] $executable (install TeX Live and Ghostscript)"
                check_status=1
            fi
        done
        for executable in markdownlint-cli2 ruff mmdc; do
            if find_native "$executable" >/dev/null; then
                echo "[ok] $executable"
            else
                echo "[optional] missing: $executable (only for lints and diagrams)"
            fi
        done
    elif ! command -v docker >/dev/null 2>&1; then
        echo "[missing] Docker: install it from https://docs.docker.com/get-docker/"
        check_status=1
    elif docker info >/dev/null 2>&1; then
        echo "[ok] Docker installed and running"
    else
        echo "[warning] Docker is installed but not running: open Docker Desktop."
        check_status=1
    fi
    if command -v make >/dev/null 2>&1; then
        echo "[ok] Make"
    else
        echo "[optional] Make not found: use 'sh thesis-toolkit/tools/scripts/shell/dev.sh <command>'."
    fi
    return $check_status
}

# O ruff precisa ter a mesma versão em requirements.txt e em thesis-toolkit/tools/scripts/tools.env.

# Ativa o pre-commit do toolkit sem tocar em hooks, caminhos ou frameworks que já existem.
# Se não houver nenhum pre-commit, cria um .git/hooks/pre-commit pequeno que chama o do toolkit
# (nenhuma configuração do Git é alterada e os outros hooks continuam valendo).
command_install_hooks() {
    toolkit_hook=thesis-toolkit/tools/scripts/hooks/pre-commit
    current_hooks_path=$(git config --get core.hooksPath 2>/dev/null || true)
    if [ -n "$current_hooks_path" ] && [ "$current_hooks_path" != thesis-toolkit/tools/scripts/hooks ]; then
        echo "core.hooksPath already points to $current_hooks_path/; it was not changed."
        echo "To use the toolkit hook, call it from your pre-commit: sh $toolkit_hook"
        return 0
    fi
    if [ -f .pre-commit-config.yaml ]; then
        echo ".pre-commit-config.yaml found (pre-commit framework); nothing was changed."
        echo 'To use the toolkit, add to `repos:`:'
        echo "  - repo: local"
        echo "    hooks:"
        echo "      - id: thesis-toolkit"
        echo "        name: thesis-toolkit (versions + lint)"
        echo "        entry: sh $toolkit_hook"
        echo "        language: system"
        echo "        pass_filenames: false"
        return 0
    fi
    hook_path=$(git rev-parse --git-path hooks/pre-commit 2>/dev/null) ||
        fail "could not find the hooks folder (is this directory a git repository?)."
    if [ -f "$hook_path" ]; then
        if grep -q "# thesis-toolkit: pre-commit" "$hook_path" 2>/dev/null; then
            echo "hooks already enabled (the toolkit pre-commit is in .git/hooks)."
        else
            echo "a pre-commit already exists at $hook_path; it was not changed."
            echo "To use the toolkit hook, add to yours: sh $toolkit_hook"
        fi
        return 0
    fi
    mkdir -p "$(dirname -- "$hook_path")" || return 1
    {
        printf '#!/bin/sh\n'
        printf '# thesis-toolkit: pre-commit (versions + lint). Created by `make thesis:install:hooks`.\n'
        printf 'exec sh %s "$@"\n' "$toolkit_hook"
    } >"$hook_path" || return 1
    chmod +x "$hook_path"
    echo "hooks enabled: created $hook_path calling $toolkit_hook."
    echo "To skip once: git commit --no-verify"
}
