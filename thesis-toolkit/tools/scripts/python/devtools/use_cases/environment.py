"""Configuração do trabalho: leitura do .env e geração do ``thesis/.cache/env.tex``.

Os valores vêm de três camadas, cada uma vencendo a anterior:

1. padrões das chaves opcionais (``OPTIONAL_ENVIRONMENT_KEY_DEFAULTS``);
2. o arquivo ``.env`` (em pipeline, na falta dele, o ``.env.example``);
3. variáveis de ambiente do processo com o nome das chaves (não vazias). É assim
   que a pipeline do GitHub informa autor, título etc.
"""

from __future__ import annotations

import os
import re
import shutil
import unicodedata
from typing import TYPE_CHECKING

from devtools.common import fail
from devtools.settings import (
    BUILD_CACHE_DIRECTORY_NAME,
    CONTINUOUS_INTEGRATION_VARIABLE_NAME,
    ENVIRONMENT_ESCAPED_CHARACTER_PATTERN,
    ENVIRONMENT_EXAMPLE_FILE_NAME,
    ENVIRONMENT_FILE_NAME,
    ENVIRONMENT_LINE_PATTERN,
    GENERATED_LATEX_ENVIRONMENT_FILE_NAME,
    LATEX_SPECIAL_CHARACTER_PATTERN,
    LATEX_SPECIAL_CHARACTER_REPLACEMENTS,
    OPTIONAL_ENVIRONMENT_KEY_DEFAULTS,
    REPOSITORY_ROOT,
    REQUIRED_ENVIRONMENT_KEYS,
)
from devtools.use_cases.templates import read_template_name
from devtools.use_cases.thesis_directory import create_thesis_directory


if TYPE_CHECKING:
    from pathlib import Path

MINIMUM_QUOTED_VALUE_LENGTH = 2


def parse_environment_file(environment_file: Path) -> dict[str, str]:
    """Lê um arquivo .env no formato CHAVE="valor", uma por linha.

    O arquivo NÃO é executado como shell. Valores entre aspas duplas aceitam a barra
    invertida para escrever barra, aspas, cifrão e crase literais; entre aspas simples
    ou sem aspas, o texto é usado como está. Linhas vazias e comentários (``#``) são
    ignorados.
    """
    parsed_values: dict[str, str] = {}
    for raw_line in environment_file.read_text(encoding="utf-8").splitlines():
        stripped_line = raw_line.strip()
        line_match = ENVIRONMENT_LINE_PATTERN.match(stripped_line)
        if not stripped_line or stripped_line.startswith("#") or line_match is None:
            continue
        raw_value = line_match.group("value").strip()
        is_quoted = len(raw_value) >= MINIMUM_QUOTED_VALUE_LENGTH and raw_value[0] == raw_value[-1]
        if is_quoted and raw_value[0] == '"':
            value = ENVIRONMENT_ESCAPED_CHARACTER_PATTERN.sub(r"\1", raw_value[1:-1])
        elif is_quoted and raw_value[0] == "'":
            value = raw_value[1:-1]
        else:
            value = raw_value
        parsed_values[line_match.group("key")] = value
    return parsed_values


def is_running_in_continuous_integration() -> bool:
    """Diz se o programa roda numa pipeline (variável de ambiente ``CI`` preenchida)."""
    return bool(os.environ.get(CONTINUOUS_INTEGRATION_VARIABLE_NAME))


def select_environment_source_file() -> Path | None:
    """Escolhe o arquivo-base de valores: o .env, ou o .env.example numa pipeline.

    Returns:
        O caminho do arquivo, ou ``None`` se não houver (e então só valem as
        variáveis de ambiente do processo).
    """
    environment_file = REPOSITORY_ROOT / ENVIRONMENT_FILE_NAME
    if environment_file.is_file():
        return environment_file
    if is_running_in_continuous_integration():
        return REPOSITORY_ROOT / ENVIRONMENT_EXAMPLE_FILE_NAME
    return None


def read_process_environment_values() -> dict[str, str]:
    """Devolve as variáveis de ambiente do processo que correspondem às chaves do .env."""
    known_keys = (*REQUIRED_ENVIRONMENT_KEYS, *OPTIONAL_ENVIRONMENT_KEY_DEFAULTS)
    return {key: os.environ[key] for key in known_keys if os.environ.get(key)}


