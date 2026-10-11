r"""Templates de formatação (thesis-toolkit/templates/<nome>/tex/template.tex).

Também lê qual deles o thesis/main.tex usa.

O template é definido SÓ no ``thesis/main.tex``, na linha ``\\newcommand{\\templatename}{...}``.
Não existe variável de ambiente, ``.env`` nem opção da pipeline que o troque; estas
ferramentas apenas leem o ``thesis/main.tex`` (para nomear o PDF e conferir que o template
existe).
"""

from __future__ import annotations

import re

from devtools.common import fail
from devtools.settings import INSTITUTIONS_DIRECTORY, MAIN_TEX_FILE


TEMPLATE_NAME_PATTERN = re.compile(
    r"^\\newcommand\{\\templatename\}\{(?P<name>[^}]+)\}",
    re.MULTILINE,
)


def list_template_names() -> list[str]:
    """Lista os templates disponíveis em thesis-toolkit/templates/.

    O nome de um template é o caminho até a pasta do curso, a partir de ``templates/``:
    ``<instituição>/[<sub-instituição>/]<curso>`` (ex.: ``poli-usp/pece/mba-software-engineering``).
    A pasta do curso tem as subpastas por tipo de arquivo: ``tex/``, ``env/``, ``meta/``, ``word/``.
    """
    return sorted(
        template_file.parent.parent.relative_to(INSTITUTIONS_DIRECTORY).as_posix()
        for template_file in INSTITUTIONS_DIRECTORY.glob("**/tex/template.tex")
    )


def template_file_name_slug(template_name: str) -> str:
    """O nome do template sem barras, para usar em nome de arquivo (``poli-usp-pece-...``)."""
    return template_name.replace("/", "-")


def check_template_exists(template_name: str) -> None:
    """Encerra com uma mensagem útil se o template não existir."""
    available_template_names = list_template_names()
    if template_name not in available_template_names:
        fail(
            f"the template '{template_name}' does not exist. "
            f"Available: {', '.join(available_template_names)}.",
        )


def read_template_name() -> str:
    """Lê o template do thesis/main.tex e confere se ele existe em thesis-toolkit/templates/."""
    found_match = TEMPLATE_NAME_PATTERN.search(MAIN_TEX_FILE.read_text(encoding="utf-8"))
    if found_match is None:
        fail("could not find \\newcommand{\\templatename}{...} in thesis/main.tex.")
    template_name = found_match.group("name").strip()
    check_template_exists(template_name)
    return template_name


def read_template_metadata(template_name: str) -> dict[str, str]:
    """Lê ``thesis-toolkit/templates/<nome>/meta/template.meta`` (``CHAVE=valor``, ``#`` comenta).

    Sem o arquivo, devolve um dicionário vazio.
    """
    metadata_file = INSTITUTIONS_DIRECTORY / template_name / "meta" / "template.meta"
    if not metadata_file.is_file():
        return {}
    metadata: dict[str, str] = {}
    for raw_line in metadata_file.read_text(encoding="utf-8").splitlines():
        stripped_line = raw_line.strip()
        if stripped_line and not stripped_line.startswith("#") and "=" in stripped_line:
            key, _, value = stripped_line.partition("=")
            metadata[key.strip()] = value.strip()
    return metadata


def command_template() -> int:
    """Lista os templates, com instituição, curso e descrição, e marca o do thesis/main.tex."""
    configured_template_name = read_template_name()
    print("available templates (the one in thesis/main.tex is marked):")
    for template_name in list_template_names():
        is_current = template_name == configured_template_name
        marker = "*" if is_current else " "
        print(f"  {marker} {template_name}{' (current)' if is_current else ''}")
        metadata = read_template_metadata(template_name)
        for label, key in (
            ("institution", "INSTITUTION"),
            ("course", "COURSE"),
            ("about", "DESCRIPTION"),
        ):
            if metadata.get(key):
                print(f"      {label}: {metadata[key]}")
    print("To switch, edit \\newcommand{\\templatename}{...} in thesis/main.tex.")
    print("To add your institution's template: CONTRIBUTING.md.")
    return 0
