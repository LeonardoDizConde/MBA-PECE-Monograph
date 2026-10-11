"""Utilitários dos testes dos scripts que escrevem na raiz do projeto (setup-root, update, make).

Cada teste monta um "projeto" temporário com uma cópia do ``thesis-toolkit/`` e roda os scripts de
verdade nele, então nada toca no repositório que está sendo testado.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
TOOLKIT_SOURCE = REPOSITORY_ROOT / "thesis-toolkit"
SHELL_COMMAND = shutil.which("sh")
IGNORED_NAMES = {"__pycache__", ".cache", ".pytest_cache", ".ruff_cache", ".toolkit-version"}


def copy_toolkit(destination: Path) -> Path:
    """Copia o thesis-toolkit/ para ``destination/thesis-toolkit`` e devolve a raiz do projeto."""
    shutil.copytree(
        TOOLKIT_SOURCE,
        destination / "thesis-toolkit",
        ignore=shutil.ignore_patterns(*IGNORED_NAMES, "*.pdf", "*.docx"),
    )
    return destination


def toolkit_environment(**extra: str) -> dict[str, str]:
    """Ambiente sem terminal e sem variáveis do usuário que mudariam o comportamento."""
    environment = dict(os.environ)
    for name in ("DEV_IMPL", "DEV_RUNNER", "DEV_DRY_RUN", "THESIS_TOOLKIT_ARCHIVE_URL"):
        environment.pop(name, None)
    environment["THESIS_NO_TTY"] = "1"
    environment.update(extra)
    return environment


def run_shell(
    project: Path,
    script: str,
    *arguments: str,
    **environment: str,
) -> subprocess.CompletedProcess[str]:
    """Roda ``sh <script> <argumentos>`` a partir da raiz do projeto, sem terminal."""
    assert SHELL_COMMAND is not None
    return subprocess.run(
        [SHELL_COMMAND, script, *arguments],
        cwd=project,
        env=toolkit_environment(**environment),
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def run_python(
    project: Path,
    *arguments: str,
    **environment: str,
) -> subprocess.CompletedProcess[str]:
    """Roda ``python dev.py <argumentos>`` a partir da raiz do projeto."""
    dev_script = project / "thesis-toolkit" / "tools" / "scripts" / "python" / "dev.py"
    return subprocess.run(
        [sys.executable, str(dev_script), *arguments],
        cwd=project,
        env=toolkit_environment(**environment),
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def make_archive(
    destination: Path, *, top_directory: str = "brazilian-thesis-latex-templates-main"
) -> Path:
    """Cria um .tar.gz do thesis-toolkit/ atual, como o GitHub entregaria (uma pasta no topo)."""
    archive = destination / "toolkit.tar.gz"
    with tarfile.open(archive, "w:gz") as bundle:
        for path in sorted(TOOLKIT_SOURCE.rglob("*")):
            if path.is_dir() or IGNORED_NAMES & set(path.parts) or path.suffix in {".pdf", ".docx"}:
                continue
            relative = path.relative_to(REPOSITORY_ROOT).as_posix()
            bundle.add(path, arcname=f"{top_directory}/{relative}")
    return archive


def snapshot(directory: Path) -> dict[str, bytes]:
    """Conteúdo de todos os arquivos de ``directory`` (para comparar antes e depois)."""
    return {
        path.relative_to(directory).as_posix(): path.read_bytes()
        for path in sorted(directory.rglob("*"))
        if path.is_file()
    }