def load_environment_values() -> dict[str, str]:
    """Junta as camadas de valores e confere se nada obrigatório falta.

    Também confere que o template do thesis/main.tex existe em thesis-toolkit/templates/.
    """
    environment_values = dict(OPTIONAL_ENVIRONMENT_KEY_DEFAULTS)
    source_file = select_environment_source_file()
    if source_file is not None:
        environment_values.update(parse_environment_file(source_file))
    environment_values.update(read_process_environment_values())

    missing_keys = [key for key in REQUIRED_ENVIRONMENT_KEYS if not environment_values.get(key)]
    if missing_keys:
        hint = (
            ""
            if source_file is not None
            else f" Run 'make thesis:env' to create {ENVIRONMENT_FILE_NAME}."
        )
        fail(
            f"missing required values ({', '.join(missing_keys)}) in "
            f"{ENVIRONMENT_FILE_NAME} or in the environment variables.{hint}",
        )
    read_template_name()
    return environment_values


def escape_latex_text(plain_text: str) -> str:
    """Escapa os caracteres especiais do LaTeX para o texto poder ir em uma macro."""
    return LATEX_SPECIAL_CHARACTER_PATTERN.sub(
        lambda special_character: LATEX_SPECIAL_CHARACTER_REPLACEMENTS[special_character.group()],
        plain_text,
    )


def build_file_name_slug(person_name: str) -> str:
    """Transforma um nome em ``Palavras-Com-Hifen`` sem acentos, para nome de arquivo.

    Exemplo: ``"João da Silva"`` vira ``"Joao-Da-Silva"``.
    """
    unaccented_name = (
        unicodedata.normalize("NFKD", person_name).encode("ascii", "ignore").decode("ascii")
    )
    name_words = re.findall(r"[A-Za-z0-9]+", unaccented_name)
    return "-".join(word.capitalize() for word in name_words)


def prepare_latex_environment() -> dict[str, str]:
    """Gera ``thesis/.cache/env.tex`` a partir da configuração e devolve os valores usados.

    O ``thesis-toolkit/latex/env.tex`` inclui o arquivo gerado, que define uma macro por chave
    (autor, título etc.) com os valores já escapados para LaTeX.
    """
    environment_values = load_environment_values()
    macro_lines = ["% Gerado por thesis-toolkit/tools/scripts/ a partir do .env - não edite."]
    for key in (*REQUIRED_ENVIRONMENT_KEYS, *OPTIONAL_ENVIRONMENT_KEY_DEFAULTS):
        macro_name = "env" + key.capitalize()
        escaped_value = escape_latex_text(environment_values[key])
        # O título pode passar de 80 colunas; o aviso 44 do chktex não vale para o arquivo gerado.
        macro_lines.append(f"\\newcommand{{\\{macro_name}}}{{{escaped_value}}}% chktex 44")

    build_cache_directory = REPOSITORY_ROOT / BUILD_CACHE_DIRECTORY_NAME
    build_cache_directory.mkdir(parents=True, exist_ok=True)
    generated_file = build_cache_directory / GENERATED_LATEX_ENVIRONMENT_FILE_NAME
    # newline="\n": o mesmo arquivo byte a byte em qualquer sistema (e igual ao do shell).
    with generated_file.open("w", encoding="utf-8", newline="\n") as output_stream:
        output_stream.write("\n".join(macro_lines) + "\n")
    return environment_values


def command_env() -> int:
    """Cria o .env a partir do .env.example, sem nunca sobrescrever um existente."""
    create_thesis_directory()
    environment_file = REPOSITORY_ROOT / ENVIRONMENT_FILE_NAME
    if environment_file.exists():
        print(
            f"{ENVIRONMENT_FILE_NAME} already exists: edit it directly "
            f"(the list of fields is in {ENVIRONMENT_EXAMPLE_FILE_NAME}).",
        )
        return 0
    shutil.copyfile(REPOSITORY_ROOT / ENVIRONMENT_EXAMPLE_FILE_NAME, environment_file)
    print(f"{ENVIRONMENT_FILE_NAME} created from {ENVIRONMENT_EXAMPLE_FILE_NAME}.")
    print("Edit it with your name, title, advisor, etc.")
    return 0


def command_generate_latex_environment() -> int:
    """Gera só o ``thesis/.cache/env.tex`` (usado também pelos alvos docker-* do Makefile)."""
    prepare_latex_environment()
    print(f"{BUILD_CACHE_DIRECTORY_NAME}/{GENERATED_LATEX_ENVIRONMENT_FILE_NAME} generated.")
    return 0
