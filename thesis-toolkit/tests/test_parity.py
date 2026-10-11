"""Paridade entre as duas implementações das ferramentas (Python e shell).

As duas existem de propósito (quem não quer Python usa o shell), então este teste fecha o risco
de divergirem em silêncio: mesmos comandos, mesmas opções passadas a cada ferramenta e o mesmo
``thesis/.cache/env.tex`` byte a byte. Não usa PDF nem Docker (``DEV_DRY_RUN=1`` só mostra os comandos).
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
PYTHON_ENTRY = [
    sys.executable,
    str(REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "python" / "dev.py"),
]
SHELL_ENTRY = [
    "sh",
    str(REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "shell" / "dev.sh"),
]
TOOLS = ("latexmk", "gs", "chktex", "biber", "markdownlint-cli2", "latexindent", "mmdc", "ruff")
# Opções cujo valor é um caminho que muda entre as implementações: compara só o nome.
PATH_VALUED_OPTIONS = ("-sOutputFile", "-outdir", "-o", "-l")
DRY_RUN_COMMANDS = (
    "build:main",
    "build:examples",
    "build:all",
    "lint:md",
    "lint:tex",
    "lint:bib",
    "lint:py",
    "format:tex",
    "optimize",
)
ENVIRONMENT_FOR_COMPARISON = {
    "AUTHOR": "Maria da Silva & Cia_100%",
    "YEAR": "2026",
    "TITLE": "Análise de $custos {reais}",
    "UNIVERSITY": "Universidade X",
    "SCHOOL": "Escola Y",
    "PROGRAM": "Programa Z",
    "ADVISOR": "João #1",
    "AREA": "Área ~ ^ \\ ",
    "LOCAL": "São Paulo",
}

pytestmark = [
    pytest.mark.skipif(shutil.which("sh") is None, reason="sh não encontrado"),
    # Todos escrevem o mesmo thesis/.cache/env.tex da raiz: com pytest-xdist (--dist loadgroup),
    # o grupo roda num processo só, em sequência, em vez de um sobrescrever o arquivo do outro.
    pytest.mark.xdist_group("repository-cache"),
]


def run(entry: list[str], *arguments: str, extra_environment: dict[str, str] | None = None) -> str:
    """Roda uma implementação em modo dry-run e devolve saída padrão e de erro juntas."""
    environment = {**os.environ, "DEV_DRY_RUN": "1", **(extra_environment or {})}
    completed = subprocess.run(
        [*entry, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=environment,
        cwd=REPOSITORY_ROOT,
        check=False,
    )
    return completed.stdout + completed.stderr


def options_per_tool(output: str) -> dict[str, set[str]]:
    """Opções (começam com ``-``) passadas a cada ferramenta nas linhas do dry-run."""
    found: dict[str, set[str]] = {}
    for tool in TOOLS:
        pattern = rf"(?<![\w./-]){re.escape(tool)}(?![\w./-])\s+(.*)"
        for match in re.finditer(pattern, output):
            command_text = re.split(r"\|\||&&|;|\)", match.group(1))[0]
            found.setdefault(tool, set()).update(_normalized_options(command_text))
    return found


def _normalized_options(command_text: str) -> set[str]:
    """As opções (``-x``/``--y``) de uma linha de comando, sem o valor dos caminhos."""
    options = set()
    for token in command_text.split():
        option = token.strip("'\"")
        if option.startswith("-"):
            name = option.split("=")[0]
            options.add(name if name in PATH_VALUED_OPTIONS else option)
    return options


@pytest.mark.parametrize("command", DRY_RUN_COMMANDS)
def test_given_a_command_when_dry_running_both_then_each_tool_gets_the_same_options(
    command: str,
) -> None:
    """Dado um comando, quando o simulamos nas duas implementações, então cada ferramenta recebe as mesmas opções."""
    python_options = options_per_tool(run(PYTHON_ENTRY, command))
    shell_options = options_per_tool(run(SHELL_ENTRY, command))
    assert python_options == shell_options


def shell_command_names() -> set[str]:
    """Comandos listados no ``usage`` do dev.sh."""
    source = (
        REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "shell" / "dev.sh"
    ).read_text(encoding="utf-8")
    usage = source.split("usage() {", 1)[1].split("EOF", 2)[1]
    return {line.split()[0] for line in usage.splitlines() if re.match(r"^  [a-z]", line)}


def python_command_names() -> set[str]:
    """Subcomandos do dev.py (lidos do --help), sem a ajuda por idioma, que o shell trata à parte."""
    help_text = run(PYTHON_ENTRY, "--help")
    command_list = next(item for item in re.findall(r"\{([^}]+)\}", help_text) if "env" in item)
    return {name for name in command_list.split(",") if not name.startswith("help:")}


def test_given_both_implementations_when_listing_commands_then_the_names_match() -> None:
    """Dadas as duas implementações, quando listamos os comandos, então os nomes são os mesmos."""
    assert python_command_names() == shell_command_names()


def test_given_the_same_data_when_generating_env_tex_then_both_files_are_identical() -> None:
    """Dados os mesmos dados, quando geramos o env.tex, então os dois arquivos são idênticos byte a byte."""
    generated = REPOSITORY_ROOT / "thesis/.cache" / "env.tex"
    outputs = []
    for entry in (PYTHON_ENTRY, SHELL_ENTRY):
        run(entry, "env:tex", extra_environment=ENVIRONMENT_FOR_COMPARISON)
        outputs.append(generated.read_bytes())
    assert outputs[0] == outputs[1]
