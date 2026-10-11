"""Adaptador Docker: monta a linha ``docker run`` de uma ferramenta."""

from __future__ import annotations

from typing import TYPE_CHECKING

from devtools.settings import (
    CONTAINER_WORKING_DIRECTORY,
    DOCKER_IMAGE_EXECUTABLE_PATHS,
    REPOSITORY_ROOT,
)


if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence


def build_container_command(
    docker_image: str,
    command_inside_container: Sequence[str],
    *,
    interactive: bool = False,
    environment: Mapping[str, str] | None = None,
) -> list[str]:
    """Monta a linha ``docker run`` que executa um comando na raiz do repositório.

    O primeiro item do comando vira o ``--entrypoint``, então imagens cuja entrada
    padrão é uma única ferramenta (ruff, markdownlint) recebem o mesmo formato de
    comando que a imagem do TeX Live.

    Args:
        docker_image: imagem Docker a usar.
        command_inside_container: executável e argumentos rodados dentro do container.
        interactive: se verdadeiro, liga o terminal interativo (``-it``).
        environment: variáveis de ambiente a repassar ao container (``-e``).

    Returns:
        A lista de argumentos pronta para ``subprocess.run``.
    """
    executable, *arguments = command_inside_container
    # Algumas imagens não põem o executável no PATH (ruff, mmdc).
    executable = DOCKER_IMAGE_EXECUTABLE_PATHS.get((docker_image, executable), executable)
    docker_arguments = ["docker", "run", "--rm"]
    if interactive:
        docker_arguments.append("-it")
    for variable_name, variable_value in (environment or {}).items():
        docker_arguments += ["-e", f"{variable_name}={variable_value}"]
    docker_arguments += [
        "-v",
        f"{REPOSITORY_ROOT}:{CONTAINER_WORKING_DIRECTORY}",
        "-w",
        CONTAINER_WORKING_DIRECTORY,
        "--entrypoint",
        executable,
        docker_image,
    ]
    return docker_arguments + arguments
