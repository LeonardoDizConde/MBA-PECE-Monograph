"""Testes do menu com setas (devtools/adapters/menu.py), sem terminal de verdade."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest


sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "thesis-toolkit" / "tools" / "scripts" / "python")
)

from devtools.adapters import menu


OPTIONS = ["abnt/generic", "pucsp/computer-science", "poli-usp/pece/mba-software-engineering"]


def scripted_keys(*keys: str):
    """Leitor de teclas que devolve as teclas dadas, em ordem."""
    iterator = iter(keys)
    return lambda: next(iterator)


@pytest.mark.parametrize(
    ("start", "key", "expected"),
    [(0, menu.DOWN, 1), (2, menu.DOWN, 0), (0, menu.UP, 2), (1, "3", 2), (1, "9", 1), (1, "x", 1)],
)
def test_given_a_cursor_when_pressing_a_key_then_it_moves_with_wraparound(
    start: int, key: str, expected: int
) -> None:
    """Dado o cursor, quando apertamos uma tecla, então ele anda, dá a volta e ignora o inválido."""
    assert menu.next_index(start, key, len(OPTIONS)) == expected


def test_given_a_selection_when_rendering_then_only_that_line_has_the_pointer() -> None:
    """Dada uma seleção, quando desenhamos o menu, então só a linha escolhida tem o ponteiro."""
    lines = menu.render_menu(OPTIONS, 1).splitlines()
    assert [line.lstrip().startswith(menu.POINTER) for line in lines] == [False, True, False]


def test_given_a_terminal_when_pressing_down_and_enter_then_the_second_option_is_chosen(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Dado um terminal, quando descemos e damos Enter, então a segunda opção é escolhida."""
    monkeypatch.setattr(menu, "is_interactive", lambda: True)
    reader = scripted_keys(menu.DOWN, menu.ENTER)
    assert menu.choose_option("t", OPTIONS, reader) == 1


def test_given_a_terminal_when_cancelling_then_nothing_is_chosen(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Dado um terminal, quando cancelamos, então nenhuma opção é devolvida."""
    monkeypatch.setattr(menu, "is_interactive", lambda: True)
    assert menu.choose_option("t", OPTIONS, scripted_keys(menu.DOWN, menu.CANCEL)) is None


def test_given_no_terminal_when_choosing_then_the_menu_is_skipped() -> None:
    """Dado que não há terminal, quando pedimos o menu, então ele não aparece (None)."""
    assert menu.choose_option("t", OPTIONS, scripted_keys(menu.ENTER)) is None
