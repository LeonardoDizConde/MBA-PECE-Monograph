"""Porta de execução das ferramentas externas (latexmk, chktex, ruff...), em dois modos.

- ``docker`` (padrão): cada comando roda num container, então nada precisa estar
  instalado além do Docker.
- ``native``: o comando roda direto no computador, para quem já tem o TeX Live
  (e as demais ferramentas) instalado e prefere não usar o Docker.

O modo é escolhido pela opção ``--runner`` do ``dev.py`` ou pela variável de
ambiente ``DEV_RUNNER``. Os adaptadores estão em ``adapters/docker.py`` e
``adapters/native.py``; os casos de uso só conhecem as funções deste módulo.
"""

from __future__ import annotations

import datetime
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path
from typing import TYPE_CHECKING

from devtools.adapters.docker import build_container_command
from devtools.adapters.native import build_native_command, find_native_executable
from devtools.common import fail
from devtools.settings import (
    BUILD_CACHE_DIRECTORY_NAME,
    DEFAULT_RUNNER_NAME,
    DRY_RUN_VARIABLE_NAME,
    LOG_DIRECTORY_NAME,
    LOG_TAIL_LINES,
    NATIVE_RUNNER_NAME,
    REPOSITORY_ROOT,
    TEXLIVE_DOCKER_IMAGE,
)


if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence

# Dicionário (e não variável global) para o modo poder ser trocado sem ``global``.
SELECTED_RUNNER = {"name": DEFAULT_RUNNER_NAME}
# Nome do comando em execução (vira o prefixo do arquivo de log) e o log já aberto neste processo.
LOG_STATE: dict[str, str | None] = {"command": "dev", "path": None}


def select_runner(runner_name: str) -> None:
    """Define se os comandos rodam em ``docker`` ou ``native``."""
    SELECTED_RUNNER["name"] = runner_name


def set_log_command_name(command_name: str) -> None:
    """Define o prefixo do arquivo de log (``build:main`` vira ``build-main``)."""
    LOG_STATE["command"] = command_name.replace(":", "-")


def log_file_path() -> Path:
    """O arquivo de log deste processo (``thesis/.local/logs/<comando>-<data>.log``).

    É criado na primeira chamada e reaproveitado até o fim do comando, para que todos os passos
    (diagramas, LaTeX, Ghostscript) fiquem no mesmo arquivo.
    """
    if LOG_STATE["path"] is None:
        timestamp = datetime.datetime.now().astimezone().strftime("%Y%m%d-%H%M%S")
        log_directory = REPOSITORY_ROOT / LOG_DIRECTORY_NAME
        log_directory.mkdir(parents=True, exist_ok=True)
        LOG_STATE["path"] = str(log_directory / f"{LOG_STATE['command']}-{timestamp}.log")
        print(f"    log: {LOG_DIRECTORY_NAME}/{LOG_STATE['command']}-{timestamp}.log")
    return Path(str(LOG_STATE["path"]))


def show_log_tail(log_path: Path) -> None:
    """Mostra no terminal as últimas linhas do log quando um passo falha."""
    lines = log_path.read_text(encoding="utf-8", errors="replace").splitlines()
    print("\n".join(lines[-LOG_TAIL_LINES:]), file=sys.stderr)
    print(
        f"error: step failed; full output in {log_path.relative_to(REPOSITORY_ROOT)}",
        file=sys.stderr,
    )


def is_dry_run() -> bool:
    """Diz se só devemos mostrar os comandos (``DEV_DRY_RUN``)."""
    return bool(os.environ.get(DRY_RUN_VARIABLE_NAME))


def is_tool_installed(executable_name: str) -> bool:
    """Diz se a ferramenta existe no PATH do computador (usado pelo ``check`` no modo nativo)."""
    return find_native_executable(executable_name) is not None


def is_native_runner() -> bool:
    """Diz se o modo atual executa as ferramentas direto no computador."""
    return SELECTED_RUNNER["name"] == NATIVE_RUNNER_NAME


