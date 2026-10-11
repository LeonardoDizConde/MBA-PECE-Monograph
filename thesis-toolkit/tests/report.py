"""Relatório em Markdown dos testes de conformidade, a partir do JSON CTRF.

Mostra, como o ``../leonidas-place``: uma tabela-resumo por suíte, a lista de testes de cada
arquivo em frases "Dado, quando, então" com a norma ao lado, e os detalhes de cada falha.
Serve ao terminal (``make thesis:test:pdf``), ao resumo do job no GitHub e à release.

Uso: ``python report.py --ctrf ctrf.json [--pdf arquivo.pdf]`` (imprime o Markdown).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


STATUS_EMOJI = {"passed": "✅", "failed": "❌", "skipped": "⏭️"}
SUITE_TITLES = {
    "test_layout.py": "Page layout",
    "test_document.py": "Monograph structure",
    "test_bpmn_render.py": "BPMN diagrams",
    "test_parity.py": "Python x shell parity",
    "test_backups.py": "thesis/main.tex backups and restore",
    "test_menu.py": "Arrow-key menu (setup)",
    "test_template_mains.py": "Example mains (setup)",
    "test_checks_self.py": "Checks self-tests",
}
NORM_PATTERN = re.compile(r"\s*\[([^\]]+)\]\s*\.?$")
SIZE_UNIT = 1024


def split_norm(statement: str) -> tuple[str, str]:
    """Separa a frase da norma entre colchetes no fim ("... [Seção 2.2]")."""
    found = NORM_PATTERN.search(statement)
    if found is None:
        return statement, ""
    return statement[: found.start()].rstrip(". "), found.group(1)


def worst_status(statuses: list[str]) -> str:
    """Falhou se algum falhou; pulou se todos pularam; senão passou."""
    if "failed" in statuses:
        return "failed"
    return "skipped" if all(status == "skipped" for status in statuses) else "passed"


def group_by_test(tests: list[dict]) -> dict[str, dict[str, list[dict]]]:
    """Agrupa por arquivo e, dentro dele, por teste (um teste roda uma vez por PDF)."""
    files: dict[str, dict[str, list[dict]]] = {}
    for test in tests:
        file_name = Path(test["filePath"]).name
        function = test.get("extra", {}).get("function", test["name"])
        files.setdefault(file_name, {}).setdefault(function, []).append(test)
    return files


def render_summary(files: dict[str, dict[str, list[dict]]]) -> str:
    """Tabela com uma linha por arquivo de teste."""
    rows = ["| Suite | Tests | ✅ Passed | ❌ Failed | ⏭️ Skipped |", "|---|---|---|---|---|"]
    for file_name, functions in files.items():
        statuses = [worst_status([t["status"] for t in runs]) for runs in functions.values()]
        failed = statuses.count("failed")
        icon = "❌" if failed else "✅"
        title = SUITE_TITLES.get(file_name, file_name)
        rows.append(
            f"| {icon} {title} | {len(statuses)} | {statuses.count('passed')} | {failed} "
            f"| {statuses.count('skipped')} |",
        )
    return "\n".join(rows)


def render_file(file_name: str, functions: dict[str, list[dict]]) -> str:
    """Tabela de testes de um arquivo, com a falha detalhada abaixo."""
    title = SUITE_TITLES.get(file_name, file_name)
    lines = [
        f"#### 📄 {title} (`{file_name}`)",
        "",
        "| Test | Norm | Result |",
        "|---|---|---|",
    ]
    details: list[str] = []
    for runs in functions.values():
        statement, norm = split_norm(runs[0]["name"])
        status = worst_status([run["status"] for run in runs])
        passed = sum(1 for run in runs if run["status"] == "passed")
        suffix = f" ({passed}/{len(runs)} PDFs)" if len(runs) > 1 else ""
        lines.append(f"| {statement} | {norm} | {STATUS_EMOJI[status]}{suffix} |")
        details += [render_failure(run, statement) for run in runs if run["status"] == "failed"]
    return "\n".join(lines) + ("\n\n" + "\n\n".join(details) if details else "")


def render_failure(test: dict, statement: str) -> str:
    """Bloco recolhível com a mensagem da falha."""
    param = test.get("extra", {}).get("param", "")
    where = f" in `{param}`" if param else ""
    return "\n".join(
        [
            "<details>",
            f"<summary>❌ {statement}{where}</summary>",
            "",
            "```text",
            test.get("message", "no message"),
            "```",
            "",
            "</details>",
        ],
    )


def render_pdf_facts(pdf_path: Path) -> str:
    """Nome, páginas e tamanho do PDF testado (precisa do PyMuPDF; opcional)."""
    try:
        import pymupdf

        pages = len(pymupdf.open(pdf_path))
    except Exception:  # ruff: ignore[blind-except]
        pages = None
    size = pdf_path.stat().st_size / SIZE_UNIT if pdf_path.is_file() else 0
    pages_text = f"{pages} pages, " if pages else ""
    return f"**PDF:** `{pdf_path.name}` ({pages_text}{size:.0f} KB)"


def render_report(ctrf: dict, pdf_path: Path | None = None) -> str:
    """Markdown completo do relatório."""
    results = ctrf["results"]
    summary = results["summary"]
    files = group_by_test(results["tests"])
    verdict = "❌ **Some rules failed.**" if summary["failed"] else "✅ **All rules passed.**"
    parts = ["## 🧪 ABNT conformance of the PDF", "", verdict]
    if pdf_path is not None:
        parts += ["", render_pdf_facts(pdf_path)]
    parts += ["", render_summary(files), ""]
    parts += [render_file(name, functions) + "\n" for name, functions in files.items()]
    parts.append(
        "_Rules: `thesis-toolkit/docs/reference/guidelines-requirements.md`. "
        "How to run and how to add rules: `thesis-toolkit/docs/guides/en/16-tests-and-releases.md`._",
    )
    return "\n".join(parts) + "\n"


def main(arguments: list[str]) -> int:
    """Imprime o relatório; devolve 1 se algum teste falhou (para uso em pipeline)."""
    parser = argparse.ArgumentParser(description="Markdown report of the ABNT tests.")
    parser.add_argument("--ctrf", required=True, type=Path, help="JSON CTRF do pytest")
    parser.add_argument("--pdf", type=Path, default=None, help="PDF testado (para os dados)")
    parsed = parser.parse_args(arguments)
    ctrf = json.loads(parsed.ctrf.read_text(encoding="utf-8"))
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(render_report(ctrf, parsed.pdf))
    return 1 if ctrf["results"]["summary"]["failed"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
