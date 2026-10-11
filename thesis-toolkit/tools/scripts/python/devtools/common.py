"""Utilitários de uso geral das ferramentas."""

from __future__ import annotations

import ctypes
import sys
from typing import NoReturn


WINDOWS_UTF8_CODE_PAGE = 65001


def fail(message: str) -> NoReturn:
    """Mostra a mensagem de erro e encerra o programa com código 1."""
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def enable_utf8_console() -> None:
    """Faz o terminal mostrar acentos certos.

    O Python já escreve em UTF-8, mas o cmd e o PowerShell do Windows costumam usar a página
    de código 850 e mostram "disponÃ­veis" no lugar de "disponíveis". Trocar a página de
    código do console para UTF-8 (65001) resolve; em outros sistemas não há nada a fazer.
    """
    for output_stream in (sys.stdout, sys.stderr):
        output_stream.reconfigure(encoding="utf-8", errors="replace")
    if sys.platform == "win32" and sys.stdout.isatty():
        ctypes.windll.kernel32.SetConsoleOutputCP(WINDOWS_UTF8_CODE_PAGE)
