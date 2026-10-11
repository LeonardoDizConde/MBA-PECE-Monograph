r"""Backups do thesis/main.tex em ``thesis/.local/backup/<AAAAMMDDHHMM>/`` e o comando ``restore``.

Toda troca do ``thesis/main.tex`` (``setup`` ou ``restore``) guarda antes o arquivo atual numa pasta
com a data e a hora (ano, mês, dia, hora e minuto). ``restore`` volta um deles; como também
passa pela troca, o thesis/main.tex de antes do restore ganha o seu próprio backup e nada se perde.
"""

from __future__ import annotations

import shutil
from datetime import datetime

from devtools.adapters.menu import choose_option
from devtools.common import fail
from devtools.settings import (
    BACKUP_DIRECTORY,
    BACKUP_TIMESTAMP_FORMAT,
    MAIN_TEX_FILE,
    THEME_CSS_FILE,
)
from devtools.use_cases.templates import TEMPLATE_NAME_PATTERN


BACKUP_FILE_NAME = "main.tex"
BACKUP_THEME_FILE_NAME = "theme.css"


def create_backup() -> str | None:
    """Copia o thesis/main.tex atual para uma pasta nova de backup.

    Devolve o id do backup (ou None, se não houver main).
    """
    if not MAIN_TEX_FILE.is_file():
        return None
    backup_id = datetime.now().strftime(BACKUP_TIMESTAMP_FORMAT)  # ruff: ignore[call-datetime-now-without-tzinfo]
    suffix_number = 1
    unique_id = backup_id
    while (BACKUP_DIRECTORY / unique_id).exists():  # dois backups no mesmo minuto
        suffix_number += 1
        unique_id = f"{backup_id}-{suffix_number}"
    backup_folder = BACKUP_DIRECTORY / unique_id
    backup_folder.mkdir(parents=True)
    shutil.copyfile(MAIN_TEX_FILE, backup_folder / BACKUP_FILE_NAME)
    if THEME_CSS_FILE.is_file():
        shutil.copyfile(THEME_CSS_FILE, backup_folder / BACKUP_THEME_FILE_NAME)
    print(f"previous thesis/main.tex saved in thesis/.local/backup/{unique_id}/")
    return unique_id


def list_backup_ids() -> list[str]:
    """Ids dos backups, do mais novo para o mais antigo."""
    if not BACKUP_DIRECTORY.is_dir():
        return []
    return sorted(
        (
            folder.name
            for folder in BACKUP_DIRECTORY.iterdir()
            if (folder / BACKUP_FILE_NAME).is_file()
        ),
        reverse=True,
    )


def describe_backup(backup_id: str) -> str:
    """Linha do menu: id, data legível e o template que aquele thesis/main.tex usava."""
    source = (BACKUP_DIRECTORY / backup_id / BACKUP_FILE_NAME).read_text(encoding="utf-8")
    found = TEMPLATE_NAME_PATTERN.search(source)
    template_name = found.group("name") if found else "?"
    stamp = backup_id[:12]
    readable = f"{stamp[0:4]}-{stamp[4:6]}-{stamp[6:8]} {stamp[8:10]}:{stamp[10:12]}"
    return f"{backup_id}  ({readable})  {template_name}"


def print_restore_usage() -> None:
    """Mostra como usar o restore e os backups existentes."""
    print("usage: make thesis:restore B=<id>   (or: dev restore <id>)")
    print("Restores thesis/main.tex from a backup (the current one is backed up too).")
    backup_ids = list_backup_ids()
    if not backup_ids:
        print("No backups yet (they are created when setup replaces thesis/main.tex).")
        return
    print("backups, newest first:")
    for backup_id in backup_ids:
        print(f"  {describe_backup(backup_id)}")


def choose_backup_interactively() -> str | None:
    """Menu com setas para escolher o backup; None sem terminal, sem backups ou cancelado."""
    backup_ids = list_backup_ids()
    chosen_index = choose_option(
        "Which backup to restore?",
        [describe_backup(backup_id) for backup_id in backup_ids],
    )
    return None if chosen_index is None else backup_ids[chosen_index]


def command_restore(backup_id: str | None) -> int:
    """Restaura o thesis/main.tex de um backup, guardando antes o atual; sem id, abre o menu."""
    if backup_id is None:
        backup_id = choose_backup_interactively()
        if backup_id is None:
            print_restore_usage()
            return 2
    backup_file = BACKUP_DIRECTORY / backup_id / BACKUP_FILE_NAME
    if not backup_file.is_file():
        fail(f"backup '{backup_id}' does not exist. See the list with: make thesis:restore")
    if MAIN_TEX_FILE.is_file() and MAIN_TEX_FILE.read_bytes() == backup_file.read_bytes():
        print("the current thesis/main.tex is already identical to this backup; nothing to do.")
        return 0
    create_backup()
    shutil.copyfile(backup_file, MAIN_TEX_FILE)
    backup_theme = BACKUP_DIRECTORY / backup_id / BACKUP_THEME_FILE_NAME
    if backup_theme.is_file():
        shutil.copyfile(backup_theme, THEME_CSS_FILE)
    print(f"thesis/main.tex restored from backup {backup_id}.")
    return 0
