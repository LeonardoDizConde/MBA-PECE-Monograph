r"""Ponto de partida de um trabalho: ``setup <template>`` troca o thesis/main.tex e cria o .env.

Cada template tem em ``thesis-toolkit/templates/<template>/`` um ``main.tex`` (cópia do
thesis/main.tex com a linha
``\templatename`` apontando para ele) e um ``starter.env`` (campos da instituição já
preenchidos). O ``setup`` sobrescreve o ``thesis/main.tex`` (guardando o anterior em
``thesis/.local/backup/<AAAAMMDDHHMM>/``, veja backups.py) e cria o ``.env``, mas nunca
sobrescreve um ``.env`` existente, que tem os dados do aluno.
"""

from __future__ import annotations

import shutil

from devtools.adapters.menu import choose_option
from devtools.common import fail
from devtools.settings import (
    ENVIRONMENT_FILE_NAME,
    INSTITUTIONS_DIRECTORY,
    MAIN_TEX_FILE,
    REPOSITORY_ROOT,
    THEME_CSS_FILE,
)
from devtools.use_cases.backups import create_backup
from devtools.use_cases.templates import list_template_names, read_template_metadata
from devtools.use_cases.thesis_directory import create_thesis_directory


def list_setup_template_names() -> list[str]:
    """Templates que têm main e .env de partida em thesis-toolkit/templates/."""
    return [
        template_name
        for template_name in list_template_names()
        if (INSTITUTIONS_DIRECTORY / template_name / "tex" / "main.tex").is_file()
        and (INSTITUTIONS_DIRECTORY / template_name / "env" / "starter.env").is_file()
    ]


def print_setup_usage() -> None:
    """Mostra como usar o setup e os templates que ele aceita."""
    print("usage: make thesis:setup T=<template>   (or: dev setup <template>)")
    print(
        "Overwrites thesis/main.tex with the template's and creates the .env "
        "(never overwrites an existing one).",
    )
    print("templates:")
    for template_name in list_setup_template_names():
        institution = read_template_metadata(template_name).get("INSTITUTION", "")
        print(f"  {template_name}  {institution}".rstrip())


def choose_template_interactively() -> str | None:
    """Menu com setas para escolher o template; None sem terminal ou se cancelado."""
    names = list_setup_template_names()
    labels = [
        f"{name}  ({read_template_metadata(name).get('INSTITUTION', '')})".replace("  ()", "")
        for name in names
    ]
    chosen_index = choose_option("Which template?", labels)
    return None if chosen_index is None else names[chosen_index]


def _prepare_environment_file(template_name: str) -> None:
    """Cria o .env do template, sem nunca sobrescrever um existente."""
    environment_file = REPOSITORY_ROOT / ENVIRONMENT_FILE_NAME
    if environment_file.exists():
        print(f"{ENVIRONMENT_FILE_NAME} already exists and was kept (delete it to recreate).")
        return
    shutil.copyfile(
        INSTITUTIONS_DIRECTORY / template_name / "env" / "starter.env",
        environment_file,
    )
    print(f"{ENVIRONMENT_FILE_NAME} created. Fill in your name, title, advisor, etc.")


def _switch_main_and_theme(template_name: str) -> None:
    """Troca o main.tex e o tema pelos do template, guardando antes o que for diferente."""
    template_directory = INSTITUTIONS_DIRECTORY / template_name
    new_main = (template_directory / "tex" / "main.tex").read_bytes()
    theme_source = template_directory / "css" / "theme.css"
    theme_changes = (
        theme_source.is_file()
        and THEME_CSS_FILE.is_file()
        and THEME_CSS_FILE.read_bytes() != theme_source.read_bytes()
    )
    main_changes = MAIN_TEX_FILE.is_file() and MAIN_TEX_FILE.read_bytes() != new_main
    if main_changes or theme_changes:
        create_backup()
    MAIN_TEX_FILE.write_bytes(new_main)
    print(f"thesis/main.tex now uses the template '{template_name}'.")
    if theme_source.is_file():
        shutil.copyfile(theme_source, THEME_CSS_FILE)
        print("thesis/theme.css now uses the template's theme (Markdown -> PDF).")


def command_setup(template_name: str | None) -> int:
    """Troca o thesis/main.tex pelo do template e cria o .env; sem template, lista as opções."""
    chosen_name = template_name if template_name is not None else choose_template_interactively()
    if chosen_name is None:
        print_setup_usage()
        return 2
    available_names = list_setup_template_names()
    if chosen_name not in available_names:
        fail(
            f"the template '{chosen_name}' has no main in thesis-toolkit/templates/. "
            f"Available: {', '.join(available_names)}.",
        )
    create_thesis_directory()
    _switch_main_and_theme(chosen_name)
    _prepare_environment_file(chosen_name)
    print("Next step: make thesis:build:main")
    return 0
