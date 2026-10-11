"""Paridade Python x shell nos comandos que escrevem arquivos: setup, restore, update e hooks."""

from __future__ import annotations

import shutil
import subprocess
from typing import TYPE_CHECKING

import pytest

from project_fixture import SHELL_COMMAND, copy_toolkit, make_archive, run_python, run_shell


pytestmark = pytest.mark.skipif(SHELL_COMMAND is None, reason="precisa do sh")

if TYPE_CHECKING:
    from pathlib import Path

SHELL_DEV = "thesis-toolkit/tools/scripts/shell/dev.sh"
FIRST_TEMPLATE = "abnt/generic"
SECOND_TEMPLATE = "poli-usp/pece/mba-software-engineering"
TRACKED_FILES = ("main.tex", "theme.css", ".env")


@pytest.fixture
def python_project(tmp_path: Path) -> Path:
    """Projeto para a implementação em Python."""
    return copy_toolkit(tmp_path / "python")


@pytest.fixture
def shell_project(tmp_path: Path) -> Path:
    """Projeto para a implementação em shell."""
    return copy_toolkit(tmp_path / "shell")


def _thesis_files(project: Path) -> dict[str, bytes]:
    return {
        name: (project / "thesis" / name).read_bytes()
        for name in TRACKED_FILES
        if (project / "thesis" / name).is_file()
    }


def test_given_setup_when_run_in_both_implementations_then_the_files_are_identical(
    python_project: Path,
    shell_project: Path,
) -> None:
    """Dado ``setup``, quando rodamos em Python e em shell, então main, tema e .env são iguais."""
    python_result = run_python(python_project, "setup", SECOND_TEMPLATE)
    shell_result = run_shell(shell_project, SHELL_DEV, "setup", SECOND_TEMPLATE)
    assert python_result.returncode == 0, python_result.stdout + python_result.stderr
    assert shell_result.returncode == 0, shell_result.stdout + shell_result.stderr
    python_files = _thesis_files(python_project)
    assert set(python_files) == set(TRACKED_FILES)
    assert python_files == _thesis_files(shell_project)
    expected_theme = (
        python_project / "thesis-toolkit" / "templates" / SECOND_TEMPLATE / "css" / "theme.css"
    )
    assert python_files["theme.css"] == expected_theme.read_bytes()


def test_given_a_template_switch_and_restore_when_run_in_both_then_the_results_match(
    python_project: Path,
    shell_project: Path,
) -> None:
    """Dado trocar o template e restaurar, quando rodamos nas duas, então o estado final é igual."""
    for runner, project in ((run_python, python_project), (run_shell, shell_project)):

        def call(*arguments: str, runner=runner, project=project):
            if runner is run_python:
                return run_python(project, *arguments)
            return run_shell(project, SHELL_DEV, *arguments)

        assert call("setup", FIRST_TEMPLATE).returncode == 0
        first_state = _thesis_files(project)
        assert call("setup", SECOND_TEMPLATE).returncode == 0
        assert _thesis_files(project)["theme.css"] != first_state["theme.css"]
        backups = sorted((project / "thesis" / ".local" / "backup").iterdir())
        assert backups, "o setup deveria ter guardado um backup"
        assert (backups[0] / "theme.css").is_file()
        assert call("restore", backups[0].name).returncode == 0
        assert _thesis_files(project)["theme.css"] == first_state["theme.css"]
        assert _thesis_files(project)["main.tex"] == first_state["main.tex"]
    assert _thesis_files(python_project) == _thesis_files(shell_project)


