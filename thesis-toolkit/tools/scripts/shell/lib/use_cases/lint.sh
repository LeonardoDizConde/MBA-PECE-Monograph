# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/lint.sh: formatação e validações (LaTeX, bibliografia, Markdown e Python)
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

# --- Formatação e lints -------------------------------------------------------

command_format_tex() {
    mkdir -p "$CACHE_DIRECTORY/latexindent-backups"
    tex_files=$(
        echo thesis/main.tex
        find thesis-toolkit/latex thesis-toolkit/latex/components thesis-toolkit/templates thesis/content thesis-toolkit/docs/examples -type f -name '*.tex' | sort
    )
    # shellcheck disable=SC2086  # os caminhos do repositório não têm espaços
    run_tool "$TOOL_TEXLIVE_IMAGE" latexindent -m -wd -l=thesis-toolkit/tools/config/latexindent.yaml \
        -c "$CACHE_DIRECTORY/latexindent-backups" -s $tex_files
    format_status=$?
    remove_build_cache
    return $format_status
}

command_lint_tex() {
    prepare_latex_environment || return 1
    files_to_check="thesis/main.tex"
    for example_name in $(find_example_names); do
        files_to_check="$files_to_check thesis-toolkit/docs/examples/$example_name/example.tex"
    done
    standard_output_file=$(mktemp)
    error_output_file=$(mktemp)
    # shellcheck disable=SC2086
    run_tool "$TOOL_TEXLIVE_IMAGE" chktex -q -l thesis-toolkit/tools/config/chktexrc $CHKTEX_MUTED $files_to_check >"$standard_output_file" 2>"$error_output_file"
    remove_build_cache
    cat "$standard_output_file"
    grep -v -E "Unable to open the TeX file .(#3|.*templatefile.*)." "$error_output_file" >&2
    lint_status=0
    if grep -Eq '^(Warning|Error) [0-9]+ in ' "$standard_output_file"; then
        lint_status=1
    fi
    rm -f "$standard_output_file" "$error_output_file"
    return $lint_status
}

command_lint_bib() {
    if is_dry_run; then
        run_tool "$TOOL_TEXLIVE_IMAGE" biber --tool --validate-datamodel --nolog --output-file=- thesis/content/ref.bib
        return $?
    fi
    standard_error_file=$(mktemp)
    run_tool "$TOOL_TEXLIVE_IMAGE" biber --tool --validate-datamodel --nolog --output-file=- thesis/content/ref.bib >/dev/null 2>"$standard_error_file"
    bib_status=$?
    [ "$bib_status" -eq 0 ] || cat "$standard_error_file" >&2
    rm -f "$standard_error_file"
    return $bib_status
}

command_lint_md() {
    run_tool "$TOOL_MARKDOWNLINT_IMAGE" markdownlint-cli2 --config thesis-toolkit/tools/config/markdownlint-cli2.jsonc
}

command_lint_md_fix() {
    run_tool "$TOOL_MARKDOWNLINT_IMAGE" markdownlint-cli2 --config thesis-toolkit/tools/config/markdownlint-cli2.jsonc --fix
}

command_lint_py() {
    run_tool "$TOOL_RUFF_IMAGE" ruff check --no-cache --config "$RUFF_CONFIG" $PYTHON_SOURCES
    check_status=$?
    run_tool "$TOOL_RUFF_IMAGE" ruff format --check --no-cache --config "$RUFF_CONFIG" $PYTHON_SOURCES
    format_status=$?
    [ "$check_status" -gt "$format_status" ] && return "$check_status"
    return "$format_status"
}

command_lint_sh() {
    shell_scripts=$(
        find thesis-toolkit/tools/scripts -type f \( -name '*.sh' -o -name dev -o -name pre-commit \) |
            grep -v __pycache__ | sort
    )
    # shellcheck disable=SC2086
    run_tool "$TOOL_SHELLCHECK_IMAGE" shellcheck -x --severity=warning -e SC2034 $shell_scripts
}

command_lint_ps1() {
    powershell_command=$(command -v pwsh || command -v powershell || true)
    if [ -z "$powershell_command" ]; then
        echo "[skipped] pwsh not found: lint:ps1 only runs with PowerShell installed."
        return 0
    fi
    powershell_paths=$(find thesis-toolkit/tools/scripts -type f -name '*.ps1' | sort | sed "s/.*/'&'/" | paste -sd, -)
    analyzer_script="if (-not (Get-Module -ListAvailable PSScriptAnalyzer)) { Write-Host '[skipped] PSScriptAnalyzer is not installed.'; exit 0 }; \$findings = foreach (\$path in @($powershell_paths)) { Invoke-ScriptAnalyzer -Path \$path -Severity Error,Warning -ExcludeRule PSAvoidUsingWriteHost }; if (\$findings) { \$findings | Format-Table -AutoSize | Out-String | Write-Host; exit 1 }"
    if is_dry_run; then
        echo "+ $powershell_command -NoProfile -Command $analyzer_script"
        return 0
    fi
    "$powershell_command" -NoProfile -Command "$analyzer_script"
}

command_lint() {
    failed_steps=
    for step in lint:md lint:tex lint:bib lint:py lint:sh lint:ps1; do
        echo "==> $step"
        "command_$(printf '%s' "$step" | tr : _)" || failed_steps="$failed_steps $step"
    done
    if [ -n "$failed_steps" ]; then
        echo "Failed:$failed_steps" >&2
        return 1
    fi
    echo "All lints passed."
}
