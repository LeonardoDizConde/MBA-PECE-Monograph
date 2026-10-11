"""Linha de comando: um subcomando por tarefa."""

from __future__ import annotations

import argparse
import os
from typing import TYPE_CHECKING

from devtools.common import enable_utf8_console
from devtools.ports.runner import select_runner, set_log_command_name
from devtools.settings import (
    DEFAULT_RUNNER_NAME,
    RUNNER_ENVIRONMENT_VARIABLE_NAME,
    RUNNER_NAMES,
)
from devtools.use_cases.backups import command_restore
from devtools.use_cases.build import (
    command_build,
    command_build_all,
    command_clean,
    command_clean_all,
    command_examples,
    command_optimize,
)
from devtools.use_cases.diagrams import command_diagrams
from devtools.use_cases.environment import (
    command_env,
    command_generate_latex_environment,
)
from devtools.use_cases.help import command_help_en, command_help_es, command_help_pt
from devtools.use_cases.lint import (
    command_format_tex,
    command_lint_all,
    command_lint_bib,
    command_lint_md,
    command_lint_md_fix,
    command_lint_ps1,
    command_lint_py,
    command_lint_sh,
    command_lint_tex,
)
from devtools.use_cases.scaffold import command_setup
from devtools.use_cases.setup import command_check, command_install_hooks, command_shell
from devtools.use_cases.templates import command_template
from devtools.use_cases.update import command_update
from devtools.use_cases.versions import command_check_versions


if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

RUNNER_BANNERS = {
    "docker": "[mode: Python + Docker] Python builds the docker run command",
    "native": "[mode: Python native] tools installed on this computer, no Docker",
}

# Comandos que não executam ferramentas externas, então não mostram o modo.
COMMANDS_WITHOUT_EXTERNAL_TOOLS = frozenset(
    {
        "env",
        "env:tex",
        "template",
        "setup",
        "restore",
        "update",
        "check:versions",
        "install:hooks",
        "help:pt",
        "help:en",
        "help:es",
    },
)

SIMPLE_COMMANDS: dict[str, tuple[Callable[[], int], str]] = {
    "help:pt": (command_help_pt, "ajuda em português"),
    "help:en": (command_help_en, "help in English"),
    "help:es": (command_help_es, "ayuda en español"),
    "env": (command_env, "create the .env from the .env.example"),
    "template": (command_template, "list the templates and mark the one in thesis/main.tex"),
    "env:tex": (
        command_generate_latex_environment,
        "generate only thesis/.cache/env.tex from the .env",
    ),
    "build:diagrams": (
        command_diagrams,
        "convert the Mermaid (.mmd) and BPMN (.bpmn) diagrams to PDF",
    ),
    "build:main": (command_build, "compile thesis/main.tex and save the PDF in thesis/output/"),
    "build:examples": (command_examples, "compile the PDFs in thesis-toolkit/docs/examples/"),
    "build:all": (command_build_all, "compile thesis/main.tex and the examples"),
    "clean": (command_clean, "remove the LaTeX auxiliary files"),
    "clean:all": (command_clean_all, "clean everything, including thesis/.cache/"),
    "format:tex": (command_format_tex, "reformat the .tex files"),
    "lint": (command_lint_all, "run all the lints"),
    "lint:md": (command_lint_md, "check the Markdown files"),
    "lint:md:fix": (command_lint_md_fix, "fix what can be fixed in the Markdown files"),
    "lint:tex": (command_lint_tex, "check the .tex files (chktex)"),
    "lint:bib": (command_lint_bib, "validate thesis/content/ref.bib (biber)"),
    "lint:py": (command_lint_py, "check the Python code (ruff)"),
    "lint:sh": (command_lint_sh, "check the shell scripts (shellcheck)"),
    "lint:ps1": (command_lint_ps1, "check the PowerShell scripts (PSScriptAnalyzer, if present)"),
    "shell": (command_shell, "open a shell inside the container"),
    "check": (command_check, "check Python, Docker (or native TeX Live) and Make"),
    "check:versions": (
        command_check_versions,
        "check that the ruff version agrees across files",
    ),
    "install:hooks": (
        command_install_hooks,
        "enable the pre-commit git hook (thesis-toolkit/tools/scripts/hooks/)",
    ),
}


