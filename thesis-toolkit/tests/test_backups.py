"""Testes dos backups do thesis/main.tex e do restore (devtools/use_cases/backups.py), numa pasta temporária."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest


sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "thesis-toolkit" / "tools" / "scripts" / "python")
)

from devtools.use_cases import backups


ABNT_MAIN = "\\newcommand{\\templatename}{abnt}\n"
PUCSP_MAIN = "\\newcommand{\\templatename}{pucsp/computer-science}\n"


@pytest.fixture
def workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Um thesis/main.tex e uma pasta de backups só deste teste."""
    main_file = tmp_path / "main.tex"
    main_file.write_text(ABNT_MAIN, encoding="utf-8")
    monkeypatch.setattr(backups, "MAIN_TEX_FILE", main_file)
    monkeypatch.setattr(backups, "BACKUP_DIRECTORY", tmp_path / "backup")
    monkeypatch.setattr(backups, "THEME_CSS_FILE", tmp_path / "theme.css")
    return tmp_path


def test_given_a_main_when_creating_a_backup_then_it_goes_to_a_timestamped_folder(
    workspace: Path,
) -> None:
    """Dado um thesis/main.tex, quando criamos um backup, então ele vai para uma pasta AAAAMMDDHHMM."""
    backup_id = backups.create_backup()
    assert backup_id is not None
    assert re.fullmatch(r"\d{12}", backup_id)
    assert (workspace / "backup" / backup_id / "main.tex").read_text(encoding="utf-8") == ABNT_MAIN


def test_given_two_backups_in_the_same_minute_when_creating_then_none_is_overwritten(
    workspace: Path,
) -> None:
    """Dados dois backups no mesmo minuto, quando criamos, então nenhum sobrescreve o outro."""
    first = backups.create_backup()
    (workspace / "main.tex").write_text(PUCSP_MAIN, encoding="utf-8")
    second = backups.create_backup()
    assert first != second
    assert len(backups.list_backup_ids()) == 2


def test_given_a_backup_when_restoring_then_main_returns_and_the_current_one_is_saved(
    workspace: Path,
) -> None:
    """Dado um backup, quando restauramos, então o main volta e o atual ganha backup."""
    old_id = backups.create_backup()
    (workspace / "main.tex").write_text(PUCSP_MAIN, encoding="utf-8")
    assert backups.command_restore(old_id) == 0
    assert (workspace / "main.tex").read_text(encoding="utf-8") == ABNT_MAIN
    saved = [
        (workspace / "backup" / backup_id / "main.tex").read_text(encoding="utf-8")
        for backup_id in backups.list_backup_ids()
    ]
    assert PUCSP_MAIN in saved


@pytest.mark.usefixtures("workspace")
def test_given_a_backup_equal_to_the_current_main_when_restoring_then_nothing_is_created() -> None:
    """Dado um backup igual ao main atual, quando restauramos, então nada novo é criado."""
    backup_id = backups.create_backup()
    assert backups.command_restore(backup_id) == 0
    assert len(backups.list_backup_ids()) == 1


def test_given_an_unknown_id_when_restoring_then_it_fails_without_touching_main(
    workspace: Path,
) -> None:
    """Dado um id inexistente, quando restauramos, então falha e o thesis/main.tex fica como está."""
    with pytest.raises(SystemExit):
        backups.command_restore("000000000000")
    assert (workspace / "main.tex").read_text(encoding="utf-8") == ABNT_MAIN


def test_given_a_backup_when_describing_it_then_the_line_shows_date_and_template(
    workspace: Path,
) -> None:
    """Dado um backup, quando o descrevemos, então a linha mostra a data legível e o template."""
    backup_folder = workspace / "backup" / "202610062251"
    backup_folder.mkdir(parents=True)
    (backup_folder / "main.tex").write_text(PUCSP_MAIN, encoding="utf-8")
    assert backups.describe_backup("202610062251") == (
        "202610062251  (2026-10-06 22:51)  pucsp/computer-science"
    )
