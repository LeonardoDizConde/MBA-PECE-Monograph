"""Testes da mesclagem de .vscode, .gitignore e .gitattributes (tools/scripts/python/merge_settings.py)."""

from __future__ import annotations

import json
import sys
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIRECTORY = REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "python"
sys.path.insert(0, str(SCRIPTS_DIRECTORY))

import merge_settings


REPO_FILES = REPOSITORY_ROOT / "thesis-toolkit" / "repo-files"


def run_merge(source: Path, target: Path, *, dry_run: bool = False) -> int:
    arguments = [str(source), str(target)]
    return merge_settings.main(["--dry-run", *arguments] if dry_run else arguments)


def load(path: Path) -> object:
    return merge_settings.plain(merge_settings.Parser(path.read_text(encoding="utf-8")).parse())


def test_given_user_settings_with_comments_when_merging_then_user_values_and_comments_stay(
    tmp_path: Path,
) -> None:
    """Dado um settings.json com comentário e conflito, quando mesclamos, então o dele vence."""
    target = tmp_path / "settings.json"
    target.write_text(
        '{\n    // meu comentário\n    "editor.formatOnSave": false,\n    "x": 1,\n}\n',
        encoding="utf-8",
    )
    assert run_merge(REPO_FILES / ".vscode" / "settings.json", target) == 0
    text = target.read_text(encoding="utf-8")
    merged = load(target)
    assert "// meu comentário" in text
    assert merged["editor.formatOnSave"] is False
    assert merged["x"] == 1
    assert "markdown-pdf.styles" in merged


def test_given_existing_launch_when_merging_then_configurations_are_added_by_name(
    tmp_path: Path,
) -> None:
    """Dado um launch.json próprio, quando mesclamos, então suas configurações ficam e as novas entram."""
    target = tmp_path / "launch.json"
    own = {"name": "Minha", "type": "node", "request": "launch"}
    target.write_text(
        json.dumps({"version": "0.2.0", "configurations": [own]}, indent=4), encoding="utf-8"
    )
    source = REPO_FILES / ".vscode" / "launch.json"
    assert run_merge(source, target) == 0
    merged = load(target)
    names = [configuration["name"] for configuration in merged["configurations"]]
    source_names = [configuration["name"] for configuration in load(source)["configurations"]]
    assert names[0] == "Minha"
    assert set(source_names) <= set(names)
    assert {item["id"] for item in merged["inputs"]} == {"impl", "runner"}


def test_given_a_merged_file_when_merging_again_then_nothing_changes(tmp_path: Path) -> None:
    """Dado um arquivo já mesclado, quando mesclamos de novo, então fica igual (idempotente)."""
    target = tmp_path / "extensions.json"
    target.write_text('{"recommendations": ["a.b"]}', encoding="utf-8")
    source = REPO_FILES / ".vscode" / "extensions.json"
    run_merge(source, target)
    first = target.read_text(encoding="utf-8")
    assert run_merge(source, target) == 0
    assert target.read_text(encoding="utf-8") == first
    assert "a.b" in load(target)["recommendations"]
    assert "james-yu.latex-workshop" in load(target)["recommendations"]


def test_given_dry_run_when_merging_then_the_target_is_not_written(tmp_path: Path) -> None:
    """Dado --dry-run, quando mesclamos, então o destino não é gravado."""
    target = tmp_path / "settings.json"
    target.write_text("{}", encoding="utf-8")
    assert run_merge(REPO_FILES / ".vscode" / "settings.json", target, dry_run=True) == 0
    assert target.read_text(encoding="utf-8") == "{}"


def test_given_invalid_json_when_merging_then_it_fails_without_touching_the_file(
    tmp_path: Path,
) -> None:
    """Dado um JSON inválido, quando mesclamos, então falha e o arquivo não muda."""
    target = tmp_path / "settings.json"
    target.write_text("{ isso não é json", encoding="utf-8")
    assert run_merge(REPO_FILES / ".vscode" / "settings.json", target) == 1
    assert target.read_text(encoding="utf-8") == "{ isso não é json"


def test_given_output_when_merging_then_the_target_is_untouched_and_output_has_the_result(
    tmp_path: Path,
) -> None:
    """Dado --output, quando mesclamos, então o destino fica intacto e o resultado vai ao arquivo."""
    target = tmp_path / "extensions.json"
    target.write_text('{"recommendations": ["a.b"]}', encoding="utf-8")
    result = tmp_path / "result.json"
    arguments = [
        "--output",
        str(result),
        str(REPO_FILES / ".vscode" / "extensions.json"),
        str(target),
    ]
    assert merge_settings.main(arguments) == 0
    assert target.read_text(encoding="utf-8") == '{"recommendations": ["a.b"]}'
    assert "james-yu.latex-workshop" in load(result)["recommendations"]


def test_given_a_crlf_target_when_merging_then_inserted_lines_use_crlf(tmp_path: Path) -> None:
    """Dado um destino com CRLF, quando mesclamos, então não surgem linhas só com LF."""
    target = tmp_path / "settings.json"
    target.write_bytes(b'{\r\n    "editor.tabSize": 2\r\n}\r\n')
    assert run_merge(REPO_FILES / ".vscode" / "settings.json", target) == 0
    raw = target.read_bytes()
    assert b"\r\n" in raw
    assert b"\n" not in raw.replace(b"\r\n", b"")
