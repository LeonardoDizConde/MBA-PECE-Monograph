"""Plugin do pytest que grava o resultado no formato CTRF (Common Test Report Format).

CTRF é um JSON simples e comum a várias ferramentas de teste (o ``../leonidas-place`` usa o
mesmo formato). Ativa-se com ``--ctrf caminho.json``. Cada teste leva o nome em frase
"Dado, quando, então" (a docstring), o arquivo, o estado, a duração e, se falhou, a
mensagem. O ``report.py`` lê este JSON e monta o relatório em Markdown.
"""

from __future__ import annotations

import json
import time
from typing import TYPE_CHECKING

import pytest


if TYPE_CHECKING:
    from pathlib import Path

DOCSTRING_PARAGRAPH_END = "\n\n"


def statement_of(item: pytest.Item) -> str:
    """Primeiro parágrafo da docstring numa linha; sem docstring, o nome do teste."""
    docstring = getattr(getattr(item, "function", None), "__doc__", None)
    if not docstring:
        return item.name
    first_paragraph = docstring.strip().split(DOCSTRING_PARAGRAPH_END)[0]
    return " ".join(first_paragraph.split())


class CtrfRecorder:
    """Acumula os resultados durante a sessão e grava o JSON no fim."""

    def __init__(self, destination: Path) -> None:
        """Guarda onde gravar e marca o início da sessão."""
        self.destination = destination
        self.started = time.time()
        self.tests: dict[str, dict] = {}

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(self, item: pytest.Item):
        """Guarda o relatório de cada fase do teste."""
        outcome = yield
        report = outcome.get_result()
        entry = self.tests.setdefault(
            item.nodeid,
            {
                "name": statement_of(item),
                "status": "passed",
                "duration": 0,
                "filePath": item.nodeid.split("::")[0],
                "extra": {"function": item.name.split("[")[0], "param": _param_of(item)},
            },
        )
        entry["duration"] += int(report.duration * 1000)
        if report.failed:
            entry["status"] = "failed"
            entry["message"] = str(getattr(report.longrepr, "reprcrash", report.longrepr))
            entry["trace"] = str(report.longrepr)[-1500:]
        elif report.skipped and entry["status"] != "failed":
            entry["status"] = "skipped"
            entry["message"] = _skip_reason(report)

    def pytest_sessionfinish(self) -> None:
        """Grava o arquivo CTRF."""
        tests = list(self.tests.values())
        counts = {
            status: sum(1 for test in tests if test["status"] == status)
            for status in ("passed", "failed", "skipped")
        }
        document = {
            "results": {
                "tool": {"name": "pytest"},
                "summary": {
                    "tests": len(tests),
                    "pending": 0,
                    "other": 0,
                    **counts,
                    "start": int(self.started * 1000),
                    "stop": int(time.time() * 1000),
                },
                "tests": tests,
            },
        }
        self.destination.parent.mkdir(parents=True, exist_ok=True)
        self.destination.write_text(
            json.dumps(document, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def _param_of(item: pytest.Item) -> str:
    """Parte entre colchetes do id (o PDF testado), se houver."""
    return item.name.split("[", 1)[1].rstrip("]") if "[" in item.name else ""


def _skip_reason(report: pytest.TestReport) -> str:
    """Motivo do pulo, sem o prefixo técnico."""
    longrepr = report.longrepr
    if isinstance(longrepr, tuple) and len(longrepr) == 3:
        return str(longrepr[2]).removeprefix("Skipped: ")
    return str(longrepr)
