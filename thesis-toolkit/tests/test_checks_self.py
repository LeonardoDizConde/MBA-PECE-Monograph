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


def test_given_a_toc_page_number_below_the_header_band_when_classifying_then_it_is_not_a_page_number():
    """Dado o número de página de uma linha do Sumário a 3 cm do topo, quando classificamos, então ele não é número de página.

    Quando o Sumário passa de uma página, a primeira entrada da folha seguinte começa na margem
    superior e termina em um número solto, que não é o número da folha.
    """

    def line(text: str, top_cm: float) -> abnt_pdf.Line:
        bold = False
        return abnt_pdf.Line(1, text, 18.5, top_cm, 19.0, top_cm + 0.5, top_cm + 0.4, 12, bold, 0)

    assert line("10", top_cm=1.75).is_page_number
    assert not line("19", top_cm=3.03).is_page_number
    assert not line("Capítulo 1", top_cm=1.75).is_page_number


def make_two_page_pdf(path, odd_left_cm: float, even_left_cm: float) -> str:
    """PDF de duas páginas A4: o texto da 1ª (anverso) e o da 2ª (verso) em posições diferentes."""
    document = pymupdf.open()
    for left_cm in (odd_left_cm, even_left_cm):
        page = document.new_page(width=A4_POINTS[0], height=A4_POINTS[1])
        page.insert_text(
            (left_cm * abnt_pdf.POINTS_PER_CENTIMETER, 4.0 * abnt_pdf.POINTS_PER_CENTIMETER),
            "Texto de teste",
            fontsize=12.0,
        )
    target = str(path / "frente-verso.pdf")
    document.save(target)
    return target


def test_given_a_double_sided_layout_when_checking_margins_then_the_verso_may_start_at_2cm(
    tmp_path,
):
    """Dado frente e verso (verso a 2 cm da esquerda), quando checamos as margens, então nada é reportado."""
    assert problems_of(make_two_page_pdf(tmp_path, odd_left_cm=3.0, even_left_cm=2.0)) == []


def test_given_a_single_sided_layout_when_the_second_page_starts_at_2cm_then_it_is_reported(
    tmp_path,
):
    """Dado página única com a 2ª página a 2 cm da esquerda, quando checamos, então a esquerda é reprovada."""
    pdf = make_two_page_pdf(tmp_path, odd_left_cm=3.0, even_left_cm=3.0)
    assert problems_of(pdf) == []
    document = pymupdf.open()
    for left_cm in (2.0, 2.0):
        page = document.new_page(width=A4_POINTS[0], height=A4_POINTS[1])
        page.insert_text(
            (left_cm * abnt_pdf.POINTS_PER_CENTIMETER, 4.0 * abnt_pdf.POINTS_PER_CENTIMETER),
            "Texto",
            fontsize=12.0,
        )
    target = str(tmp_path / "estreito.pdf")
    document.save(target)
    assert any("esquerda" in problem for problem in problems_of(target))
