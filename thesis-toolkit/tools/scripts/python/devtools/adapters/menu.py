"""Menu de terminal com setas (↑ ↓, Enter), só com a biblioteca padrão.

Usado pelo ``setup`` quando nenhum template é informado. Funciona no Windows (``msvcrt``) e
em Linux e macOS (``termios``). Fora de um terminal interativo, ``choose_option`` devolve
``None`` e quem chamou cai no modo de listar as opções.
"""

from __future__ import annotations

import os
import sys
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

UP, DOWN, ENTER, CANCEL = "up", "down", "enter", "cancel"
WINDOWS_ARROW_PREFIXES = ("\x00", "\xe0")
WINDOWS_ARROW_CODES = {"H": UP, "P": DOWN}
UNIX_ARROW_CODES = {"A": UP, "B": DOWN}
PLAIN_KEYS = {"\r": ENTER, "\n": ENTER, "\x03": CANCEL, "q": CANCEL, "k": UP, "j": DOWN}
ESCAPE = "\x1b"
POINTER = ">"


def read_key_windows() -> str:
    """Lê uma tecla no Windows e a traduz para UP, DOWN, ENTER, CANCEL ou o próprio caractere."""
    import msvcrt  # ruff: ignore[import-outside-top-level]

    character = msvcrt.getwch()
    if character in WINDOWS_ARROW_PREFIXES:
        return WINDOWS_ARROW_CODES.get(msvcrt.getwch(), "")
    return PLAIN_KEYS.get(character, character)


def read_key_unix() -> str:
    """Lê uma tecla em Linux ou macOS (modo cru do terminal) e a traduz como no Windows."""
    import termios  # ruff: ignore[import-outside-top-level]
    import tty  # ruff: ignore[import-outside-top-level]

    descriptor = sys.stdin.fileno()
    saved_settings = termios.tcgetattr(descriptor)
    try:
        tty.setcbreak(descriptor)
        character = sys.stdin.read(1)
        if character == ESCAPE:
            # Seta = ESC [ A/B. Um ESC sozinho cancela.
            if sys.stdin.read(1) != "[":
                return CANCEL
            return UNIX_ARROW_CODES.get(sys.stdin.read(1), "")
        return PLAIN_KEYS.get(character, character)
    finally:
        termios.tcsetattr(descriptor, termios.TCSADRAIN, saved_settings)


def read_key() -> str:
    """Lê uma tecla, no Windows ou em sistemas Unix."""
    return read_key_windows() if sys.platform == "win32" else read_key_unix()


def next_index(current_index: int, key: str, option_count: int) -> int:
    """Posição do cursor depois de uma tecla: setas andam (com volta), dígito pula."""
    steps = {UP: -1, DOWN: 1}
    if key in steps:
        return (current_index + steps[key]) % option_count
    if key.isdigit() and 1 <= int(key) <= option_count:
        return int(key) - 1
    return current_index


def render_menu(options: Sequence[str], selected_index: int) -> str:
    """Texto do menu, uma opção por linha, com o ponteiro na escolhida."""
    return "\n".join(
        f"  {POINTER if index == selected_index else ' '} {index + 1}. {option}"
        for index, option in enumerate(options)
    )


def is_interactive() -> bool:
    """True quando entrada e saída são um terminal (setas só fazem sentido assim)."""
    return sys.stdin.isatty() and sys.stdout.isatty()


def choose_option(
    title: str,
    options: Sequence[str],
    read_key_function: Callable[[], str] = read_key,
) -> int | None:
    """Mostra o menu e devolve o índice escolhido; None se cancelado ou fora de um terminal."""
    if not options or not is_interactive():
        return None
    if sys.platform == "win32":
        os.system("")  # ruff: ignore[start-process-with-a-shell]- liga as sequências ANSI no console do Windows
    print(f"{title}  (↑ ↓ or 1-{min(len(options), 9)}, Enter confirms, q cancels)")
    selected_index = 0
    menu_height = len(options)
    print(render_menu(options, selected_index))
    while True:
        key = read_key_function()
        if key == CANCEL:
            return None
        if key == ENTER:
            return selected_index
        selected_index = next_index(selected_index, key, len(options))
        # Sobe até o início do menu, apaga e redesenha.
        print(f"\x1b[{menu_height}A\x1b[J{render_menu(options, selected_index)}")
