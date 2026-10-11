"""Confere se as versões declaradas em lugares diferentes concordam entre si.

ruff (versão exata):
    - ``thesis-toolkit/tools/scripts/python/requirements.txt`` (``ruff==X``);
    - ``RUFF_VERSION`` e a tag de ``RUFF_IMAGE`` em ``thesis-toolkit/tools/scripts/tools.env``,
    o arquivo
      de imagens e versões lido também pela implementação em shell.

Python:
    - o ``.tool-versions`` (asdf, mise, vfox) é a fonte da versão; só gera um
      aviso quando o Python do computador é outro, pois quem desenvolve pode estar
      instalando a indicada. A pipeline usa a implementação em shell e não
      depende de Python.
"""

from __future__ import annotations

import re
import sys
from typing import TYPE_CHECKING

from devtools.settings import REPOSITORY_ROOT, TOOLS_ENVIRONMENT


if TYPE_CHECKING:
    from pathlib import Path

TOOL_VERSIONS_FILE = REPOSITORY_ROOT / ".tool-versions"
REQUIREMENTS_FILE = (
    REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "python" / "requirements.txt"
)

TOOL_VERSIONS_PYTHON_PATTERN = re.compile(r"^python\s+(?P<version>\d+(?:\.\d+)*)", re.MULTILINE)
REQUIREMENTS_RUFF_PATTERN = re.compile(r"^ruff==(?P<version>\S+)", re.MULTILINE)
IMAGE_TAG_PATTERN = re.compile(r":(?P<version>[^:/]+)$")
MAJOR_MINOR_PARTS = 2


def read_first_match(file_path: Path, pattern: re.Pattern[str]) -> str | None:
    """Devolve o grupo ``version`` da primeira ocorrência do padrão, ou ``None``."""
    if not file_path.is_file():
        return None
    found_match = pattern.search(file_path.read_text(encoding="utf-8"))
    return found_match.group("version") if found_match else None


def to_major_minor(version_text: str) -> str:
    """Reduz ``3.14.6`` a ``3.14``."""
    return ".".join(version_text.split(".")[:MAJOR_MINOR_PARTS])


def collect_ruff_versions() -> dict[str, str | None]:
    """Reúne a versão do ruff declarada em cada lugar."""
    image_tag_match = IMAGE_TAG_PATTERN.search(TOOLS_ENVIRONMENT.get("RUFF_IMAGE", ""))
    return {
        "thesis-toolkit/tools/scripts/python/requirements.txt": read_first_match(
            REQUIREMENTS_FILE,
            REQUIREMENTS_RUFF_PATTERN,
        ),
        "thesis-toolkit/tools/scripts/tools.env (RUFF_VERSION)": TOOLS_ENVIRONMENT.get(
            "RUFF_VERSION",
        ),
        "thesis-toolkit/tools/scripts/tools.env (tag de RUFF_IMAGE)": (
            image_tag_match.group("version") if image_tag_match else None
        ),
    }


def report_agreement(title: str, versions: dict[str, str | None]) -> bool:
    """Imprime a tabela de versões e diz se todas as encontradas concordam.

    Fontes ausentes (``None``) são avisadas e não contam como divergência, exceto
    quando nenhuma versão foi encontrada.
    """
    print(f"== {title}")
    comparable_versions: dict[str, str] = {}
    for source_name, version_text in versions.items():
        if version_text is None:
            print(f"  [warning] {source_name}: not found (ignored)")
            continue
        comparable_versions[source_name] = version_text
        print(f"  {source_name}: {version_text}")
    distinct_versions = set(comparable_versions.values())
    if len(distinct_versions) == 1:
        print(f"  [ok] all agree: {distinct_versions.pop()}")
        return True
    print(f"  [ERROR] versions differ: {', '.join(sorted(distinct_versions)) or 'none'}")
    return False


def command_check_versions() -> int:
    """Confere se o ruff tem a mesma versão em todos os lugares onde é declarado."""
    ruff_ok = report_agreement("ruff", collect_ruff_versions())

    host_python = ".".join(str(part) for part in sys.version_info[:3])
    expected_python = read_first_match(TOOL_VERSIONS_FILE, TOOL_VERSIONS_PYTHON_PATTERN)
    if expected_python and to_major_minor(expected_python) != to_major_minor(host_python):
        print(
            f"[warning] this computer's Python is {host_python}; the project expects "
            f"{expected_python}. Install it with asdf, mise, vfox or pyenv "
            "(thesis-toolkit/docs/guides/en/01-getting-started.md).",
        )
    return 0 if ruff_ok else 1
