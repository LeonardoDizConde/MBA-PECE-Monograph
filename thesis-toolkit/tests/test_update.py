"""Testes do update.sh: confirmação, backup, arquivos próprios mantidos e guarda do Git."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

from project_fixture import SHELL_COMMAND, copy_toolkit, make_archive, run_shell, snapshot


pytestmark = pytest.mark.skipif(SHELL_COMMAND is None, reason="precisa do sh")

UPDATE = "thesis-toolkit/tools/scripts/update.sh"
EDITED_FILE = "thesis-toolkit/docs/templates/base.css"


@pytest.fixture
def archive(tmp_path_factory: pytest.TempPathFactory) -> str:
    """URL file:// de um .tar.gz com o toolkit atual (o 'repositório oficial')."""
    directory = tmp_path_factory.mktemp("archive")
    return make_archive(directory).as_uri()


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """Um projeto com o toolkit copiado e um arquivo do toolkit editado pelo usuário."""
    copy_toolkit(tmp_path)
    (tmp_path / EDITED_FILE).write_text("/* minha edicao */\n", encoding="utf-8")
    return tmp_path


def test_given_no_yes_and_no_terminal_when_updating_then_it_refuses_and_changes_nothing(
    project: Path,
    archive: str,
) -> None:
    """Dado um update sem --yes e sem terminal, quando rodamos, então recusa e não grava nada."""
    before = snapshot(project)
    result = run_shell(project, UPDATE, THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert result.returncode == 1
    assert "--yes" in result.stdout + result.stderr
    assert snapshot(project) == before


def test_given_dry_run_when_updating_then_it_lists_changes_without_writing(
    project: Path,
    archive: str,
) -> None:
    """Dado --dry-run, quando rodamos, então lista o que mudaria e não grava."""
    before = snapshot(project)
    result = run_shell(project, UPDATE, "--dry-run", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert result.returncode == 0
    assert "base.css" in result.stdout
    assert snapshot(project) == before


def test_given_yes_when_updating_then_files_are_replaced_and_the_old_ones_backed_up(
    project: Path,
    archive: str,
) -> None:
    """Dado --yes, quando atualizamos, então o arquivo editado é trocado e fica no backup."""
    custom = project / "thesis-toolkit" / "templates" / "meu" / "curso" / "tex" / "template.tex"
    custom.parent.mkdir(parents=True)
    custom.write_text("% meu template\n", encoding="utf-8")
    thesis_before = (project / "thesis").exists()
    result = run_shell(project, UPDATE, "--yes", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert result.returncode == 0, result.stdout + result.stderr
    restored = (project / EDITED_FILE).read_text(encoding="utf-8")
    assert restored != "/* minha edicao */\n"
    backups = list((project / "thesis" / ".local" / "backup").glob("toolkit-*"))
    assert len(backups) == 1
    saved = backups[0] / "docs" / "templates" / "base.css"
    assert saved.read_text(encoding="utf-8") == "/* minha edicao */\n"
    assert custom.read_text(encoding="utf-8") == "% meu template\n"
    assert (project / "thesis-toolkit" / ".toolkit-version").is_file()
    assert thesis_before is False
    assert (project / "thesis" / "main.tex").is_file()


def test_given_an_already_updated_toolkit_when_updating_again_then_nothing_is_replaced(
    project: Path,
    archive: str,
) -> None:
    """Dado um toolkit já atualizado, quando atualizamos de novo, então não há nada a trocar."""
    run_shell(project, UPDATE, "--yes", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    before = snapshot(project / "thesis-toolkit")
    result = run_shell(project, UPDATE, "--yes", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert result.returncode == 0
    assert "nothing to update" in result.stdout
    assert snapshot(project / "thesis-toolkit") == before


@pytest.mark.skipif(shutil.which("git") is None, reason="precisa do git")
def test_given_uncommitted_changes_when_updating_then_it_refuses_unless_forced(
    project: Path,
    archive: str,
) -> None:
    """Dado alterações não commitadas, quando atualizamos, então recusa; --force aplica."""
    _git(project, "init", "-q")
    _git(project, "add", "-A")
    _git(project, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "base")
    (project / EDITED_FILE).write_text("/* mudei de novo */\n", encoding="utf-8")
    refused = run_shell(project, UPDATE, "--yes", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert refused.returncode == 1
    assert "uncommitted" in refused.stderr
    forced = run_shell(project, UPDATE, "--yes", "--force", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert forced.returncode == 0, forced.stdout + forced.stderr


@pytest.mark.skipif(shutil.which("git") is None, reason="precisa do git")
def test_given_only_the_version_file_untracked_when_updating_then_the_guard_does_not_block(
    project: Path,
    archive: str,
) -> None:
    """Dado só o .toolkit-version novo, quando atualizamos, então a guarda do Git não bloqueia."""
    (project / EDITED_FILE).unlink()
    shutil.copy(
        Path(__file__).resolve().parents[1] / "docs" / "templates" / "base.css",
        project / EDITED_FILE,
    )
    _git(project, "init", "-q")
    _git(project, "add", "-A")
    _git(project, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "base")
    (project / "thesis-toolkit" / ".toolkit-version").write_text("r ref sha\n", encoding="utf-8")
    result = run_shell(project, UPDATE, "--yes", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert result.returncode == 0, result.stdout + result.stderr


def test_given_an_invalid_reference_when_updating_then_it_is_rejected(project: Path) -> None:
    """Dado uma ref com caracteres perigosos, quando atualizamos, então é recusada antes de tudo."""
    result = run_shell(project, UPDATE, "main;touch pwned", "--yes")
    assert result.returncode == 2
    assert not (project / "pwned").exists()


def _git(project: Path, *arguments: str) -> None:
    subprocess.run(["git", *arguments], cwd=project, check=True, capture_output=True)


def test_given_a_release_tag_when_updating_then_the_version_file_takes_the_tag_version(
    project: Path,
    archive: str,
) -> None:
    """Dado uma tag vX.Y.Z, quando atualizamos, então o arquivo de versão fica com X.Y.Z."""
    result = run_shell(project, UPDATE, "v9.8.7", "--yes", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "-> 9.8.7" in result.stdout
    version_file = project / "thesis-toolkit" / ".thesis-toolkit.version"
    assert version_file.read_text(encoding="utf-8").strip() == "9.8.7"


def test_given_a_fork_env_var_when_updating_then_that_repository_is_used(
    project: Path, archive: str
) -> None:
    """Dado THESIS_TOOLKIT_REPOSITORY, quando atualizamos, então o repositório vem dele (qualquer fork)."""
    result = run_shell(
        project,
        UPDATE,
        "--dry-run",
        THESIS_TOOLKIT_ARCHIVE_URL=archive,
        THESIS_TOOLKIT_REPOSITORY="acme/meu-fork-do-toolkit",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "acme/meu-fork-do-toolkit" in result.stdout


def test_given_no_repository_configured_when_updating_then_it_asks_for_one(
    project: Path, archive: str
) -> None:
    """Dado um tools.env sem TOOLKIT_REPOSITORY, quando atualizamos, então pede o repositório (nada fixo no código)."""
    tools_env = project / "thesis-toolkit" / "tools" / "scripts" / "tools.env"
    lines = tools_env.read_text(encoding="utf-8").splitlines()
    kept = [line for line in lines if not line.startswith("TOOLKIT_REPOSITORY=")]
    tools_env.write_text("\n".join(kept) + "\n", encoding="utf-8")
    result = run_shell(project, UPDATE, "--dry-run", THESIS_TOOLKIT_ARCHIVE_URL=archive)
    assert result.returncode == 2
    assert "TOOLKIT_REPOSITORY" in result.stderr
