"""A tabela de regras do guia 16 vem das docstrings dos testes (rules_table.py)."""

from __future__ import annotations

import rules_table


def test_given_the_tests_when_comparing_with_guide_16_then_the_rules_table_is_current() -> None:
    """Dados os testes, quando comparamos com o guia 16, então a tabela de regras está em dia."""
    assert rules_table.GUIDE_FILE.read_text(encoding="utf-8") == rules_table.updated_guide(), (
        "rode make thesis:docs:rules"
    )
