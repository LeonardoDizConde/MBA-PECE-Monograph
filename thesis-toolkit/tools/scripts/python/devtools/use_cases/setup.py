"""Comandos de apoio: shell no container, conferência de requisitos e git hooks."""

from __future__ import annotations

import shutil
import subprocess
import sys

from devtools.common import fail
from devtools.ports.runner import is_native_runner, is_tool_installed, run_tool
from devtools.settings import (
    DOCKER_RUNNER_NAME,
    GIT_HOOKS_DIRECTORY_NAME,
    MINIMUM_PYTHON_VERSION,
    NATIVE_OPTIONAL_EXECUTABLES,
    NATIVE_REQUIRED_EXECUTABLES,
    REPOSITORY_ROOT,
)


def command_shell() -> int:
    """Abre um shell interativo dentro do container do TeX Live (para depuração)."""
    if is_native_runner():
        fail(f"'shell' only exists in Docker mode (--runner {DOCKER_RUNNER_NAME}).")
    return run_tool(["bash"], interactive=True).returncode


def check_python() -> bool:
    """Confere a versão do Python e imprime o resultado."""
    python_version_text = ".".join(str(part) for part in sys.version_info[:3])
    if sys.version_info >= MINIMUM_PYTHON_VERSION:
        print(f"[ok] Python {python_version_text}")
        return True
    minimum_version_text = ".".join(str(part) for part in MINIMUM_PYTHON_VERSION)
    print(f"[missing] Python {minimum_version_text}+ (found {python_version_text})")
    return False


def check_docker() -> bool:
    """Confere se o Docker está instalado e em execução e imprime o resultado."""
    if shutil.which("docker") is None:
        print("[missing] Docker: install it from https://docs.docker.com/get-docker/")
        return False
    docker_info_process = subprocess.run(
        ["docker", "info"],
        check=False,
        capture_output=True,
        cwd=REPOSITORY_ROOT,
    )
    if docker_info_process.returncode == 0:
        print("[ok] Docker installed and running")
        return True
    print("[warning] Docker is installed but not running: open Docker Desktop.")
    return False


def check_native_tools() -> bool:
    """Confere as ferramentas do modo nativo (TeX Live etc.) no PATH."""
    all_required_found = True
    for executable_name in NATIVE_REQUIRED_EXECUTABLES:
        if not is_tool_installed(executable_name):
            print(f"[missing] {executable_name} (install TeX Live and Ghostscript)")
            all_required_found = False
        else:
            print(f"[ok] {executable_name}")
    for executable_name in NATIVE_OPTIONAL_EXECUTABLES:
        found_text = "[ok]" if is_tool_installed(executable_name) else "[optional] missing:"
        print(f"{found_text} {executable_name} (only for the Markdown and Python lints)")
    return all_required_found


def check_make() -> None:
    """Informa se o Make existe; ele é opcional."""
    if shutil.which("make") is None:
        print(
            "[optional] Make not found: "
            "use 'python thesis-toolkit/tools/scripts/python/dev.py <command>'.",
        )
    else:
        print("[ok] Make")


def command_check() -> int:
    """Confere os requisitos do modo atual: Python mais Docker, ou Python mais TeX Live."""
    python_ok = check_python()
    tools_ok = check_native_tools() if is_native_runner() else check_docker()
    check_make()
    return 0 if python_ok and tools_ok else 1


HOOK_MARKER = "# thesis-toolkit: pre-commit"
PRE_COMMIT_FRAMEWORK_SNIPPET = f"""  - repo: local
    hooks:
      - id: thesis-toolkit
        name: thesis-toolkit (versions + lint)
        entry: sh {GIT_HOOKS_DIRECTORY_NAME}/pre-commit
        language: system
        pass_filenames: false"""


def _git_output(*arguments: str) -> str:
    """Saída do ``git`` (vazia se o comando falhar), a partir da raiz do repositório."""
    completed_process = subprocess.run(
        ["git", *arguments],
        check=False,
        cwd=REPOSITORY_ROOT,
        capture_output=True,
        text=True,
    )
    return completed_process.stdout.strip() if completed_process.returncode == 0 else ""


def _hooks_path_conflict() -> str | None:
    """Mensagem se o repositório já usa outro ``core.hooksPath`` (husky e afins)."""
    current_hooks_path = _git_output("config", "--get", "core.hooksPath")
    if not current_hooks_path or current_hooks_path == GIT_HOOKS_DIRECTORY_NAME:
        return None
    return (
        f"core.hooksPath already points to {current_hooks_path}/; it was not changed.\n"
        "To use the toolkit hook, call it from your pre-commit: "
        f"sh {GIT_HOOKS_DIRECTORY_NAME}/pre-commit"
    )


def _framework_conflict() -> str | None:
    """Mensagem se o projeto usa o framework pre-commit (``.pre-commit-config.yaml``)."""
    if not (REPOSITORY_ROOT / ".pre-commit-config.yaml").is_file():
        return None
    return (
        ".pre-commit-config.yaml found (pre-commit framework); nothing was changed.\n"
        "To use the toolkit, add to `repos:`:\n" + PRE_COMMIT_FRAMEWORK_SNIPPET
    )


def _existing_hook_conflict() -> str | None:
    """Mensagem se já existe um ``pre-commit`` (que não seja o nosso) em ``.git/hooks``."""
    hook_path = _git_output("rev-parse", "--git-path", "hooks/pre-commit")
    hook_file = REPOSITORY_ROOT / hook_path if hook_path else None
    if hook_file is None or not hook_file.is_file():
        return None
    if HOOK_MARKER in hook_file.read_text(encoding="utf-8", errors="replace"):
        return "hooks already enabled (the toolkit pre-commit is in .git/hooks)."
    return (
        f"a pre-commit already exists at {hook_path}; it was not changed.\n"
        f"To use the toolkit hook, add to yours: sh {GIT_HOOKS_DIRECTORY_NAME}/pre-commit"
    )


def command_install_hooks() -> int:
    """Ativa o pre-commit do toolkit sem tocar em hooks, caminhos ou frameworks que já existem.

    Se não houver nenhum pre-commit, cria um ``.git/hooks/pre-commit`` pequeno que chama o do
    toolkit (nenhuma configuração do Git é alterada e os outros hooks continuam valendo).
    """
    for conflict_checker in (_hooks_path_conflict, _framework_conflict, _existing_hook_conflict):
        message = conflict_checker()
        if message:
            print(message)
            return 0
    hook_path = _git_output("rev-parse", "--git-path", "hooks/pre-commit")
    if not hook_path:
        fail("could not find the hooks folder (is this directory a git repository?).")
    hook_file = REPOSITORY_ROOT / hook_path
    hook_file.parent.mkdir(parents=True, exist_ok=True)
    hook_file.write_text(
        "#!/bin/sh\n"
        f"{HOOK_MARKER} (versions + lint). Created by `make thesis:install:hooks`.\n"
        f'exec sh {GIT_HOOKS_DIRECTORY_NAME}/pre-commit "$@"\n',
        encoding="utf-8",
        newline="\n",
    )
    hook_file.chmod(0o755)
    print(f"hooks enabled: created {hook_path} calling {GIT_HOOKS_DIRECTORY_NAME}/pre-commit.")
    print("To skip once: git commit --no-verify")
    return 0
