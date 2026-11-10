"""Formatação e validações: LaTeX, bibliografia, Markdown e Python."""

from __future__ import annotations

import shutil
import subprocess
import sys
from typing import TYPE_CHECKING

from devtools.ports.runner import is_dry_run, remove_build_cache, run_tool
from devtools.settings import (
    BUILD_CACHE_DIRECTORY_NAME,
    CHKTEX_CONFIG_PATH,
    CHKTEX_FINDING_PATTERN,
    CHKTEX_IGNORED_ERROR_PATTERN,
    CHKTEX_MUTED_WARNING_NUMBERS,
    EXAMPLES_DIRECTORY_NAME,
    LATEX_MAIN_FILE_PATH,
    MARKDOWN_LINT_DOCKER_IMAGE,
    PYTHON_LINT_CONFIG_FILE_NAME,
    PYTHON_LINT_DOCKER_IMAGE,
    PYTHON_SOURCE_DIRECTORY_NAMES,
    REPOSITORY_ROOT,
    SHELL_LINT_DOCKER_IMAGE,
)
from devtools.use_cases.build import find_example_directories
from devtools.use_cases.environment import prepare_latex_environment


if TYPE_CHECKING:
    from collections.abc import Callable


def find_tex_files(*relative_paths: str) -> list[str]:
    """Lista, com barras normais, os .tex dentro dos caminhos dados (arquivo ou pasta)."""
    tex_files: list[str] = []
    for relative_path in relative_paths:
        path = REPOSITORY_ROOT / relative_path
        found_files = [path] if path.is_file() else sorted(path.rglob("*.tex"))
        tex_files += [
            found_file.relative_to(REPOSITORY_ROOT).as_posix() for found_file in found_files
        ]
    return tex_files


def command_format_tex() -> int:
    """Reformata espaços e indentação de todo .tex com o latexindent.

    Usa thesis-toolkit/tools/config/latexindent.yaml para indentar com espaços: o padrão do
    latexindent é
    tabulação, que apareceria dentro dos trechos de código de
    thesis-toolkit/docs/examples/*/snippet.tex.
    Só mexe na formatação; não corrige o que o ``lint:tex`` aponta.
    """
    backups_directory = REPOSITORY_ROOT / BUILD_CACHE_DIRECTORY_NAME / "latexindent-backups"
    backups_directory.mkdir(parents=True, exist_ok=True)
    tex_files = find_tex_files(
        LATEX_MAIN_FILE_PATH,
        "thesis-toolkit/latex",
        "thesis-toolkit/templates",
        "thesis/content",
        EXAMPLES_DIRECTORY_NAME,
    )
    exit_code = run_tool(
        [
            "latexindent",
            "-m",
            "-wd",
            "-l=thesis-toolkit/tools/config/latexindent.yaml",
            "-c",
            f"{BUILD_CACHE_DIRECTORY_NAME}/latexindent-backups",
            "-s",
            *tex_files,
        ],
    ).returncode
    remove_build_cache()
    return exit_code


def command_lint_tex() -> int:
    """Confere os .tex com o chktex (thesis/main.tex e cada example.tex dos exemplos).

    Cada example.tex é uma unidade de compilação separada que o chktex não alcança
    pelos comandos de inclusão de thesis/main.tex. Os avisos silenciados estão em
    ``CHKTEX_MUTED_WARNING_NUMBERS``.
    """
    prepare_latex_environment()
    files_to_check = [
        LATEX_MAIN_FILE_PATH,
        *(
            f"{EXAMPLES_DIRECTORY_NAME}/{example_directory.name}/example.tex"
            for example_directory in find_example_directories()
        ),
    ]
    muted_warning_arguments = [f"-n{number}" for number in CHKTEX_MUTED_WARNING_NUMBERS]
    completed_process = run_tool(
        ["chktex", "-q", "-l", CHKTEX_CONFIG_PATH, *muted_warning_arguments, *files_to_check],
        capture_output=True,
    )
    remove_build_cache()

    printed_standard_output = completed_process.stdout.strip()
    if printed_standard_output:
        print(printed_standard_output)
    for error_line in completed_process.stderr.splitlines():
        if not CHKTEX_IGNORED_ERROR_PATTERN.search(error_line):
            print(error_line, file=sys.stderr)

    has_findings = CHKTEX_FINDING_PATTERN.search(completed_process.stdout) is not None
    return 1 if has_findings else 0


def command_lint_bib() -> int:
    """Valida thesis/content/ref.bib com ``biber --tool``; não reescreve o arquivo.

    As opções do estilo de citação ficam em thesis/content/abnt-options.bib, fora deste
    arquivo, porque o biber rejeita chaves com ``=``.
    """
    completed_process = run_tool(
        [
            "biber",
            "--tool",
            "--validate-datamodel",
            "--nolog",
            "--output-file=-",
            "thesis/content/ref.bib",
        ],
        capture_output=True,
    )
    if completed_process.returncode != 0:
        print(completed_process.stderr.strip(), file=sys.stderr)
    return completed_process.returncode


