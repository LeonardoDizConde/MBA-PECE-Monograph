"""Ajuda da linha de comando em português, inglês e espanhol.

Os textos ficam em ``thesis-toolkit/tools/scripts/help/<idioma>.txt`` (um arquivo por idioma,
os mesmos
para a
implementação em shell). A ajuda em português do ``make`` sem argumentos é só ASCII porque
o ``make`` não troca a página de código do console; estas saem pelas ferramentas.
"""

from __future__ import annotations

from devtools.common import fail
from devtools.settings import REPOSITORY_ROOT


HELP_DIRECTORY = REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "help"


def print_help(language: str) -> int:
    """Imprime ``thesis-toolkit/tools/scripts/help/<idioma>.txt``."""
    help_file = HELP_DIRECTORY / f"{language}.txt"
    if not help_file.is_file():
        fail(f"não há ajuda no idioma '{language}'.")
    print(help_file.read_text(encoding="utf-8"), end="")
    return 0


def command_help_pt() -> int:
    """Ajuda em português."""
    return print_help("pt")


def command_help_en() -> int:
    """Ajuda em inglês."""
    return print_help("en")


def command_help_es() -> int:
    """Ajuda em espanhol."""
    return print_help("es")
