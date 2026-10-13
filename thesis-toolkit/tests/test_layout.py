"""Regras de formato que valem para qualquer página (monografia ou exemplo).

Fonte das regras: thesis-toolkit/docs/reference/guidelines-requirements.md (Diretrizes USP, 5ª ed.).
"""

from __future__ import annotations

import statistics

import abnt_pdf


A4_WIDTH_CM = 21.0
A4_HEIGHT_CM = 29.7
BODY_FONT_SIZE = 12.0
SMALL_FONT_SIZES = (10.0, 11.0)
LINE_SPACING_RANGE = (1.4, 1.8)
SIZE_TOLERANCE = 0.3
MIN_SPACING_SAMPLES = 3
MAX_BODY_GAP_RATIO = 2.5


def test_given_any_page_when_measuring_the_paper_then_it_is_a4(document) -> None:
    """Dado qualquer página, quando medimos o papel, então ele é A4 (21 x 29,7 cm) [Seção 2.2]."""
    for page_number in range(1, len(document) + 1):
        width, height = abnt_pdf.page_size_cm(document, page_number)
        assert abs(width - A4_WIDTH_CM) < 0.05, f"página {page_number}: largura {width:.2f} cm"
        assert abs(height - A4_HEIGHT_CM) < 0.05, f"página {page_number}: altura {height:.2f} cm"


def test_given_the_monograph_when_measuring_text_margins_then_they_follow_the_guidelines(
    monograph, lines
) -> None:
    """Dado a monografia, quando medimos as margens do texto, então esquerda e superior têm 3 cm e direita e inferior 2 cm [Seção 2.2].

    Só na monografia: as páginas de exemplo de thesis-toolkit/docs/examples/ não seguem a geometria.
    """
    problems = abnt_pdf.margin_violations(monograph, lines)
    assert not problems, "texto fora das margens:\n" + "\n".join(problems[:15])


def test_given_a_numbered_page_when_locating_the_number_then_it_is_at_the_top_right(
    document, lines
) -> None:
    """Dado uma página numerada, quando localizamos o número, então ele está no canto superior direito [Seção 2.2.2].

    Em frente e verso, o número das folhas pares (verso) fica no canto superior esquerdo.
    """
    mirrored = abnt_pdf.mirrored_layout(lines)
    for line in lines:
        if not line.is_page_number:
            continue
        width, _ = abnt_pdf.page_size_cm(document, line.page)
        if mirrored and line.page % 2 == 0:
            assert line.left_cm < width / 2, (
                f"p.{line.page}: número do verso fora da metade esquerda"
            )
        else:
            assert line.left_cm > width / 2, f"p.{line.page}: número fora da metade direita"
        assert line.top_cm < abnt_pdf.MARGIN_TOP_CM, f"p.{line.page}: número abaixo da margem"


def test_given_the_pdf_when_listing_its_fonts_then_all_of_them_are_embedded(document) -> None:
    """Dado o PDF, quando listamos as fontes, então todas estão embutidas no arquivo [depósito digital]."""
    not_embedded = {font[3] for page in document for font in page.get_fonts() if font[1] == "n/a"}
    assert not not_embedded, f"fontes não embutidas: {sorted(not_embedded)}"


def test_given_the_pdf_when_reading_font_sizes_then_nothing_is_below_10pt(lines) -> None:
    """Dado o PDF, quando lemos os tamanhos de fonte, então nada fica abaixo de 10 pt (exceto a marca de nota de rodapé) [Seção 2.2].

    O número sobrescrito que chama a nota de rodapé é a exceção tipográfica.
    """
    too_small = [
        line
        for line in lines
        if line.size < min(SMALL_FONT_SIZES) - SIZE_TOLERANCE and not line.is_footnote_mark
    ]
    assert not too_small, "texto abaixo de 10 pt: " + ", ".join(
        f"p.{line.page} {line.size:.1f}pt {line.text[:25]!r}" for line in too_small[:8]
    )


def test_given_the_pdf_when_finding_the_dominant_size_then_body_text_is_12pt(lines) -> None:
    """Dado o PDF, quando achamos o tamanho predominante, então o texto corrente é 12 pt [Seção 2.2]."""
    size = abnt_pdf.dominant_size(list(lines))
    assert size is not None
    assert abs(size - BODY_FONT_SIZE) <= SIZE_TOLERANCE, f"tamanho predominante {size} pt"


def test_given_body_lines_when_measuring_line_spacing_then_it_is_one_and_a_half(
    document, lines
) -> None:
    """Dado linhas de corpo consecutivas, quando medimos a entrelinha, então ela é 1,5 [Seção 2.2.1].

    Em monografia, só as páginas textuais (a folha de rosto e outras usam espaço simples
    por exceção da norma).

    Mede a distância entre linhas consecutivas do corpo (12 pt, mesma coluna) dividida
    pelo tamanho da fonte, a métrica usada pelos trabalhos do curso. O "1,5" do Word é
    1,5 vez a altura natural da fonte (~1,15 em), ou seja ~1,7 vez o corpo: por isso a
    faixa vai até 1,8 (o modelo do curso mede 20,7 pt para 12 pt).
    """
    first_textual = abnt_pdf.first_page_of(document, "introducao") or 1
    ratios: list[float] = []
    textual_lines = [line for line in lines if line.page >= first_textual]
    for previous, current in zip(textual_lines, textual_lines[1:], strict=False):
        both_body = all(
            abs(line.size - BODY_FONT_SIZE) <= SIZE_TOLERANCE and not line.bold
            for line in (previous, current)
        )
        same_column = abs(previous.left_cm - current.left_cm) < 0.1
        gap = (current.top_cm - previous.top_cm) * abnt_pdf.POINTS_PER_CENTIMETER
        if (
            both_body
            and same_column
            and previous.page == current.page
            and 0 < gap < MAX_BODY_GAP_RATIO * BODY_FONT_SIZE
        ):
            ratios.append(gap / BODY_FONT_SIZE)
    if len(ratios) < MIN_SPACING_SAMPLES:
        import pytest

        pytest.skip("poucas linhas seguidas de corpo para medir a entrelinha")
    median = statistics.median(ratios)
    low, high = LINE_SPACING_RANGE
    assert low <= median <= high, f"entrelinha mediana {median:.2f} (esperado perto de 1,5)"