def run_markdown_lint(*, apply_fixes: bool) -> int:
    """Roda o markdownlint-cli2 em todos os .md, conforme a configuração do toolkit."""
    markdown_lint_command = [
        "markdownlint-cli2",
        "--config",
        "thesis-toolkit/tools/config/markdownlint-cli2.jsonc",
    ]
    if apply_fixes:
        markdown_lint_command.append("--fix")
    return run_tool(
        markdown_lint_command,
        docker_image=MARKDOWN_LINT_DOCKER_IMAGE,
    ).returncode


def command_lint_md() -> int:
    """Confere todos os arquivos Markdown (sem alterar nada)."""
    return run_markdown_lint(apply_fixes=False)


def command_lint_md_fix() -> int:
    """Corrige automaticamente o que o markdownlint sabe corrigir nos arquivos Markdown."""
    return run_markdown_lint(apply_fixes=True)


def command_lint_py() -> int:
    """Confere o código Python das ferramentas com o ruff, em modo restritivo.

    Roda ``ruff check`` (regras em thesis-toolkit/tools/scripts/python/pyproject.toml) e
    ``ruff format --check``. No modo Docker o ruff vem de uma imagem, então não precisa
    ser instalado; no nativo, usa o do PATH.
    """
    exit_codes = [
        run_tool(
            [
                "ruff",
                "check",
                "--no-cache",
                "--config",
                PYTHON_LINT_CONFIG_FILE_NAME,
                *PYTHON_SOURCE_DIRECTORY_NAMES,
            ],
            docker_image=PYTHON_LINT_DOCKER_IMAGE,
        ).returncode,
        run_tool(
            [
                "ruff",
                "format",
                "--check",
                "--no-cache",
                "--config",
                PYTHON_LINT_CONFIG_FILE_NAME,
                *PYTHON_SOURCE_DIRECTORY_NAMES,
            ],
            docker_image=PYTHON_LINT_DOCKER_IMAGE,
        ).returncode,
    ]
    return max(exit_codes)


def find_scripts(*, powershell: bool) -> list[str]:
    """Lista os scripts do toolkit: ``.sh``, o launcher ``dev`` e o hook (ou os ``.ps1``)."""
    scripts_directory = REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts"
    if powershell:
        candidates = list(scripts_directory.rglob("*.ps1"))
    else:
        candidates = [
            *scripts_directory.rglob("*.sh"),
            scripts_directory / "dev",
            scripts_directory / "hooks" / "pre-commit",
        ]
    return sorted(
        candidate.relative_to(REPOSITORY_ROOT).as_posix()
        for candidate in candidates
        if candidate.is_file()
    )


def command_lint_sh() -> int:
    """Confere os scripts em shell com o shellcheck (avisos e erros; SC2034 é falso positivo)."""
    return run_tool(
        ["shellcheck", "-x", "--severity=warning", "-e", "SC2034", *find_scripts(powershell=False)],
        docker_image=SHELL_LINT_DOCKER_IMAGE,
    ).returncode


def command_lint_ps1() -> int:
    """Confere os scripts PowerShell com o PSScriptAnalyzer (só se o pwsh e o módulo existirem)."""
    powershell_command = shutil.which("pwsh") or shutil.which("powershell")
    script_paths = ", ".join(f"'{path}'" for path in find_scripts(powershell=True))
    analyzer_script = (
        "if (-not (Get-Module -ListAvailable PSScriptAnalyzer)) "
        "{ Write-Host '[skipped] PSScriptAnalyzer is not installed.'; exit 0 }; "
        f"$findings = foreach ($path in @({script_paths})) "
        "{ Invoke-ScriptAnalyzer -Path $path -Severity Error,Warning "
        "-ExcludeRule PSAvoidUsingWriteHost }; "
        "if ($findings) { $findings | Format-Table -AutoSize | Out-String | Write-Host; exit 1 }"
    )
    if is_dry_run():
        print(f"+ {powershell_command or 'pwsh'} -NoProfile -Command {analyzer_script}")
        return 0
    if powershell_command is None:
        print("[skipped] pwsh not found: lint:ps1 only runs with PowerShell installed.")
        return 0
    return subprocess.run(
        [powershell_command, "-NoProfile", "-Command", analyzer_script],
        check=False,
        cwd=REPOSITORY_ROOT,
    ).returncode


def command_lint_all() -> int:
    """Roda todos os lints (Markdown, LaTeX, bibliografia, Python, shell e PowerShell)."""
    lint_steps: list[tuple[str, Callable[[], int]]] = [
        ("lint:md", command_lint_md),
        ("lint:tex", command_lint_tex),
        ("lint:bib", command_lint_bib),
        ("lint:py", command_lint_py),
        ("lint:sh", command_lint_sh),
        ("lint:ps1", command_lint_ps1),
    ]
    failed_step_names = []
    for step_name, step_function in lint_steps:
        print(f"==> {step_name}")
        if step_function() != 0:
            failed_step_names.append(step_name)
    if failed_step_names:
        print(f"Failed: {', '.join(failed_step_names)}", file=sys.stderr)
        return 1
    print("All lints passed.")
    return 0
