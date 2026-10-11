"""Adaptador nativo: usa as ferramentas instaladas no computador (TeX Live, Ghostscript...)."""

from __future__ import annotations

import shutil
from typing import TYPE_CHECKING

from devtools.common import fail
from devtools.settings import DOCKER_RUNNER_NAME, NATIVE_EXECUTABLE_ALTERNATIVE_NAMES


if TYPE_CHECKING:
    from collections.abc import Sequence


def find_native_executable(executable_name: str) -> str | None:
    """Procura o executável no PATH, tentando os nomes alternativos (ex.: gs no Windows)."""
    for candidate_name in NATIVE_EXECUTABLE_ALTERNATIVE_NAMES.get(
        executable_name,
        (executable_name,),
    ):
        found_path = shutil.which(candidate_name)
        if found_path is not None:
            return found_path
    return None


def build_native_command(command: Sequence[str]) -> list[str]:
    """Troca o nome do executável pelo caminho achado no PATH; encerra se não existir."""
    executable, *arguments = command
    found_path = find_native_executable(executable)
    if found_path is None:
        fail(
            f"the tool '{executable}' was not found in PATH. Install it "
            f"(see thesis-toolkit/docs/guides/en/01-getting-started.md) or use the Docker "
            f"runner (--runner {DOCKER_RUNNER_NAME}).",
        )
    return [found_path, *arguments]