def test_given_update_dry_run_when_run_in_both_then_both_list_the_same_changes(
    python_project: Path,
    shell_project: Path,
    tmp_path: Path,
) -> None:
    """Dado ``update`` em dry-run, quando rodamos nas duas, então a lista de mudanças é a mesma."""
    archive_url = make_archive(tmp_path).as_uri()
    for project in (python_project, shell_project):
        (project / "thesis-toolkit" / "docs" / "templates" / "base.css").write_text(
            "/* editado */\n",
            encoding="utf-8",
        )
    python_result = run_python(
        python_project,
        "update",
        THESIS_TOOLKIT_ARCHIVE_URL=archive_url,
        DEV_DRY_RUN="1",
    )
    shell_result = run_shell(
        shell_project,
        SHELL_DEV,
        "update",
        THESIS_TOOLKIT_ARCHIVE_URL=archive_url,
        DEV_DRY_RUN="1",
    )
    assert python_result.returncode == shell_result.returncode == 0
    assert "[updated]    docs/templates/base.css" in python_result.stdout
    assert "[updated]    docs/templates/base.css" in shell_result.stdout


def _git(project: Path, *arguments: str) -> str:
    completed = subprocess.run(
        ["git", *arguments],
        cwd=project,
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout.strip()


def _install_hooks(runner: str, project: Path) -> subprocess.CompletedProcess[str]:
    if runner == "python":
        return run_python(project, "install:hooks")
    return run_shell(project, SHELL_DEV, "install:hooks")


@pytest.fixture
def hooks_projects(python_project: Path, shell_project: Path) -> dict[str, Path]:
    """Os dois projetos, já como repositórios Git."""
    if shutil.which("git") is None:
        pytest.skip("precisa do git")
    for project in (python_project, shell_project):
        _git(project, "init", "-q")
    return {"python": python_project, "shell": shell_project}


def test_given_no_precommit_when_installing_hooks_then_a_small_shim_is_created(
    hooks_projects: dict[str, Path],
) -> None:
    """Dado nenhum pre-commit, quando instalamos, então nasce um atalho igual nas duas versões."""
    contents = []
    for runner, project in hooks_projects.items():
        result = _install_hooks(runner, project)
        assert result.returncode == 0, result.stdout + result.stderr
        hook = project / ".git" / "hooks" / "pre-commit"
        text = hook.read_text(encoding="utf-8")
        assert "thesis-toolkit/tools/scripts/hooks/pre-commit" in text
        contents.append(text)
        assert "already enabled" in _install_hooks(runner, project).stdout
    assert contents[0] == contents[1]


def test_given_an_existing_precommit_when_installing_hooks_then_it_is_not_touched(
    hooks_projects: dict[str, Path],
) -> None:
    """Dado um pre-commit próprio, quando instalamos, então ele fica como está e há instrução."""
    for runner, project in hooks_projects.items():
        hook = project / ".git" / "hooks" / "pre-commit"
        hook.parent.mkdir(parents=True, exist_ok=True)
        hook.write_text("#!/bin/sh\necho meu-hook\n", encoding="utf-8", newline="\n")
        result = _install_hooks(runner, project)
        assert result.returncode == 0
        assert hook.read_text(encoding="utf-8") == "#!/bin/sh\necho meu-hook\n"
        assert "a pre-commit already exists" in result.stdout
        assert "sh thesis-toolkit/tools/scripts/hooks/pre-commit" in result.stdout


def test_given_the_precommit_framework_when_installing_hooks_then_a_snippet_is_shown(
    hooks_projects: dict[str, Path],
) -> None:
    """Dado o framework pre-commit, quando instalamos, então nada muda e mostra o trecho do YAML."""
    for runner, project in hooks_projects.items():
        (project / ".pre-commit-config.yaml").write_text("repos: []\n", encoding="utf-8")
        result = _install_hooks(runner, project)
        assert result.returncode == 0
        assert "- repo: local" in result.stdout
        assert not (project / ".git" / "hooks" / "pre-commit").exists()


def test_given_a_configured_hooks_path_when_installing_hooks_then_it_is_not_replaced(
    hooks_projects: dict[str, Path],
) -> None:
    """Dado um core.hooksPath próprio, quando instalamos, então ele não é trocado."""
    for runner, project in hooks_projects.items():
        _git(project, "config", "core.hooksPath", ".husky")
        result = _install_hooks(runner, project)
        assert result.returncode == 0
        assert _git(project, "config", "--get", "core.hooksPath") == ".husky"
        assert "was not changed" in result.stdout
