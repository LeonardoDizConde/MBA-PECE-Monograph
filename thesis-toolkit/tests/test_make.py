"""Testes do thesis.mk: prefixo único, argumentos só da linha de comando e fallback sem Python."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
THESIS_MK = "thesis-toolkit/tools/make/thesis.mk"
MAKE = shutil.which("make")

pytestmark = pytest.mark.skipif(MAKE is None, reason="precisa do make")


def make(
    *arguments: str,
    extra_environment: dict[str, str] | None = None,
    makefiles: tuple[str, ...] = (),
) -> subprocess.CompletedProcess[str]:
    """Roda ``make -n`` a partir da raiz do repositório com o thesis.mk (e outros makefiles)."""
    environment = dict(os.environ)
    for name in ("IMPL", "DEV_IMPL", "THESIS_IMPL", "T", "B", "F", "O", "REF", "PYTHON"):
        environment.pop(name, None)
    environment.update(extra_environment or {})
    command = [str(MAKE), "-n"]
    for makefile in (*makefiles, THESIS_MK):
        command += ["-f", makefile]
    return subprocess.run(
        [*command, *arguments],
        cwd=REPOSITORY_ROOT,
        env=environment,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def _target_names(line: str) -> list[str]:
    """Os nomes de alvo declarados em uma linha do .mk (vazio se não for uma regra)."""
    escaped_colon = chr(92) + ":"
    placeholder_char = chr(1)
    placeholder = line.replace(escaped_colon, placeholder_char)
    head, separator, tail = placeholder.partition(":")
    is_assignment = tail.startswith("=") or "=" in head or "?" in head
    if not separator or is_assignment:
        return []
    return [name.replace(placeholder_char, ":") for name in head.split()]


def _rule_lines() -> list[str]:
    """As linhas do thesis.mk que podem declarar regras (fora de define/endef e comentários)."""
    lines: list[str] = []
    inside_define = False
    for line in (REPOSITORY_ROOT / THESIS_MK).read_text(encoding="utf-8").splitlines():
        inside_define = (inside_define or line.startswith("define ")) and not line.startswith(
            "endef",
        )
        is_rule_candidate = line and line[0] not in "\t #.$" and not line.startswith("define ")
        is_directive = line.startswith(("ifeq", "ifneq", "else", "endif", "include", "-include"))
        if is_rule_candidate and not inside_define and not is_directive:
            lines.append(line)
    return lines


def _declared_targets() -> list[str]:
    """Os alvos declarados no thesis.mk."""
    return [name for line in _rule_lines() for name in _target_names(line)]


def test_given_the_mk_when_listing_targets_then_every_target_has_the_thesis_prefix() -> None:
    """Dado o thesis.mk, quando listamos os alvos, então todos começam com ``thesis:``."""
    targets = _declared_targets()
    assert len(targets) > 20
    assert [target for target in targets if not target.startswith("thesis:")] == []


def test_given_no_bare_thesis_target_when_asking_for_thesis_then_make_has_no_rule(
    tmp_path: Path,
) -> None:
    """Dado o thesis.mk, quando pedimos ``thesis`` sozinho, então não há regra para ele."""
    assert MAKE is not None
    result = subprocess.run(
        [MAKE, "-n", "-f", str(REPOSITORY_ROOT / THESIS_MK), "thesis"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert result.returncode != 0
    assert "No rule to make target 'thesis'" in result.stderr


def test_given_arguments_in_the_environment_when_running_then_they_are_ignored() -> None:
    """Dado T e IMPL só no ambiente, quando rodamos, então o toolkit os ignora."""
    result = make("thesis:setup", extra_environment={"T": "do-ambiente", "IMPL": "weird"})
    assert result.returncode == 0, result.stdout + result.stderr
    assert "do-ambiente" not in result.stdout
    assert "dev.py setup" in result.stdout or "dev.sh setup" in result.stdout


def test_given_arguments_on_the_command_line_when_running_then_they_are_used() -> None:
    """Dado T= e IMPL= na linha de comando, quando rodamos, então valem."""
    result = make("thesis:setup", "T=abnt/generic", "IMPL=shell")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "thesis-toolkit/tools/scripts/shell/dev.sh setup abnt/generic" in result.stdout


def test_given_no_python_when_running_then_make_picks_the_shell_implementation() -> None:
    """Dado um Python inexistente, quando rodamos, então o Make escolhe a implementação em shell."""
    result = make(
        "thesis:build:main", extra_environment={"THESIS_PYTHON": "python-que-nao-existe-xyz"}
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "shell/dev.sh build:main" in result.stdout


def test_given_a_user_makefile_with_the_same_variable_names_when_including_then_nothing_breaks(
    tmp_path: Path,
) -> None:
    """Dado um Makefile próprio com IMPL/T/lint, quando incluímos o .mk, então os alvos seguem."""
    own = tmp_path / "own.mk"
    own.write_text("IMPL = outra-coisa\nT = tambem\nlint:\n\t@echo meu-lint\n", encoding="utf-8")
    result = make("lint", "thesis:lint", makefiles=(str(own),))
    assert result.returncode == 0, result.stdout + result.stderr
    assert "meu-lint" in result.stdout
    assert "dev.py lint" in result.stdout or "dev.sh lint" in result.stdout
