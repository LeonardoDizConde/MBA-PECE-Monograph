"""Leitura de PDF para os testes de conformidade ABNT.

Transforma o PDF em linhas de texto com posição (em centímetros, a partir do canto
superior esquerdo), tamanho de fonte e negrito, que é tudo o que as regras medem.
"""

from __future__ import annotations

import functools
import re
import statistics
import unicodedata
from dataclasses import dataclass
from typing import TYPE_CHECKING

import pymupdf


if TYPE_CHECKING:
    from pathlib import Path

POINTS_PER_CENTIMETER = 72 / 2.54
BOLD_FLAG = 16
# Margens das Diretrizes USP (Seção 2.2), formato digital, em centímetros.
MARGIN_LEFT_CM = 3.0
MARGIN_TOP_CM = 3.0
MARGIN_RIGHT_CM = 2.0
MARGIN_BOTTOM_CM = 2.0
# Medidas de PDF têm arredondamento, e o rodapé de nota de rodapé do LaTeX avança até
# ~1,8 mm sobre a margem inferior; 2 mm de folga evita falsos alarmes sem esconder erros
# de verdade (margem errada costuma errar em centímetros).
TOLERANCE_CM = 0.2
# O número de página fica na faixa do cabeçalho, dentro da margem superior.
PAGE_NUMBER_BAND_CM = MARGIN_TOP_CM - 0.5
# Quanto o texto das folhas pares precisa estar à esquerda do das ímpares (1 cm no verso)
# para o PDF ser tratado como frente e verso.
MIRROR_MIN_SHIFT_CM = 0.5
FOOTNOTE_MARK_MAX_SIZE = 9.0
HEADING_NUMBER_PATTERN = re.compile(r"^(\d+(?:\.\d+)*)(?:\.?\s+\S.*|\.)?$")


@dataclass(frozen=True)
class Line:
    """Uma linha de texto do PDF."""

    page: int  # começa em 1
    text: str
    left_cm: float
    top_cm: float
    right_cm: float
    bottom_cm: float
    baseline_cm: float
    size: float
    bold: bool
    color: int

    @property
    def is_footnote_mark(self) -> bool:
        """Número sobrescrito de nota de rodapé (dígitos em corpo pequeno)."""
        return self.text.strip().isdigit() and self.size < FOOTNOTE_MARK_MAX_SIZE

    @property
    def is_page_number(self) -> bool:
        """Número impresso sozinho na faixa do cabeçalho."""
        return self.text.strip().isdigit() and self.top_cm < PAGE_NUMBER_BAND_CM


def normalize(text: str) -> str:
    """Minúsculas, sem acentos e sem espaços repetidos (para comparar títulos)."""
    decomposed = unicodedata.normalize("NFKD", text)
    unaccented = "".join(char for char in decomposed if not unicodedata.combining(char))
    return " ".join(unaccented.lower().split())


@functools.lru_cache(maxsize=8)
def open_document(pdf_path: str) -> pymupdf.Document:
    """Abre o PDF uma vez por execução."""
    return pymupdf.open(pdf_path)


def _line_from_raw(page_index: int, raw_line: dict) -> Line | None:
    """Converte uma linha crua do PyMuPDF em ``Line``; None se não houver texto."""
    spans = [span for span in raw_line["spans"] if span["text"].strip()]
    if not spans:
        return None
    first_span = spans[0]
    left, top, right, bottom = raw_line["bbox"]
    return Line(
        page=page_index,
        text="".join(span["text"] for span in raw_line["spans"]),
        left_cm=left / POINTS_PER_CENTIMETER,
        top_cm=top / POINTS_PER_CENTIMETER,
        right_cm=right / POINTS_PER_CENTIMETER,
        bottom_cm=bottom / POINTS_PER_CENTIMETER,
        baseline_cm=first_span["origin"][1] / POINTS_PER_CENTIMETER,
        size=first_span["size"],
        bold=bool(first_span["flags"] & BOLD_FLAG),
        color=first_span["color"],
    )


def _page_lines(page_index: int, page: object) -> list[Line]:
    """Todas as linhas de texto de uma página."""
    raw_lines = (
        raw_line for block in page.get_text("dict")["blocks"] for raw_line in block.get("lines", [])
    )
    converted = (_line_from_raw(page_index, raw_line) for raw_line in raw_lines)
    return [line for line in converted if line is not None]


@functools.lru_cache(maxsize=8)
def read_lines(pdf_path: str) -> tuple[Line, ...]:
    """Todas as linhas de texto do PDF, na ordem de leitura."""
    document = open_document(pdf_path)
    lines: list[Line] = []
    for page_index, page in enumerate(document, start=1):
        lines.extend(_page_lines(page_index, page))
    return tuple(lines)


def page_size_cm(document: pymupdf.Document, page_number: int) -> tuple[float, float]:
    """Largura e altura da página (começa em 1), em centímetros."""
    rect = document[page_number - 1].rect
    return rect.width / POINTS_PER_CENTIMETER, rect.height / POINTS_PER_CENTIMETER


def outline(document: pymupdf.Document) -> list[tuple[int, str, int]]:
    """Marcadores do PDF: (nível, título normalizado, página que começa em 1)."""
    return [(level, normalize(title), page) for level, title, page in document.get_toc()]


def is_monograph(document: pymupdf.Document) -> bool:
    """Diz se é a monografia inteira (e não uma página de exemplo)."""
    titles = {title for level, title, _ in outline(document) if level == 1}
    return "introducao" in titles and len(document) >= 8


