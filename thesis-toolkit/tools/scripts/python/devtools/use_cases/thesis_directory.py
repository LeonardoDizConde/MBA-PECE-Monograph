"""Criação da pasta do trabalho (thesis/) a partir do esqueleto do toolkit."""

from __future__ import annotations

import shutil

from devtools.settings import THESIS_DIRECTORY, THESIS_SKELETON_DIRECTORY


def create_thesis_directory() -> bool:
    """Cria thesis/ com os arquivos de thesis-toolkit/starter/ que ainda não existem.

    Nunca sobrescreve um arquivo existente, então é seguro rodar em um trabalho em andamento.

    Returns:
        True se algum arquivo foi criado.
    """
    created_any = False
    for source_file in sorted(THESIS_SKELETON_DIRECTORY.rglob("*")):
        if not source_file.is_file():
            continue
        target_file = THESIS_DIRECTORY / source_file.relative_to(THESIS_SKELETON_DIRECTORY)
        if target_file.exists():
            continue
        target_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source_file, target_file)
        created_any = True
    if created_any:
        print("thesis/ created (or completed) from thesis-toolkit/starter/.")
    return created_any
