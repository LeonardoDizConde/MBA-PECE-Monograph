"""Roda os testes de conformidade e mostra o relatório (``make thesis:test:pdf``).

Faz três coisas em ordem: roda o pytest gravando um JSON CTRF, monta o relatório em
Markdown e o imprime (e, se pedido, o acrescenta ao resumo do job do GitHub). O código de
saída é o do pytest. Qualquer argumento extra vai ao pytest (``--pdf a.pdf``).

Uso: ``python thesis-toolkit/tests/run.py [--report-dir DIR] [--summary ARQUIVO] [--pdf PDF ...]``
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import pytest


TESTS_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = TESTS_DIRECTORY.parents[1]
sys.path.insert(0, str(TESTS_DIRECTORY))

import abnt_pdf
import report


sys.path.insert(0, str(REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "python"))
from devtools.common import enable_utf8_console


def main(arguments: list[str]) -> int:
    """Roda o pytest, grava ``ctrf.json`` e ``report.md`` e imprime o relatório."""
    enable_utf8_console()
    parser = argparse.ArgumentParser(description="Testes de conformidade ABNT.")
    parser.add_argument(
        "--report-dir", type=Path, default=REPOSITORY_ROOT / "thesis/.cache" / "test-report"
    )
    parser.add_argument(
        "--summary", type=Path, default=None, help="arquivo onde acrescentar o Markdown"
    )
    options, pytest_arguments = parser.parse_known_args(arguments)

    needs_default_pdf = "--pdf" not in pytest_arguments and not os.environ.get("ABNT_PDF")
    if needs_default_pdf and not abnt_pdf.default_pdf_paths(REPOSITORY_ROOT):
        template = abnt_pdf.current_template_name(REPOSITORY_ROOT)
        print(
            f"error: no PDF in thesis/output/ was built with the template '{template}' "
            "(the one in thesis/main.tex). Run make thesis:build:main and try again.",
            file=sys.stderr,
        )
        return 2

    ctrf_path = options.report_dir / "ctrf.json"
    exit_code = pytest.main(
        [
            "-c",
            str(
                REPOSITORY_ROOT
                / "thesis-toolkit"
                / "tools"
                / "scripts"
                / "python"
                / "pyproject.toml"
            ),
            str(TESTS_DIRECTORY),
            "-q",
            "-p",
            "no:cacheprovider",
            f"--ctrf={ctrf_path}",
            *pytest_arguments,
        ],
    )
    if not ctrf_path.is_file():
        return int(exit_code)

    pdf_paths = [
        Path(pytest_arguments[i + 1]) for i, a in enumerate(pytest_arguments) if a == "--pdf"
    ]
    pdf_paths = pdf_paths or abnt_pdf.default_pdf_paths(REPOSITORY_ROOT)
    ctrf = report_loader(ctrf_path)
    markdown = report.render_report(ctrf, pdf_paths[0] if len(pdf_paths) == 1 else None)
    (options.report_dir / "report.md").write_text(markdown, encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write("\n" + markdown)
    if options.summary is not None:
        with options.summary.open("a", encoding="utf-8") as summary_file:
            summary_file.write(markdown)
    return int(exit_code)


def report_loader(path: Path) -> dict:
    """Lê o JSON CTRF."""
    import json

    return json.loads(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
