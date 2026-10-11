"""Testes do setup-root.sh: o que ele instala, o que preserva e o que nunca sobrescreve."""

from __future__ import annotations

import json
import os
import stat
import sys
from pathlib import Path

import pytest

from project_fixture import SHELL_COMMAND, copy_toolkit, run_shell, snapshot


pytestmark = pytest.mark.skipif(SHELL_COMMAND is None, reason="precisa do sh")

SETUP_ROOT = "thesis-toolkit/tools/scripts/setup-root.sh"


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """Um projeto vazio com o thesis-toolkit/ copiado."""
    return copy_toolkit(tmp_path)


def test_given_an_empty_project_when_setting_up_then_everything_is_installed(
    project: Path,
) -> None:
    """Dado um projeto vazio, quando rodamos o setup-root, então raiz e thesis/ são criados."""
    result = run_shell(project, SETUP_ROOT)
    assert result.returncode == 0, result.stdout + result.stderr
    makefile = (project / "Makefile").read_text(encoding="utf-8")
    assert "-include thesis-toolkit/tools/make/thesis.mk" in makefile
    assert (project / ".vscode" / "settings.json").is_file()
    assert (project / ".github" / "workflows" / "thesis-build-pdf.yml").is_file()
    assert (project / ".idea" / "runConfigurations" / "thesis_setup_create-env.xml").is_file()
    assert (project / "thesis" / "main.tex").is_file()
    assert (project / "thesis" / ".gitignore").is_file()
    assert not (project / ".gitignore").exists()
    assert not (project / ".gitattributes").exists()
    assert not (project / ".github" / "CONTRIBUTING.md").exists()


def test_given_a_second_run_when_setting_up_then_nothing_changes(project: Path) -> None:
    """Dado um setup já feito, quando rodamos de novo, então nada é gravado (idempotente)."""
    run_shell(project, SETUP_ROOT)
    before = snapshot(project)
    result = run_shell(project, SETUP_ROOT)
    assert result.returncode == 0
    assert snapshot(project) == before


def test_given_dry_run_when_setting_up_then_nothing_is_written(project: Path) -> None:
    """Dado --dry-run, quando rodamos, então a árvore fica idêntica."""
    before = snapshot(project)
    result = run_shell(project, SETUP_ROOT, "--dry-run")
    assert result.returncode == 0
    assert snapshot(project) == before
    assert "[new]" in result.stdout


def test_given_an_existing_makefile_when_setting_up_then_only_an_include_is_appended(
    project: Path,
) -> None:
    """Dado um Makefile próprio, quando rodamos, então só ganha o -include (uma vez)."""
    own = "all:\n\t@echo mine\n"
    (project / "Makefile").write_text(own, encoding="utf-8", newline="\n")
    run_shell(project, SETUP_ROOT)
    run_shell(project, SETUP_ROOT)
    content = (project / "Makefile").read_text(encoding="utf-8")
    assert content.startswith(own)
    assert content.count("thesis-toolkit/tools/make/thesis.mk") == 1


def test_given_user_vscode_settings_when_setting_up_then_they_are_merged_not_replaced(
    project: Path,
) -> None:
    """Dado um settings.json próprio, quando rodamos, então o valor e o comentário dele ficam."""
    (project / ".vscode").mkdir()
    own = '{\n  // meu comentario\n  "editor.formatOnSave": false\n}\n'
    (project / ".vscode" / "settings.json").write_text(own, encoding="utf-8", newline="\n")
    result = run_shell(project, SETUP_ROOT)
    assert result.returncode == 0, result.stdout + result.stderr
    text = (project / ".vscode" / "settings.json").read_text(encoding="utf-8")
    assert "// meu comentario" in text
    assert '"editor.formatOnSave": false' in text
    assert "markdown-pdf.styles" in text
    assert "thesis/theme.css" in text


def test_given_any_vscode_file_when_setting_up_then_missing_ones_are_added_and_nothing_overwritten(
    project: Path,
) -> None:
    """Dado um .vscode com tasks e launch próprios, então os que faltam entram e os seus ficam."""
    vscode = project / ".vscode"
    vscode.mkdir()
    tasks = vscode / "tasks.json"
    tasks_text = '{"version": "2.0.0", "tasks": []}\n'
    tasks.write_text(tasks_text, encoding="utf-8", newline="\n")
    launch = vscode / "launch.json"
    own_configuration = {"name": "Minha", "type": "node", "request": "launch"}
    launch.write_text(
        json.dumps({"version": "0.2.0", "configurations": [own_configuration]}),
        encoding="utf-8",
    )
    result = run_shell(project, SETUP_ROOT, "--no-thesis")
    assert result.returncode == 0, result.stdout + result.stderr
    assert tasks.read_text(encoding="utf-8") == tasks_text
    names = [
        configuration["name"]
        for configuration in json.loads(launch.read_text(encoding="utf-8"))["configurations"]
    ]
    assert names[0] == "Minha"
    assert len(names) > 1
    assert (vscode / "settings.json").is_file()
    assert (vscode / "extensions.json").is_file()


