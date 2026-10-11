"""Atualização do thesis-toolkit a partir do repositório oficial (``make thesis:update``).

A lógica fica em ``tools/scripts/update.sh`` (``update.ps1`` no Windows sem sh): é um script
independente, que se copia para um arquivo temporário antes de substituir o ``thesis-toolkit/``
(que contém o próprio script). Aqui só o localizamos e o chamamos.
"""

from __future__ import annotations

import shutil
import subprocess

from devtools.common import fail
from devtools.ports.runner import is_dry_run
from devtools.settings import REPOSITORY_ROOT


UPDATE_SCRIPTS_DIRECTORY = REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts"


def build_update_command(*, reference: str | None, assume_yes: bool, force: bool) -> list[str]:
    """Monta o comando do ``update.sh`` (ou do ``update.ps1``, se não houver sh)."""
    shell_script = UPDATE_SCRIPTS_DIRECTORY / "update.sh"
    powershell_script = UPDATE_SCRIPTS_DIRECTORY / "update.ps1"
    shell_command = shutil.which("sh")
    if shell_command and shell_script.is_file():
        arguments = [reference] if reference else []
        arguments += ["--yes"] if assume_yes else []
        arguments += ["--force"] if force else []
        arguments += ["--dry-run"] if is_dry_run() else []
        return [shell_command, str(shell_script), *arguments]
    powershell_command = shutil.which("pwsh") or shutil.which("powershell")
    if powershell_command is None or not powershell_script.is_file():
        fail("sh (Git Bash, Linux, macOS) or PowerShell is required to update.")
    powershell_arguments = [reference] if reference else []
    powershell_arguments += ["-Yes"] if assume_yes else []
    powershell_arguments += ["-Force"] if force else []
    powershell_arguments += ["-DryRun"] if is_dry_run() else []
    return [
        powershell_command,
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        str(powershell_script),
        *powershell_arguments,
    ]


def command_update(*, reference: str | None, assume_yes: bool = False, force: bool = False) -> int:
    """Atualiza o thesis-toolkit (``reference``: release, branch ou commit; padrão, a última)."""
    command = build_update_command(reference=reference, assume_yes=assume_yes, force=force)
    return subprocess.run(command, check=False, cwd=REPOSITORY_ROOT).returncode