def first_page_of(document: pymupdf.Document, title: str) -> int | None:
    """Primeira página (começa em 1) cujo marcador de nível 1 tem esse título."""
    wanted = normalize(title)
    for level, entry_title, page in outline(document):
        if level == 1 and entry_title == wanted:
            return page
    return None


def dominant_size(lines: list[Line]) -> float | None:
    """Tamanho de fonte que mais aparece, contando caracteres."""
    counts: dict[float, int] = {}
    for line in lines:
        size = round(line.size, 1)
        counts[size] = counts.get(size, 0) + len(line.text)
    return max(counts, key=lambda size: counts[size]) if counts else None


def parse_heading_number(line: Line) -> tuple[int, ...] | None:
    """Número de um título de seção em negrito ("1.1 Motivações" vira (1, 1))."""
    if not line.bold:
        return None
    found = HEADING_NUMBER_PATTERN.match(line.text.strip())
    if found is None:
        return None
    return tuple(int(part) for part in found.group(1).split("."))


def follows_progressively(previous: tuple[int, ...], current: tuple[int, ...]) -> bool:
    """NBR 6024: a seção seguinte é irmã, filha ou irmã de um ancestral, sem pular número."""
    if current == (*previous, 1):
        return True
    for depth in range(1, len(previous) + 1):
        if current == (*previous[: depth - 1], previous[depth - 1] + 1):
            return True
    return False


def mirrored_layout(lines: tuple[Line, ...]) -> bool:
    """O PDF é frente e verso: o texto das folhas pares começa mais à esquerda que o das ímpares.

    No verso (``twoside``) as margens esquerda e direita trocam de lugar (Seção 2.2): 2 cm à
    esquerda e 3 cm à direita. A página 1 do PDF é sempre o anverso.
    """
    leftmost: dict[int, float] = {}
    for line in lines:
        if not line.is_page_number:
            leftmost[line.page] = min(leftmost.get(line.page, line.left_cm), line.left_cm)
    odd = [value for page, value in leftmost.items() if page % 2 == 1]
    even = [value for page, value in leftmost.items() if page % 2 == 0]
    if not odd or not even:
        return False
    return statistics.median(even) <= statistics.median(odd) - MIRROR_MIN_SHIFT_CM


def margin_violations(document: pymupdf.Document, lines: tuple[Line, ...]) -> list[str]:
    """Linhas que invadem as margens das Diretrizes (Seção 2.2, formato digital e frente/verso)."""
    problems: list[str] = []
    mirrored = mirrored_layout(lines)
    for line in lines:
        if line.is_page_number:
            continue  # o número fica na faixa do cabeçalho, de propósito
        width, height = page_size_cm(document, line.page)
        verso = mirrored and line.page % 2 == 0
        left_minimum, right_minimum = (
            (MARGIN_RIGHT_CM, MARGIN_LEFT_CM) if verso else (MARGIN_LEFT_CM, MARGIN_RIGHT_CM)
        )
        measures = {
            "esquerda": (line.left_cm, left_minimum),
            "superior": (line.top_cm, MARGIN_TOP_CM),
            "direita": (width - line.right_cm, right_minimum),
            "inferior": (height - line.baseline_cm, MARGIN_BOTTOM_CM),
        }
        problems.extend(
            f"p.{line.page} {side} {value:.2f} cm (mínimo {minimum}): {line.text[:30]!r}"
            for side, (value, minimum) in measures.items()
            if value < minimum - TOLERANCE_CM
        )
    return problems


def _omits_of(metadata_file: Path) -> set[str]:
    """Os itens da chave ``OMITS=`` de um template.meta (normalizados)."""
    for raw_line in metadata_file.read_text(encoding="utf-8").splitlines():
        if raw_line.startswith("OMITS="):
            return {
                normalize(item) for item in raw_line.partition("=")[2].split(",") if item.strip()
            }
    return set()


def current_template_name(repository_root: Path) -> str | None:
    """O template escolhido no thesis/main.tex (a macro de nome do template), ex.: ``abnt/generic``."""
    main_tex = (repository_root / "thesis" / "main.tex").read_text(encoding="utf-8")
    found = re.search(r"^\\newcommand\{\\templatename\}\{([^}]+)\}", main_tex, re.MULTILINE)
    return found.group(1) if found else None


def omitted_elements(repository_root: Path) -> set[str]:
    """Elementos obrigatórios que o template do thesis/main.tex dispensa (chave OMITS do .meta)."""
    template_name = current_template_name(repository_root)
    if template_name is None:
        return set()
    metadata_file = (
        repository_root / "thesis-toolkit" / "templates" / template_name / "meta" / "template.meta"
    )
    return _omits_of(metadata_file) if metadata_file.is_file() else set()


def default_pdf_paths(repository_root: Path) -> list[Path]:
    """O PDF mais recente de thesis/output/ gerado com o template escolhido no main.tex.

    O nome do arquivo leva o template (``Monograph_<autor>_<abnt-generic>_<data>.pdf``); um PDF de
    outro template seria medido contra as regras erradas, então não entra.
    """
    template_name = current_template_name(repository_root)
    pattern = f"*_{template_name.replace('/', '-')}_*.pdf" if template_name else "*.pdf"
    candidates = sorted(
        (repository_root / "thesis" / "output").glob(pattern),
        key=lambda path: path.stat().st_mtime,
    )
    return candidates[-1:]
