"""Confere que todo link relativo dos arquivos Markdown aponta para um arquivo que existe."""

from __future__ import annotations

import re
from pathlib import Path

import pytest


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SKIPPED_DIRECTORIES = {
    ".git",
    "node_modules",
    ".cache",
    ".local",
    "output",
    "__pycache__",
    "sample",
}
LINK_PATTERN = re.compile(r"\]\(([^)\s]+)\)")
CODE_BLOCK_PATTERN = re.compile(r"```.*?```", re.DOTALL)
EXTERNAL_PATTERN = re.compile(r"^([a-z][a-z0-9+.-]*:|#|mailto:)")


def _markdown_files() -> list[Path]:
    return sorted(
        path
        for path in REPOSITORY_ROOT.rglob("*.md")
        if not SKIPPED_DIRECTORIES & set(path.relative_to(REPOSITORY_ROOT).parts)
    )


@pytest.mark.parametrize(
    "markdown_file",
    _markdown_files(),
    ids=lambda path: path.relative_to(REPOSITORY_ROOT).as_posix(),
)
def test_given_a_markdown_file_when_checking_links_then_every_relative_target_exists(
    markdown_file: Path,
) -> None:
    """Dado um .md, quando conferimos os links, então todo destino relativo existe."""
    text = CODE_BLOCK_PATTERN.sub("", markdown_file.read_text(encoding="utf-8"))
    broken = []
    for match in LINK_PATTERN.finditer(text):
        target = match.group(1)
        if EXTERNAL_PATTERN.match(target):
            continue
        path_part = target.split("#", 1)[0]
        if path_part and not (markdown_file.parent / path_part).resolve().exists():
            broken.append(target)
    assert broken == []
