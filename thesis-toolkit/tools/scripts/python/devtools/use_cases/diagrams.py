"""Diagramas: converte ``.mmd`` (Mermaid) e ``.bpmn`` (BPMN 2.0) em PDF para o LaTeX.

O LaTeX não desenha diagramas sozinho. A solução é em duas etapas:

1. antes de compilar, cada fonte vira um PDF em ``thesis/.cache/diagrams/<nome>.pdf``:
   ``.mmd`` pelo ``mmdc`` (mermaid-cli, no Docker ou instalado) e ``.bpmn`` pelo
   ``devtools/adapters/bpmn_render.py``, que desenha o processo em Python puro (sem Node, sem
   navegador e sem bibliotecas de terceiros);
2. os componentes ``figuramermaid`` e ``figurabpmn`` (``thesis-toolkit/latex/components.tex``)
   inserem esse PDF numa figura ABNT, com título, rótulo e fonte.

Os fontes ficam em ``thesis/assets/diagrams/`` (ou ``thesis-toolkit/docs/examples/<nome>/`` nos
exemplos). O nome do arquivo sem a extensão é o que se passa ao componente, e precisa ser único
entre Mermaid e BPMN, porque os dois geram ``thesis/.cache/diagrams/<nome>.pdf``.
"""

from __future__ import annotations

import contextlib
import os

from devtools.adapters.bpmn_render import render_files
from devtools.common import fail
from devtools.ports.runner import is_dry_run, is_native_runner, run_tool
from devtools.settings import (
    BPMN_SOURCE_GLOBS,
    BUILD_CACHE_DIRECTORY_NAME,
    DIAGRAMS_OUTPUT_DIRECTORY_NAME,
    MERMAID_DOCKER_IMAGE,
    MERMAID_DOCKER_PUPPETEER_CONFIG,
    MERMAID_NATIVE_PUPPETEER_CONFIG_VARIABLE_NAME,
    MERMAID_SOURCE_GLOBS,
    REPOSITORY_ROOT,
)


DIAGRAM_OUTPUT_PREFIX = f"{BUILD_CACHE_DIRECTORY_NAME}/{DIAGRAMS_OUTPUT_DIRECTORY_NAME}"


def find_sources(glob_patterns: tuple[str, ...]) -> list[str]:
    """Lista os fontes que casam com os padrões (caminhos com barras normais)."""
    return sorted(
        {
            found_file.relative_to(REPOSITORY_ROOT).as_posix()
            for glob_pattern in glob_patterns
            for found_file in REPOSITORY_ROOT.glob(glob_pattern)
        },
    )


def diagram_name_of(source_path: str) -> str:
    """Nome do diagrama: o do arquivo sem a extensão."""
    return source_path.rsplit("/", 1)[-1].rsplit(".", 1)[0]


def check_unique_names(source_paths: list[str]) -> None:
    """Encerra se dois fontes (de qualquer tipo) gerariam o mesmo PDF."""
    names_seen: dict[str, str] = {}
    for source_path in source_paths:
        diagram_name = diagram_name_of(source_path)
        if diagram_name in names_seen:
            fail(
                f"two diagrams share the name '{diagram_name}': "
                f"{names_seen[diagram_name]} and {source_path}. Rename one of them.",
            )
        names_seen[diagram_name] = source_path


def render_mermaid_diagram(source_path: str) -> int:
    """Converte um ``.mmd`` em PDF ajustado ao tamanho do desenho; devolve o código de saída."""
    output_path = f"{DIAGRAM_OUTPUT_PREFIX}/{diagram_name_of(source_path)}.pdf"
    command = ["mmdc", "-i", source_path, "-o", output_path, "--pdfFit", "--quiet"]
    if not is_native_runner():
        command += ["-p", MERMAID_DOCKER_PUPPETEER_CONFIG]
    elif os.environ.get(MERMAID_NATIVE_PUPPETEER_CONFIG_VARIABLE_NAME):
        # Pipelines (sem sandbox do Chromium) apontam um arquivo de configuração do puppeteer.
        command += ["-p", os.environ[MERMAID_NATIVE_PUPPETEER_CONFIG_VARIABLE_NAME]]
    return run_tool(command, docker_image=MERMAID_DOCKER_IMAGE, log_output=True).returncode


def render_bpmn_diagrams(source_paths: list[str]) -> int:
    """Converte os ``.bpmn`` com o desenhista em Python puro, direto neste processo.

    Não usa Docker nem ferramenta externa, então vale igual nos modos docker e nativo.
    """
    pairs = [
        (
            str(REPOSITORY_ROOT / source_path),
            str(REPOSITORY_ROOT / DIAGRAM_OUTPUT_PREFIX / f"{diagram_name_of(source_path)}.pdf"),
        )
        for source_path in source_paths
    ]
    if is_dry_run():
        for source_path, output_path in pairs:
            print(f"+ bpmn_render {source_path} {output_path}")
        return 0
    return render_files(pairs)


def render_diagrams() -> int:
    """Converte todos os diagramas; sem nenhum ``.mmd`` ou ``.bpmn``, não faz nada."""
    mermaid_paths = find_sources(MERMAID_SOURCE_GLOBS)
    bpmn_paths = find_sources(BPMN_SOURCE_GLOBS)
    check_unique_names([*mermaid_paths, *bpmn_paths])
    if mermaid_paths or bpmn_paths:
        output_directory = REPOSITORY_ROOT / DIAGRAM_OUTPUT_PREFIX
        output_directory.mkdir(parents=True, exist_ok=True)
        # No Linux com Docker comum, o container do Mermaid roda com outro usuário e não grava numa
        # pasta criada pelo usuário do computador (EACCES). Sem efeito no Windows e no macOS.
        with contextlib.suppress(OSError):
            output_directory.chmod(0o777)
    for source_path in mermaid_paths:
        print(f"==> Rendering Mermaid diagram {source_path}")
        exit_code = render_mermaid_diagram(source_path)
        if exit_code != 0:
            return exit_code
    if bpmn_paths:
        print(f"==> Rendering BPMN diagrams ({len(bpmn_paths)})")
        return render_bpmn_diagrams(bpmn_paths)
    return 0


def command_diagrams() -> int:
    """Gera os PDFs dos diagramas Mermaid e BPMN em ``thesis/.cache/diagrams/``."""
    return render_diagrams()