def build_argument_parser() -> argparse.ArgumentParser:
    """Cria o analisador de argumentos com um subcomando por tarefa."""
    argument_parser = argparse.ArgumentParser(
        prog="dev.py",
        description="Builds, validates and configures the academic work.",
    )
    argument_parser.add_argument(
        "--runner",
        choices=RUNNER_NAMES,
        default=os.environ.get(RUNNER_ENVIRONMENT_VARIABLE_NAME, DEFAULT_RUNNER_NAME),
        help=(
            "docker: tools run in containers (default); native: they use the TeX Live "
            "and the other tools installed on this computer. "
            f"Also: the {RUNNER_ENVIRONMENT_VARIABLE_NAME} variable."
        ),
    )
    subcommands = argument_parser.add_subparsers(dest="command_name", required=True)
    for command_name, (command_function, help_text) in SIMPLE_COMMANDS.items():
        subcommands.add_parser(command_name, help=help_text).set_defaults(
            command_function=command_function,
        )

    setup_parser = subcommands.add_parser(
        "setup",
        help=(
            "replace thesis/main.tex with the template's "
            "(thesis-toolkit/templates/) and create the .env"
        ),
    )
    setup_parser.add_argument(
        "template_name",
        nargs="?",
        default=None,
        help="template name (without it, lists the options)",
    )

    restore_parser = subcommands.add_parser(
        "restore",
        help=(
            "restore thesis/main.tex from a backup in thesis/.local/backup/ "
            "(the current one is backed up too)"
        ),
    )
    restore_parser.add_argument(
        "backup_id",
        nargs="?",
        default=None,
        help="backup id (YYYYMMDDHHMM); without it, opens an arrow-key menu",
    )

    update_parser = subcommands.add_parser(
        "update",
        help="update thesis-toolkit from the official repository",
    )
    update_parser.add_argument(
        "reference",
        nargs="?",
        default=None,
        help="release, branch or commit of the official toolkit (default: the latest release)",
    )
    update_parser.add_argument(
        "--yes",
        action="store_true",
        help="apply without asking (required without a terminal)",
    )
    update_parser.add_argument(
        "--force",
        action="store_true",
        help="update even with uncommitted changes or when already on the latest version",
    )

    optimize_parser = subcommands.add_parser(
        "optimize",
        help=("reduce the size of PDFs (Ghostscript): one file, or all of thesis-toolkit/docs/"),
    )
    optimize_parser.add_argument(
        "pdf_path",
        nargs="?",
        default=None,
        help=(
            "input PDF, inside the repository; without it, optimizes all of thesis-toolkit/docs/"
        ),
    )
    optimize_parser.add_argument(
        "output_path",
        nargs="?",
        default=None,
        help="output PDF (default: <name>-optimized.pdf next to the input)",
    )
    return argument_parser


def main(command_line_arguments: Sequence[str] | None = None) -> int:
    """Ponto de entrada: interpreta a linha de comando e executa o subcomando pedido."""
    # Garante acentos corretos mesmo em terminais Windows que não usam UTF-8.
    enable_utf8_console()
    parsed_arguments = build_argument_parser().parse_args(command_line_arguments)
    select_runner(parsed_arguments.runner)
    command_name = parsed_arguments.command_name
    set_log_command_name(command_name)
    # Comandos com argumentos próprios (os demais vêm de SIMPLE_COMMANDS).
    commands_with_arguments: dict[str, Callable[[], int]] = {
        "setup": lambda: command_setup(parsed_arguments.template_name),
        "restore": lambda: command_restore(parsed_arguments.backup_id),
        "update": lambda: command_update(
            reference=parsed_arguments.reference,
            assume_yes=parsed_arguments.yes,
            force=parsed_arguments.force,
        ),
        "optimize": lambda: command_optimize(
            parsed_arguments.pdf_path,
            parsed_arguments.output_path,
        ),
    }
    if command_name == "optimize" or command_name not in COMMANDS_WITHOUT_EXTERNAL_TOOLS:
        print(RUNNER_BANNERS[parsed_arguments.runner])
    if command_name in commands_with_arguments:
        return commands_with_arguments[command_name]()
    return parsed_arguments.command_function()
