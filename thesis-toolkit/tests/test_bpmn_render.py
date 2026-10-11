"""Testes do desenhista de BPMN (devtools/adapters/bpmn_render.py), em Python puro.

Cada teste gera o PDF na hora e o lê de volta com o PyMuPDF. Não usam a opção --pdf.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pymupdf
import pytest


sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "thesis-toolkit" / "tools" / "scripts" / "python")
)

from devtools.adapters import bpmn_render


EXAMPLE = (
    Path(__file__).resolve().parents[2]
    / "thesis-toolkit"
    / "docs"
    / "examples"
    / "bpmn"
    / "example-process.bpmn"
)

RICH_PROCESS = (Path(__file__).parent / "fixtures" / "rich-process.bpmn").read_text(
    encoding="utf-8",
)


def page_text(pdf_bytes: bytes) -> str:
    document = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    assert len(document) == 1
    return document[0].get_text()


def test_given_the_example_process_when_rendered_then_the_pdf_has_one_page_with_its_labels():
    """Dado o processo de exemplo, quando desenhado, então o PDF tem uma página com todos os rótulos."""
    text = page_text(bpmn_render.render_bpmn(EXAMPLE.read_text(encoding="utf-8")))
    for label in ("Escrever o", "Compilar o PDF", "Compilou?", "PDF pronto", "Ideia"):
        assert label in text


def test_given_pools_lanes_events_and_message_flows_when_rendered_then_it_does_not_fail():
    """Dado piscinas, raias, eventos e fluxos de mensagem, quando desenhados, então a conversão não falha e preserva acentos."""
    text = page_text(bpmn_render.render_bpmn(RICH_PROCESS))
    assert "Orientador" in text
    assert "ação, ç, ã" in text  # acentos passam pela codificação WinAnsi


def test_given_a_diagram_when_rendered_then_the_page_fits_the_drawing():
    """Dado um diagrama, quando desenhado, então a página tem o tamanho do desenho."""
    pdf = bpmn_render.render_bpmn(EXAMPLE.read_text(encoding="utf-8"))
    rect = pymupdf.open(stream=pdf, filetype="pdf")[0].rect
    assert 300 < rect.width < 700
    assert 80 < rect.height < 250


def test_given_a_bpmn_without_the_graphic_part_when_rendered_then_it_explains_the_problem():
    """Dado um BPMN sem a parte gráfica, quando desenhado, então o erro explica o que falta."""
    model_only = (
        '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" id="d">'
        '<bpmn:process id="p"><bpmn:task id="t" name="A"/></bpmn:process></bpmn:definitions>'
    )
    with pytest.raises(ValueError, match="graphical part"):
        bpmn_render.render_bpmn(model_only)


def test_given_a_text_with_parentheses_when_encoded_then_pdf_delimiters_are_escaped():
    """Dado um texto com parênteses e barra, quando codificado, então os delimitadores do PDF são escapados."""
    assert bpmn_render.pdf_string("a(b)c\\d") == "(a\\(b\\)c\\\\d)"


def test_given_a_long_label_when_wrapped_then_no_line_exceeds_the_width():
    """Dado um rótulo longo, quando quebrado em linhas, então nenhuma linha passa da largura."""
    lines = bpmn_render.wrap_text("Revisar todas as referências bibliográficas do capítulo", 90)
    assert len(lines) > 1
    assert all(bpmn_render.text_width(line) <= 90 for line in lines)
