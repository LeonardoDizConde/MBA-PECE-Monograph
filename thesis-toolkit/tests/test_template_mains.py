r"""Testes dos pontos de partida em thesis-toolkit/templates/ (usados por ``make thesis:setup``).

Não usam PDF: conferem que cada template tem main e .env de partida, e que os mains não
se afastam do thesis/main.tex (só a linha ``\templatename`` pode mudar).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "python"))

from devtools.settings import INSTITUTIONS_DIRECTORY, REQUIRED_ENVIRONMENT_KEYS
from devtools.use_cases.templates import TEMPLATE_NAME_PATTERN, list_template_names


TEMPLATE_NAMES = list_template_names()


def without_template_line(tex_source: str) -> str:
    """O thesis/main.tex sem a linha que escolhe o template."""
    return TEMPLATE_NAME_PATTERN.sub("", tex_source)


@pytest.mark.parametrize("template_name", TEMPLATE_NAMES)
def test_given_a_template_when_looking_in_mains_then_it_has_a_main_and_an_env(
    template_name: str,
) -> None:
    """Dado um template, quando olhamos thesis-toolkit/templates/, então há um .tex, um .env de partida e um tema CSS."""
    assert (INSTITUTIONS_DIRECTORY / template_name / "tex" / "main.tex").is_file()
    assert (INSTITUTIONS_DIRECTORY / template_name / "env" / "starter.env").is_file()
    assert (INSTITUTIONS_DIRECTORY / template_name / "css" / "theme.css").is_file()


@pytest.mark.parametrize("template_name", TEMPLATE_NAMES)
def test_given_an_example_main_when_reading_its_template_then_it_names_itself(
    template_name: str,
) -> None:
    r"""Dado um main de exemplo, quando lemos o \templatename, então ele aponta para o próprio template."""
    source = (INSTITUTIONS_DIRECTORY / template_name / "tex" / "main.tex").read_text(
        encoding="utf-8"
    )
    found = TEMPLATE_NAME_PATTERN.search(source)
    assert found is not None
    assert found.group("name") == template_name


@pytest.mark.parametrize("template_name", TEMPLATE_NAMES)
def test_given_an_example_main_when_comparing_with_main_tex_then_only_the_template_differs(
    template_name: str,
) -> None:
    """Dado um main de exemplo, quando comparamos com o thesis/main.tex, então só a linha do template difere."""
    example = (INSTITUTIONS_DIRECTORY / template_name / "tex" / "main.tex").read_text(
        encoding="utf-8"
    )
    current = (REPOSITORY_ROOT / "thesis/main.tex").read_text(encoding="utf-8")
    assert without_template_line(example) == without_template_line(current)


@pytest.mark.parametrize("template_name", TEMPLATE_NAMES)
def test_given_an_example_env_when_listing_keys_then_every_required_key_is_there(
    template_name: str,
) -> None:
    """Dado um .env de partida, quando listamos as chaves, então todas as obrigatórias existem."""
    source = (INSTITUTIONS_DIRECTORY / template_name / "env" / "starter.env").read_text(
        encoding="utf-8"
    )
    keys = set(re.findall(r"^([A-Z_]+)=", source, re.MULTILINE))
    assert set(REQUIRED_ENVIRONMENT_KEYS) <= keys
