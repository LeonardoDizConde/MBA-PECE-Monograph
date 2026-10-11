"""Configuração dos testes de conformidade ABNT do PDF gerado.

Quais PDFs testar (em ordem de prioridade):

1. ``--pdf caminho.pdf`` (pode repetir);
2. variável de ambiente ``ABNT_PDF`` (caminhos separados por ``os.pathsep``);
3. o PDF mais recente de ``thesis/output/`` gerado com o template do ``thesis/main.tex``.

Sem nenhum PDF, os testes são pulados com um aviso (rode ``make`` antes).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest


sys.path.insert(0, str(Path(__file__).parent))

import abnt_pdf


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


def pytest_addoption(parser: pytest.Parser) -> None:
    """Opção para apontar os PDFs a testar."""
    parser.addoption(
        "--pdf",
        action="append",
        default=[],
        help="PDF a validar (pode repetir). Padrão: o mais recente de thesis/output/ do template do main.tex.",
    )
    parser.addoption(
        "--pdf-tests-only",
        action="store_true",
        default=False,
        help="roda só os testes que medem o PDF (os da monografia), sem os do próprio toolkit.",
    )
    parser.addoption(
        "--ctrf",
        default="",
        help="grava o resultado em JSON CTRF neste caminho (o report.py o transforma em Markdown).",
    )


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    """Com ``--pdf-tests-only``, tira os testes que não recebem um PDF (os do toolkit em si)."""
    if not config.getoption("--pdf-tests-only"):
        return
    kept = [item for item in items if "pdf_path" in getattr(item, "fixturenames", ())]
    dropped = [item for item in items if item not in kept]
    if dropped:
        config.hook.pytest_deselected(items=dropped)
        items[:] = kept


def pytest_configure(config: pytest.Config) -> None:
    """Liga o gravador CTRF quando ``--ctrf`` é informado."""
    destination = config.getoption("--ctrf")
    if destination:
        import ctrf_plugin

        config.pluginmanager.register(ctrf_plugin.CtrfRecorder(Path(destination)), "ctrf-recorder")


def resolve_pdf_paths(config: pytest.Config) -> list[Path]:
    """PDFs escolhidos pela linha de comando, pelo ambiente ou por thesis/output/."""
    from_command_line = [Path(path) for path in config.getoption("--pdf")]
    if from_command_line:
        return from_command_line
    from_environment = [
        Path(path) for path in os.environ.get("ABNT_PDF", "").split(os.pathsep) if path
    ]
    return from_environment or abnt_pdf.default_pdf_paths(REPOSITORY_ROOT)


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    """Roda cada teste uma vez por PDF escolhido."""
    if "pdf_path" not in metafunc.fixturenames:
        return
    paths = resolve_pdf_paths(metafunc.config)
    if not paths:
        metafunc.parametrize(
            "pdf_path",
            [pytest.param("", marks=pytest.mark.skip(reason="nenhum PDF: rode make antes"))],
        )
        return
    metafunc.parametrize(
        "pdf_path",
        [str(path) for path in paths],
        ids=[path.parent.name + "/" + path.name for path in paths],
    )


@pytest.fixture
def document(pdf_path: str):
    """O PDF aberto."""
    return abnt_pdf.open_document(pdf_path)


@pytest.fixture
def lines(pdf_path: str) -> tuple[abnt_pdf.Line, ...]:
    """As linhas de texto do PDF."""
    return abnt_pdf.read_lines(pdf_path)


@pytest.fixture
def monograph(document):
    """O PDF, se for a monografia inteira; senão pula o teste."""
    if not abnt_pdf.is_monograph(document):
        pytest.skip("regra da monografia inteira; este PDF é uma página de exemplo")
    return document