def test_given_a_user_idea_config_with_the_same_name_when_setting_up_then_it_is_kept(
    project: Path,
) -> None:
    """Dado um runConfiguration homônimo, quando rodamos, então o do usuário não é tocado."""
    configurations = project / ".idea" / "runConfigurations"
    configurations.mkdir(parents=True)
    own = configurations / "thesis_setup_create-env.xml"
    own.write_text("<mine/>", encoding="utf-8")
    other = project / ".idea" / "workspace.xml"
    other.write_text("<workspace/>", encoding="utf-8")
    run_shell(project, SETUP_ROOT)
    assert own.read_text(encoding="utf-8") == "<mine/>"
    assert other.read_text(encoding="utf-8") == "<workspace/>"


def test_given_a_foreign_thesis_folder_when_setting_up_then_nothing_is_created_in_it(
    project: Path,
) -> None:
    """Dado um thesis/ de outra coisa, quando rodamos sem terminal, então ele não é tocado."""
    foreign = project / "thesis"
    foreign.mkdir()
    (foreign / "notes.txt").write_text("minhas notas", encoding="utf-8")
    result = run_shell(project, SETUP_ROOT)
    assert result.returncode == 0
    assert sorted(path.name for path in foreign.iterdir()) == ["notes.txt"]
    assert "thesis/ already exists" in result.stdout


def test_given_no_python_when_merging_then_the_file_is_kept(project: Path) -> None:
    """Dado um computador sem Python nem Docker, quando mesclamos, então o arquivo é mantido."""
    (project / ".vscode").mkdir()
    own = '{ "editor.tabSize": 2 }\n'
    settings = project / ".vscode" / "settings.json"
    settings.write_text(own, encoding="utf-8", newline="\n")
    result = run_shell(
        project,
        SETUP_ROOT,
        "--no-thesis",
        THESIS_SETUP_ROOT_NO_PYTHON="1",
        THESIS_SETUP_ROOT_NO_DOCKER="1",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert settings.read_text(encoding="utf-8") == own
    assert "neither Python" in result.stdout


def test_given_no_python_but_docker_when_merging_then_the_container_result_is_used(
    project: Path,
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    """Dado Docker (falso) e nenhum Python, quando mesclamos, então o resultado vem do contêiner."""
    fake_bin = tmp_path_factory.mktemp("fake-bin")
    fake_docker = fake_bin / "docker"
    fake_docker.write_text(_fake_docker_script(), encoding="utf-8", newline="\n")
    fake_docker.chmod(fake_docker.stat().st_mode | stat.S_IEXEC)
    (project / ".vscode").mkdir()
    settings = project / ".vscode" / "settings.json"
    settings.write_text('{ "editor.tabSize": 2 }\n', encoding="utf-8", newline="\n")
    result = run_shell(
        project,
        SETUP_ROOT,
        "--no-thesis",
        THESIS_SETUP_ROOT_NO_PYTHON="1",
        PATH=_path_with(fake_bin),
    )
    assert result.returncode == 0, result.stdout + result.stderr
    merged = json.loads(_strip_comments(settings.read_text(encoding="utf-8")))
    assert merged["editor.tabSize"] == 2
    assert "markdown-pdf.styles" in merged


def _path_with(directory: Path) -> str:
    """O PATH atual com ``directory`` na frente (o docker falso vence o de verdade)."""
    return f"{directory}{os.pathsep}{os.environ.get('PATH', '')}"


def _strip_comments(text: str) -> str:
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("//"))


def _fake_docker_script() -> str:
    """Um 'docker' que responde ao info e executa o merge com o Python deste teste."""
    return f"""#!/bin/sh
[ "$1" = info ] && exit 0
work=
out=
while [ $# -gt 0 ]; do
    case $1 in
        -v) shift; case $1 in *:/work:ro) work=${{1%:/work:ro}} ;; *:/out) out=${{1%:/out}} ;; esac ;;
        python3) shift; break ;;
    esac
    shift
done
arguments=
for argument in "$@"; do
    case $argument in /out/result) argument="$out/result" ;; esac
    arguments="$arguments $argument"
done
cd "$work" && exec "{Path(sys.executable).as_posix()}" $arguments
"""
