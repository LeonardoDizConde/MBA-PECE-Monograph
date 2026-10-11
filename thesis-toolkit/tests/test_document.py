"""Regras da monografia inteira: ordem dos elementos, paginação, títulos e metadados.

Fonte das regras: thesis-toolkit/docs/reference/guidelines-requirements.md (Diretrizes USP, 5ª ed.,
NBR 14724, 6024, 6027). Estes testes pulam sozinhos quando o PDF é uma página de exemplo.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

import abnt_pdf


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]

# Elementos obrigatórios, na ordem das Diretrizes (Seção 3.1). Um template pode dispensar
# alguns (chave OMITS do thesis-toolkit/templates/<nome>/template.meta).
REQUIRED_ELEMENTS = (
    "folha de rosto",
    "folha de aprovacao",
    "resumo",
    "abstract",
    "sumario",
    "introducao",
    "referencias",
)
CAPTION_PATTERN = re.compile(r"^(Figura|Tabela|Quadro)\s+\d+\s*[–—-]")
CHAPTER_TOP_LIMIT_CM = abnt_pdf.MARGIN_TOP_CM + 0.6
CHAPTER_MIN_FONT_SIZE = 13.0
# Folhas de separação (APÊNDICES, ANEXOS) do abntex2: hoje saem sem número impresso.
# É um desvio conhecido do template (Seção 2.2.2 pede numeração contínua); veja
# thesis-toolkit/docs/guides/pt/15-architecture-and-extending.md, "Pendências conhecidas".
DIVIDER_TITLES = ("apendices", "anexos")


def page_of(monograph, title: str) -> int:
    """Página do marcador de nível 1, ou falha dizendo o que falta."""
    page = abnt_pdf.first_page_of(monograph, title)
    assert page is not None, f"falta o elemento obrigatório: {title!r}"
    return page


def test_given_the_final_pdf_when_reading_metadata_then_title_and_author_survive(monograph) -> None:
    """Dado o PDF final, quando lemos os metadados, então título e autor continuam presentes (o Ghostscript os apaga sem a opção 1.4) [pitfall do Ghostscript 10]."""
    metadata = monograph.metadata
    assert metadata.get("title"), "o PDF perdeu o título (/Info)"
    assert metadata.get("author"), "o PDF perdeu o autor (/Info)"


def test_given_the_bookmarks_when_listing_required_elements_then_they_exist_in_the_standard_order(
    monograph,
) -> None:
    """Dado os marcadores do PDF, quando listamos os elementos obrigatórios, então todos existem na ordem da norma [Seção 3.1]."""
    omitted = abnt_pdf.omitted_elements(REPOSITORY_ROOT)
    required = [title for title in REQUIRED_ELEMENTS if title not in omitted]
    missing = [title for title in required if abnt_pdf.first_page_of(monograph, title) is None]
    assert not missing, (
        f"faltam elementos obrigatórios: {missing}. Se o PDF foi gerado com outro template que o "
        "do thesis/main.tex, gere de novo (make thesis:build:main) e rode o teste."
    )
    pages = [page_of(monograph, title) for title in required]
    found = dict(zip(required, pages, strict=True))
    assert pages == sorted(pages), f"ordem fora da norma: {found}"


def test_given_the_pre_textual_part_when_looking_before_the_introduction_then_the_summary_is_last(
    monograph,
) -> None:
    """Dado a parte pré-textual, quando olhamos antes da Introdução, então o Sumário é o último elemento [Seção 3.1.2.1.11]."""
    titles = [title for level, title, _ in abnt_pdf.outline(monograph) if level == 1]
    between = titles[titles.index("sumario") + 1 : titles.index("introducao")]
    assert not between, f"elementos entre o Sumário e a Introdução: {between}"


def test_given_the_abstracts_when_reading_their_pages_then_both_have_keywords(
    monograph, lines
) -> None:
    """Dado o Resumo e o Abstract, quando lemos as páginas, então ambos têm palavras-chave [Seções 3.1.2.1.8 e 3.1.2.1.9]."""
    for title, label in (("resumo", "palavras-chave"), ("abstract", "keywords")):
        page = page_of(monograph, title)
        texts = [abnt_pdf.normalize(line.text) for line in lines if line.page == page]
        assert any(text.startswith(label) for text in texts), (
            f"a página do {title} não tem {label!r}"
        )


def test_given_the_work_title_when_checking_its_case_then_it_is_not_all_capitals(
    monograph, lines
) -> None:
    """Dado o título do trabalho, quando checamos a caixa, então ele não está todo em maiúsculas [Seções 3.1.1.1-c e 3.1.2.1.1-b]."""
    # O título de partida vem entre colchetes; a caixa vale igual, então só tiramos os colchetes.
    title = monograph.metadata.get("title", "").strip().strip("[]").strip()
    letters = [char for char in title if char.isalpha()]
    assert len(letters) < 4 or not title.isupper(), (
        f"título todo em maiúsculas: {title!r} (corrija TITLE no thesis/.env)"
    )
    cover_text = " ".join(line.text for line in lines if line.page == 1)
    assert abnt_pdf.normalize(title)[:20] in abnt_pdf.normalize(cover_text), "título fora da capa"


@pytest.mark.usefixtures("monograph")
def test_given_the_monograph_when_reading_text_colors_then_all_text_is_black(lines) -> None:
    """Dado a monografia, quando lemos as cores do texto, então todo o texto é preto [Seção 2.2]."""
    colored = [line for line in lines if line.color != 0]
    assert not colored, "texto colorido: " + ", ".join(
        f"p.{line.page} #{line.color:06x} {line.text[:20]!r}" for line in colored[:6]
    )


def test_given_pre_textual_pages_when_looking_for_numbers_then_none_is_printed(
    monograph, lines
) -> None:
    """Dado as páginas pré-textuais, quando procuramos número, então nenhum é impresso [Seção 2.2.2]."""
    first_textual = page_of(monograph, "introducao")
    numbered = [line.page for line in lines if line.page < first_textual and line.is_page_number]
    assert not numbered, f"números impressos antes da Introdução, nas páginas {numbered}"


def test_given_textual_pages_when_reading_printed_numbers_then_they_run_without_gaps(
    monograph, lines
) -> None:
    """Dado as páginas da Introdução ao fim, quando lemos os números impressos, então a sequência é contínua [Seção 2.2.2]."""
    first_textual = page_of(monograph, "introducao")
    printed: dict[int, int] = {}
    for line in lines:
        if line.page >= first_textual and line.is_page_number:
            printed[line.page] = int(line.text.strip())
    dividers = {
        line.page
        for line in lines
        if abnt_pdf.normalize(line.text) in DIVIDER_TITLES and line.size >= CHAPTER_MIN_FONT_SIZE
    }
    # Versos em branco do layout frente e verso (template abnt) não têm texto nem número.
    pages_with_text = {line.page for line in lines}
    missing = [
        page
        for page in range(first_textual, len(monograph) + 1)
        if page in pages_with_text and page not in printed and page not in dividers
    ]
    assert not missing, f"páginas textuais sem número: {missing}"
    offsets = {page - number for page, number in printed.items()}
    assert len(offsets) == 1, f"numeração com saltos ou repetições: {dict(sorted(printed.items()))}"


def test_given_each_chapter_when_looking_at_its_title_then_it_opens_a_page_in_bold_capitals(
    monograph, lines
) -> None:
    """Dado cada capítulo, quando olhamos o título, então ele abre a página em negrito e caixa alta [Seção 2.2.1 e NBR 6024]."""
    first_textual = page_of(monograph, "introducao")
    dividers = {line.page for line in lines if abnt_pdf.normalize(line.text) in DIVIDER_TITLES}
    chapter_pages = sorted(
        {
            page
            for level, _, page in abnt_pdf.outline(monograph)
            if level == 1 and page >= first_textual and page not in dividers
        },
    )
    for page in chapter_pages:
        heading = next(
            (line for line in lines if line.page == page and not line.is_page_number),
            None,
        )
        assert heading is not None, f"p.{page}: página sem texto"
        where = f"p.{page} {heading.text[:30]!r}"
        assert heading.top_cm < CHAPTER_TOP_LIMIT_CM, f"{where}: título não começa no topo"
        assert heading.bold, f"{where}: título sem negrito"
        assert heading.size >= CHAPTER_MIN_FONT_SIZE, f"{where}: título sem destaque de tamanho"
        letters = [char for char in heading.text if char.isalpha()]
        assert all(char.isupper() for char in letters), f"{where}: título fora da caixa alta"


def test_given_numbered_headings_when_reading_their_order_then_numbering_is_progressive(
    monograph, lines
) -> None:
    """Dado os títulos numerados, quando lemos a ordem, então a numeração é progressiva (1, 1.1, 1.2, 2) [NBR 6024]."""
    first_textual = page_of(monograph, "introducao")
    numbers = [
        number
        for line in lines
        if line.page >= first_textual and (number := abnt_pdf.parse_heading_number(line))
    ]
    if len(numbers) < 3:
        pytest.skip("poucos títulos numerados para conferir")
    assert numbers[0] == (1,), f"o primeiro título numerado deveria ser 1, veio {numbers[0]}"
    for previous, current in zip(numbers, numbers[1:], strict=False):
        assert abnt_pdf.follows_progressively(previous, current), (
            f"numeração fora de sequência: {'.'.join(map(str, previous))} -> "
            f"{'.'.join(map(str, current))}"
        )


def test_given_figure_and_table_captions_when_looking_below_them_then_each_has_a_source(
    monograph, lines
) -> None:
    """Dado as legendas de figuras, tabelas e quadros, quando olhamos abaixo, então cada uma tem Fonte [Seções 2.6 e 2.7]."""
    first_textual = page_of(monograph, "introducao")
    captions = [
        line
        for line in lines
        if line.page >= first_textual and CAPTION_PATTERN.match(line.text.strip())
    ]
    if not captions:
        pytest.skip("a monografia não tem figuras, tabelas nem quadros")
    sources = [line for line in lines if line.text.strip().lower().startswith("fonte:")]
    assert len(sources) >= len(captions), (
        f"{len(captions)} legendas, mas só {len(sources)} linhas 'Fonte:'"
    )