def run_tool(  # ruff: ignore[too-many-arguments]  # opções nomeadas, só por palavra-chave
    command: Sequence[str],
    *,
    docker_image: str = TEXLIVE_DOCKER_IMAGE,
    interactive: bool = False,
    capture_output: bool = False,
    environment: Mapping[str, str] | None = None,
    log_output: bool = False,
) -> subprocess.CompletedProcess[str]:
    """Executa uma ferramenta (no Docker ou nativa, conforme o modo) e devolve o resultado.

    Args:
        command: executável e argumentos, como se digitados no terminal.
        docker_image: imagem usada no modo Docker (ignorada no modo nativo).
        interactive: liga o terminal interativo (só faz sentido no modo Docker).
        capture_output: captura stdout e stderr em vez de mostrá-los.
        environment: variáveis de ambiente extras para a ferramenta.
        log_output: grava a saída da ferramenta no log (thesis/.local/logs/) em vez de mostrá-la;
            se ela falhar, o final do log aparece no terminal.
    """
    dry_run = is_dry_run()
    if is_native_runner():
        full_command = [command[0], *command[1:]] if dry_run else build_native_command(command)
    else:
        full_command = build_container_command(
            docker_image,
            command,
            interactive=interactive,
            environment=environment,
        )
    if dry_run:
        print("+ " + shlex.join(full_command))
        return subprocess.CompletedProcess(full_command, 0, stdout="", stderr="")
    log_path = log_file_path() if log_output and not (interactive or capture_output) else None
    try:
        completed_process = _execute(
            full_command,
            capture_output=capture_output,
            environment=environment,
            log_path=log_path,
        )
    except FileNotFoundError:
        fail(
            "the 'docker' command was not found. Install Docker "
            "(https://docs.docker.com/get-docker/) and try again, or use the "
            f"native runner (--runner {NATIVE_RUNNER_NAME}) with TeX Live installed.",
        )
    if log_path is not None and completed_process.returncode != 0:
        show_log_tail(log_path)
    return completed_process


def _execute(
    full_command: Sequence[str],
    *,
    capture_output: bool,
    environment: Mapping[str, str] | None,
    log_path: Path | None,
) -> subprocess.CompletedProcess[str]:
    """Roda o comando; com ``log_path``, a saída vai para o arquivo em vez do terminal."""
    options = {
        "cwd": REPOSITORY_ROOT,
        "text": True,
        "encoding": "utf-8",
        "errors": "replace",
        "env": {**os.environ, **environment} if environment else None,
    }
    if log_path is None:
        return subprocess.run(full_command, check=False, capture_output=capture_output, **options)
    with log_path.open("a", encoding="utf-8") as log_file:
        log_file.write(f"$ {shlex.join(full_command)}\n")
        log_file.flush()
        return subprocess.run(
            full_command,
            check=False,
            stdout=log_file,
            stderr=subprocess.STDOUT,
            **options,
        )


def run_tool_or_exit(
    command: Sequence[str],
    *,
    docker_image: str = TEXLIVE_DOCKER_IMAGE,
    log_output: bool = False,
) -> None:
    """Executa uma ferramenta e encerra o programa se ela falhar."""
    completed_process = run_tool(command, docker_image=docker_image, log_output=log_output)
    if completed_process.returncode != 0:
        sys.exit(completed_process.returncode)


def remove_build_cache() -> None:
    """Apaga a pasta thesis/.cache.

    No modo Docker, os arquivos dela são criados pelo container (usuário root); no
    Linux o usuário comum não consegue apagá-los, então a remoção também acontece
    no container. No modo nativo, os arquivos são do próprio usuário.
    """
    if is_native_runner():
        shutil.rmtree(REPOSITORY_ROOT / BUILD_CACHE_DIRECTORY_NAME, ignore_errors=True)
    else:
        run_tool(["rm", "-rf", BUILD_CACHE_DIRECTORY_NAME])
