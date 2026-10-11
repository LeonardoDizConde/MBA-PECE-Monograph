"""Autoteste: as verificações precisam reprovar o que a norma proíbe.

Sem isto, um teste que nunca falha passaria despercebido. Os PDFs são gerados na hora, sem
depender de LaTeX nem de Docker. Não usa a opção --pdf.
"""

from __future__ import annotations

import pymupdf

import abnt_pdf


A4_POINTS = (595.28, 841.89)


def make_pdf(path, left_cm: float, top_cm: float, size: float = 12.0) -> str:
    """PDF de uma página A4 com uma linha de texto no ponto indicado."""
    document = pymupdf.open()
    page = document.new_page(width=A4_POINTS[0], height=A4_POINTS[1])
    page.insert_text(
        (left_cm * abnt_pdf.POINTS_PER_CENTIMETER, top_cm * abnt_pdf.POINTS_PER_CENTIMETER),
        "Texto de teste",
        fontsize=size,
    )
    target = str(path / "teste.pdf")
    document.save(target)
    return target


def problems_of(pdf: str) -> list[str]:
    document = abnt_pdf.open_document(pdf)
    return abnt_pdf.margin_violations(document, abnt_pdf.read_lines(pdf))


def test_given_a_conforming_page_when_checking_margins_then_nothing_is_reported(tmp_path):
    """Dado uma página dentro das margens, quando checamos as margens, então nada é reportado."""
    assert problems_of(make_pdf(tmp_path, left_cm=3.0, top_cm=4.0)) == []


def test_given_text_too_close_to_the_left_edge_when_checking_margins_then_it_is_reported(tmp_path):
    """Dado texto a 1 cm da borda esquerda, quando checamos as margens, então a esquerda é reprovada."""
    assert any("esquerda" in problem for problem in problems_of(make_pdf(tmp_path, 1.0, 4.0)))


def test_given_text_below_the_bottom_margin_when_checking_margins_then_it_is_reported(tmp_path):
    """Dado texto dentro da margem inferior, quando checamos as margens, então a inferior é reprovada."""
    assert any("inferior" in problem for problem in problems_of(make_pdf(tmp_path, 3.0, 28.5)))


def test_given_valid_and_invalid_sequences_when_checking_progression_then_only_valid_pass():
    """Dado sequências de numeração válidas e inválidas, quando checamos a progressão, então só as válidas passam."""
    follows = abnt_pdf.follows_progressively
    assert follows((1,), (1, 1))
    assert follows((1, 2), (1, 3))
    assert follows((1, 2), (2,))
    assert follows((2, 3, 1), (2, 4))
    assert not follows((1,), (1, 2))
    assert not follows((1, 1), (3,))
    assert not follows((2,), (2,))


def test_given_bold_and_plain_lines_when_parsing_heading_numbers_then_only_bold_ones_count():
    """Dado linhas em negrito e comuns, quando lemos números de título, então só as em negrito contam."""

    def line(text: str, *, bold: bool) -> abnt_pdf.Line:
        return abnt_pdf.Line(1, text, 3, 5, 10, 5.5, 5.4, 12, bold, 0)

    assert abnt_pdf.parse_heading_number(line("1.1", bold=True)) == (1, 1)
    assert abnt_pdf.parse_heading_number(line("2. REVISÃO", bold=True)) == (2,)
    assert abnt_pdf.parse_heading_number(line("1.1 Motivações", bold=False)) is None
    assert abnt_pdf.parse_heading_number(line("Motivações", bold=True)) is None


def test_given_accented_and_spaced_text_when_normalizing_then_accents_and_case_are_dropped():
    """Dado texto com acento e espaços repetidos, quando normalizamos, então acento e caixa somem."""
    assert abnt_pdf.normalize("  Folha  de Aprovação ") == "folha de aprovacao"
