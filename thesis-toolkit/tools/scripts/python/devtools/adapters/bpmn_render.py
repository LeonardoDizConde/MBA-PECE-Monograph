r"""Converte diagramas BPMN 2.0 (``.bpmn``) em PDF vetorial, só com a biblioteca padrão.

O arquivo ``.bpmn`` é o XML que o Camunda Modeler, o bpmn.io, o Bizagi e o draw.io gravam.
Ele traz o modelo do processo e, em ``bpmndi``, a posição de cada elemento. Este módulo lê
as duas partes e desenha o resultado num PDF de uma página, ajustado ao tamanho do desenho,
com a fonte Helvetica (uma das 14 fontes padrão de todo leitor de PDF, então não há nada a
embutir).

Não depende de Node, de navegador nem de bibliotecas de terceiros: roda no Python do
computador ou dentro do container do TeX Live (que já traz ``python3``). Pode ser chamado
como programa::

    python3 thesis-toolkit/tools/scripts/python/devtools/adapters/bpmn_render.py in.bpmn out.pdf [in
    out ...]

Cobre o núcleo da notação: eventos (início, fim, intermediários e de borda, com marcadores de
mensagem, temporizador, sinal e término), tarefas e subprocessos, gateways (exclusivo,
paralelo, inclusivo e baseado em evento), piscinas e raias, fluxos de sequência e de
mensagem, associações, anotações de texto e objetos de dados. Ícones de tipo de tarefa
(usuário, serviço...) e marcadores de repetição não são desenhados.
"""

from __future__ import annotations

import math
import sys
import xml.etree.ElementTree as ET  # ruff: ignore[suspicious-xml-etree-import]  # .bpmn do próprio autor, local
import zlib
from dataclasses import dataclass, field
from itertools import starmap
from pathlib import Path


MODEL_NAMESPACE = "{http://www.omg.org/spec/BPMN/20100524/MODEL}"
DI_NAMESPACE = "{http://www.omg.org/spec/BPMN/20100524/DI}"
DC_NAMESPACE = "{http://www.omg.org/spec/DD/20100524/DC}"
DD_NAMESPACE = "{http://www.omg.org/spec/DD/20100524/DI}"

PADDING = 12.0
# 1 unidade do BPMN é 1 pixel CSS (1/96 pol.); o PDF usa pontos (1/72 pol.).
PIXEL_TO_POINT = 0.75
FONT_SIZE = 12.0
LINE_HEIGHT = 14.4
KAPPA = 0.5522847498
ARROW_LENGTH = 10.0
ARROW_HALF_WIDTH = 4.0
LANE_HEADER_WIDTH = 30.0
DEFAULT_LABEL_WIDTH = 90.0
DEFAULT_CHAR_WIDTH = 556

# Larguras da Helvetica (AFM, milésimos de em) dos caracteres ASCII 32 a 126.
HELVETICA_WIDTHS = (
    278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278,
    556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556,
    1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778,
    667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556,
    333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556,
    556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584,
)  # fmt: skip
ACCENT_BASES = {
    **dict.fromkeys("àáâãäå", "a"), **dict.fromkeys("ÀÁÂÃÄÅ", "A"),
    **dict.fromkeys("èéêë", "e"), **dict.fromkeys("ÈÉÊË", "E"),
    **dict.fromkeys("ìíîï", "i"), **dict.fromkeys("ÌÍÎÏ", "I"),
    **dict.fromkeys("òóôõö", "o"), **dict.fromkeys("ÒÓÔÕÖ", "O"),
    **dict.fromkeys("ùúûü", "u"), **dict.fromkeys("ÙÚÛÜ", "U"),
    "ç": "c", "Ç": "C", "ñ": "n", "Ñ": "N",
}  # fmt: skip

TASK_KINDS = frozenset({
    "task", "userTask", "serviceTask", "sendTask", "receiveTask", "manualTask",
    "businessRuleTask", "scriptTask", "callActivity", "subProcess", "transaction",
    "adHocSubProcess",
})  # fmt: skip
EVENT_KINDS = frozenset({
    "startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent",
    "boundaryEvent",
})  # fmt: skip
GATEWAY_KINDS = frozenset({
    "exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway",
    "complexGateway",
})  # fmt: skip
FLOW_KINDS = frozenset({"sequenceFlow", "messageFlow", "association", "dataInputAssociation",
                        "dataOutputAssociation"})  # fmt: skip
POOL_KINDS = frozenset({"participant", "lane"})


@dataclass
class Shape:
    """Um elemento posicionado (caixa) com o nome e o tipo do modelo."""

    kind: str
    name: str
    x: float
    y: float
    width: float
    height: float
    expanded: bool = True
    markers: list[str] = field(default_factory=list)
    label: tuple[float, float, float, float] | None = None


@dataclass
class Edge:
    """Uma ligação entre elementos, como linha poligonal."""

    kind: str
    name: str
    points: list[tuple[float, float]]
    label: tuple[float, float, float, float] | None = None


# ------------------------------------------------------------------ leitura do XML
def local_name(tag: str) -> str:
    """Nome do elemento sem o namespace."""
    return tag.rsplit("}", 1)[-1]


def read_bounds(parent: ET.Element) -> tuple[float, float, float, float] | None:
    """Lê ``dc:Bounds`` (x, y, largura, altura) de um filho direto, se existir."""
    bounds = parent.find(f"{DC_NAMESPACE}Bounds")
    if bounds is None:
        return None
    return (
        float(bounds.get("x", 0)),
        float(bounds.get("y", 0)),
        float(bounds.get("width", 0)),
        float(bounds.get("height", 0)),
    )


def read_model(root: ET.Element) -> dict[str, tuple[str, str, list[str]]]:
    """Mapa id -> (tipo, nome, marcadores de evento) de todo elemento do modelo."""
    model: dict[str, tuple[str, str, list[str]]] = {}
    for element in root.iter():
        element_id = element.get("id")
        if not element_id or not element.tag.startswith(MODEL_NAMESPACE):
            continue
        markers = [
            local_name(child.tag).removesuffix("EventDefinition")
            for child in element
            if local_name(child.tag).endswith("EventDefinition")
        ]
        text_child = element.find(f"{MODEL_NAMESPACE}text")
        name = element.get("name") or (text_child.text or "" if text_child is not None else "")
        model[element_id] = (local_name(element.tag), name, markers)
    return model


def read_label_bounds(node: ET.Element) -> tuple[float, float, float, float] | None:
    """Posição do rótulo (``bpmndi:BPMNLabel``) de uma forma ou aresta."""
    label = node.find(f"{DI_NAMESPACE}BPMNLabel")
    return read_bounds(label) if label is not None else None


def read_shapes(root: ET.Element, model: dict) -> list[Shape]:
    """Formas (``BPMNShape``) com o tipo e o nome do modelo."""
    shapes: list[Shape] = []
    for node in root.iter(f"{DI_NAMESPACE}BPMNShape"):
        known = model.get(node.get("bpmnElement", ""))
        own_bounds = node.find(f"{DC_NAMESPACE}Bounds")
        if known is None or own_bounds is None:
            continue
        kind, name, markers = known
        shapes.append(
            Shape(
                kind=kind,
                name=name,
                x=float(own_bounds.get("x", 0)),
                y=float(own_bounds.get("y", 0)),
                width=float(own_bounds.get("width", 0)),
                height=float(own_bounds.get("height", 0)),
                expanded=node.get("isExpanded", "true") != "false",
                markers=markers,
                label=read_label_bounds(node),
            ),
        )
    return shapes


def read_edges(root: ET.Element, model: dict) -> list[Edge]:
    """Arestas (``BPMNEdge``) com o tipo e o nome do modelo."""
    edges: list[Edge] = []
    for node in root.iter(f"{DI_NAMESPACE}BPMNEdge"):
        known = model.get(node.get("bpmnElement", ""))
        points = [
            (float(point.get("x", 0)), float(point.get("y", 0)))
            for point in node.findall(f"{DD_NAMESPACE}waypoint")
        ]
        if known is None or len(points) < 2:  # ruff: ignore[magic-value-comparison]
            continue
        edges.append(Edge(known[0], known[1], points, read_label_bounds(node)))
    return edges


# ------------------------------------------------------------------ texto e geometria
def char_width(char: str) -> int:
    """Largura de um caractere na Helvetica, em milésimos de em."""
    char = ACCENT_BASES.get(char, char)
    index = ord(char) - 32
    return HELVETICA_WIDTHS[index] if 0 <= index < len(HELVETICA_WIDTHS) else DEFAULT_CHAR_WIDTH


def text_width(text: str, size: float = FONT_SIZE) -> float:
    """Largura de um texto em pontos."""
    return sum(char_width(char) for char in text) * size / 1000


def wrap_text(text: str, max_width: float) -> list[str]:
    """Quebra o texto em linhas que cabem na largura (palavras longas ficam sozinhas)."""
    lines: list[str] = []
    for paragraph in text.splitlines() or [""]:
        current = ""
        for word in paragraph.split():
            candidate = f"{current} {word}".strip()
            if current and text_width(candidate) > max_width:
                lines.append(current)
                current = word
            else:
                current = candidate
        lines.append(current)
    return lines


# ------------------------------------------------------------------ escrita do PDF
class Canvas:
    """Acumula operadores gráficos do PDF, com o eixo y para baixo como no BPMN."""

    def __init__(self, left: float, top: float, height: float) -> None:
        """Guarda o deslocamento e a altura usados para virar o eixo y."""
        self.left = left
        self.top = top
        self.height = height
        self.operators: list[str] = []

    def point(self, x: float, y: float) -> tuple[float, float]:
        """Converte do desenho (y para baixo) para o PDF (y para cima)."""
        return x - self.left, self.height - (y - self.top)

    def emit(self, text: str) -> None:
        """Acrescenta um operador já formatado."""
        self.operators.append(text)

    def style(self, width: float = 1.5, *, dash: tuple[float, ...] = (), fill: str = "1 g") -> None:
        """Define espessura, tracejado e cor de preenchimento (branco por padrão)."""
        dash_text = f"[{' '.join(str(value) for value in dash)}] 0 d" if dash else "[] 0 d"
        self.emit(f"{width} w {dash_text} 0 G {fill}")

    def move_line(self, points: list[tuple[float, float]], *, close: bool = False) -> None:
        """Caminho poligonal."""
        first, *rest = starmap(self.point, points)
        self.emit(f"{first[0]:.2f} {first[1]:.2f} m")
        for x, y in rest:
            self.emit(f"{x:.2f} {y:.2f} l")
        if close:
            self.emit("h")

    def paint(self, mode: str) -> None:
        """Pinta o caminho: ``S`` traço, ``f`` preenchimento, ``B`` os dois."""
        self.emit(mode)

    def polygon(self, points: list[tuple[float, float]], mode: str = "B") -> None:
        """Polígono fechado."""
        self.move_line(points, close=True)
        self.paint(mode)

    def line(self, points: list[tuple[float, float]]) -> None:
        """Linha poligonal aberta, só traço."""
        self.move_line(points)
        self.paint("S")

    def ellipse(
        self,
        center: tuple[float, float],
        radii: tuple[float, float],
        mode: str = "B",
    ) -> None:
        """Elipse (centro e raios) por quatro curvas de Bézier."""
        cx, cy = center
        rx, ry = radii
        ox, oy = rx * KAPPA, ry * KAPPA
        x0, y0 = self.point(cx - rx, cy)
        self.emit(f"{x0:.2f} {y0:.2f} m")
        corners = (
            ((cx - rx, cy - oy), (cx - ox, cy - ry), (cx, cy - ry)),
            ((cx + ox, cy - ry), (cx + rx, cy - oy), (cx + rx, cy)),
            ((cx + rx, cy + oy), (cx + ox, cy + ry), (cx, cy + ry)),
            ((cx - ox, cy + ry), (cx - rx, cy + oy), (cx - rx, cy)),
        )
        for first, second, last in corners:
            coordinates = " ".join(
                f"{value:.2f}" for px, py in (first, second, last) for value in self.point(px, py)
            )
            self.emit(f"{coordinates} c")
        self.emit("h")
        self.paint(mode)

    def rounded_rectangle(
        self,
        box: tuple[float, float, float, float],
        radius: float,
        mode: str = "B",
    ) -> None:
        """Retângulo com cantos arredondados."""
        x, y, width, height = box
        r = min(radius, width / 2, height / 2)
        k = r * (1 - KAPPA)
        start = self.point(x + r, y)
        self.emit(f"{start[0]:.2f} {start[1]:.2f} m")
        steps = (
            ("l", [(x + width - r, y)]),
            ("c", [(x + width - k, y), (x + width, y + k), (x + width, y + r)]),
            ("l", [(x + width, y + height - r)]),
            (
                "c",
                [
                    (x + width, y + height - k),
                    (x + width - k, y + height),
                    (x + width - r, y + height),
                ],
            ),
            ("l", [(x + r, y + height)]),
            ("c", [(x + k, y + height), (x, y + height - k), (x, y + height - r)]),
            ("l", [(x, y + r)]),
            ("c", [(x, y + k), (x + k, y), (x + r, y)]),
        )
        for operator, points in steps:
            coordinates = " ".join(f"{v:.2f}" for px, py in points for v in self.point(px, py))
            self.emit(f"{coordinates} {operator}")
        self.emit("h")
        self.paint(mode)

    def text(
        self,
        lines: list[str],
        center_x: float,
        center_y: float,
        *,
        rotate: bool = False,
    ) -> None:
        """Texto centrado em (center_x, center_y); ``rotate`` gira 90 graus (rótulo de raia)."""
        block = LINE_HEIGHT * len(lines)
        for index, content in enumerate(lines):
            offset = -block / 2 + LINE_HEIGHT * index + LINE_HEIGHT * 0.78
            width = text_width(content)
            if rotate:
                px, py = self.point(center_x + offset - LINE_HEIGHT * 0.3, center_y + width / 2)
                matrix = f"0 1 -1 0 {px:.2f} {py:.2f} Tm"
            else:
                px, py = self.point(center_x - width / 2, center_y + offset)
                matrix = f"1 0 0 1 {px:.2f} {py:.2f} Tm"
            self.emit(f"BT /F1 {FONT_SIZE} Tf 0 g {matrix} {pdf_string(content)} Tj ET")


def pdf_string(text: str) -> str:
    """Literal de string do PDF em WinAnsi (octais para qualquer byte fora do ASCII)."""
    encoded = text.encode("cp1252", errors="replace")
    pieces = []
    for byte in encoded:
        if byte in {0x28, 0x29, 0x5C}:
            pieces.append("\\" + chr(byte))
        elif 32 <= byte < 127:  # ruff: ignore[magic-value-comparison]
            pieces.append(chr(byte))
        else:
            pieces.append(f"\\{byte:03o}")
    return "(" + "".join(pieces) + ")"


def build_pdf(canvas: Canvas, width: float, height: float) -> bytes:
    """Monta o arquivo PDF com uma página e a fonte Helvetica."""
    scale = PIXEL_TO_POINT
    drawing = f"{scale} 0 0 {scale} 0 0 cm\n" + "\n".join(canvas.operators)
    content = zlib.compress(drawing.encode("latin-1"))
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        (
            "<< /Type /Page /Parent 2 0 R "
            f"/MediaBox [0 0 {width * scale:.2f} {height * scale:.2f}] "
            "/Contents 5 0 R /Resources << /Font << /F1 4 0 R >> >> >>"
        ).encode(),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        f"<< /Length {len(content)} /Filter /FlateDecode >>\nstream\n".encode()
        + content
        + b"\nendstream",
    ]
    body = bytearray(b"%PDF-1.4\n")
    offsets = []
    for number, content_bytes in enumerate(objects, start=1):
        offsets.append(len(body))
        body += f"{number} 0 obj\n".encode() + content_bytes + b"\nendobj\n"
    xref = len(body)
    body += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
    for offset in offsets:
        body += f"{offset:010d} 00000 n \n".encode()
    body += (
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    )
    return bytes(body)


# ------------------------------------------------------------------ desenho dos elementos
def draw_event_marker(
    canvas: Canvas,
    shape: Shape,
    center: tuple[float, float],
    radius: float,
) -> None:
    """Marcadores de mensagem, temporizador, sinal e término dentro de um evento."""
    cx, cy = center
    for marker in shape.markers:
        canvas.style(1.5)
        if marker == "message":
            w, h = radius * 1.05, radius * 0.75
            canvas.polygon([
                (cx - w / 2, cy - h / 2),
                (cx + w / 2, cy - h / 2),
                (cx + w / 2, cy + h / 2),
                (cx - w / 2, cy + h / 2),
            ])
            canvas.line([(cx - w / 2, cy - h / 2), (cx, cy + h * 0.1), (cx + w / 2, cy - h / 2)])
        elif marker == "timer":
            canvas.ellipse((cx, cy), (radius * 0.62, radius * 0.62))
            canvas.line([(cx, cy), (cx, cy - radius * 0.45)])
            canvas.line([(cx, cy), (cx + radius * 0.3, cy + radius * 0.1)])
        elif marker == "signal":
            r = radius * 0.6
            canvas.polygon([(cx, cy - r), (cx + r, cy + r * 0.7), (cx - r, cy + r * 0.7)])
        elif marker == "terminate":
            canvas.style(1.5, fill="0 g")
            canvas.ellipse((cx, cy), (radius * 0.6, radius * 0.6))


def draw_event(canvas: Canvas, shape: Shape) -> None:
    """Círculo simples (início), grosso (fim) ou duplo (intermediário e de borda)."""
    cx, cy = shape.x + shape.width / 2, shape.y + shape.height / 2
    radius = min(shape.width, shape.height) / 2
    width = {"startEvent": 2.0, "endEvent": 4.0}.get(shape.kind, 1.5)
    canvas.style(width)
    canvas.ellipse((cx, cy), (radius, radius))
    if shape.kind in {"intermediateCatchEvent", "intermediateThrowEvent", "boundaryEvent"}:
        canvas.style(1.5)
        canvas.ellipse((cx, cy), (radius - 3, radius - 3), mode="S")
    draw_event_marker(canvas, shape, (cx, cy), radius)


def draw_gateway(canvas: Canvas, shape: Shape) -> None:
    """Losango com o símbolo do tipo de gateway."""
    cx, cy = shape.x + shape.width / 2, shape.y + shape.height / 2
    half_w, half_h = shape.width / 2, shape.height / 2
    canvas.style(2.0)
    canvas.polygon([(cx, cy - half_h), (cx + half_w, cy), (cx, cy + half_h), (cx - half_w, cy)])
    reach = shape.width * 0.17
    canvas.style(3.0)
    if shape.kind == "exclusiveGateway":
        canvas.line([(cx - reach, cy - reach), (cx + reach, cy + reach)])
        canvas.line([(cx - reach, cy + reach), (cx + reach, cy - reach)])
    elif shape.kind == "parallelGateway":
        canvas.line([(cx - reach * 1.3, cy), (cx + reach * 1.3, cy)])
        canvas.line([(cx, cy - reach * 1.3), (cx, cy + reach * 1.3)])
    elif shape.kind in {"inclusiveGateway", "eventBasedGateway"}:
        canvas.style(2.0)
        canvas.ellipse((cx, cy), (shape.width * 0.26, shape.width * 0.26), mode="S")


def draw_task(canvas: Canvas, shape: Shape) -> None:
    """Retângulo arredondado com o nome; subprocesso recolhido ganha o sinal de mais."""
    thick = 4.0 if shape.kind == "callActivity" else 2.0
    canvas.style(thick)
    canvas.rounded_rectangle((shape.x, shape.y, shape.width, shape.height), 10)
    is_subprocess = shape.kind in {"subProcess", "transaction", "adHocSubProcess"}
    if is_subprocess and shape.expanded and shape.height > 90:  # ruff: ignore[magic-value-comparison]
        canvas.text(
            wrap_text(shape.name, shape.width - 10)[:1], shape.x + shape.width / 2, shape.y + 16
        )
        return
    lines = wrap_text(shape.name, shape.width - 12)
    canvas.text(lines, shape.x + shape.width / 2, shape.y + shape.height / 2)
    if is_subprocess and not shape.expanded:
        bottom = shape.y + shape.height - 8
        center = shape.x + shape.width / 2
        canvas.style(1.5)
        canvas.rounded_rectangle((center - 7, bottom - 7, 14, 14), 0)
        canvas.line([(center - 4, bottom), (center + 4, bottom)])
        canvas.line([(center, bottom - 4), (center, bottom + 4)])


def draw_pool(canvas: Canvas, shape: Shape) -> None:
    """Piscina ou raia: retângulo com o nome girado no cabeçalho esquerdo."""
    canvas.style(1.5)
    canvas.polygon([
        (shape.x, shape.y),
        (shape.x + shape.width, shape.y),
        (shape.x + shape.width, shape.y + shape.height),
        (shape.x, shape.y + shape.height),
    ])
    canvas.line([
        (shape.x + LANE_HEADER_WIDTH, shape.y),
        (shape.x + LANE_HEADER_WIDTH, shape.y + shape.height),
    ])
    lines = wrap_text(shape.name, shape.height - 12)
    canvas.text(lines, shape.x + LANE_HEADER_WIDTH / 2, shape.y + shape.height / 2, rotate=True)


def draw_data_object(canvas: Canvas, shape: Shape) -> None:
    """Folha com canto dobrado (objeto de dados) ou cilindro simples (repositório)."""
    x, y, w, h = shape.x, shape.y, shape.width, shape.height
    canvas.style(1.5)
    if shape.kind == "dataStoreReference":
        canvas.rounded_rectangle((x, y, w, h), 8)
        canvas.line([(x, y + h * 0.22), (x + w, y + h * 0.22)])
        return
    fold = w * 0.3
    canvas.polygon([(x, y), (x + w - fold, y), (x + w, y + fold), (x + w, y + h), (x, y + h)])
    canvas.line([(x + w - fold, y), (x + w - fold, y + fold), (x + w, y + fold)])


def draw_annotation(canvas: Canvas, shape: Shape) -> None:
    """Anotação de texto: colchete à esquerda e o texto."""
    canvas.style(1.5)
    canvas.line([
        (shape.x + 12, shape.y),
        (shape.x, shape.y),
        (shape.x, shape.y + shape.height),
        (shape.x + 12, shape.y + shape.height),
    ])
    lines = wrap_text(shape.name, shape.width - 12)
    block = LINE_HEIGHT * len(lines)
    canvas.text(
        lines,
        shape.x + 6 + max(text_width(line) for line in lines) / 2 + 2,
        shape.y + max(block / 2, 8) + 2,
    )


DATA_KINDS = frozenset({"dataObjectReference", "dataStoreReference", "dataObject"})
EXTERNAL_LABEL_KINDS = EVENT_KINDS | GATEWAY_KINDS | {"dataObjectReference", "dataStoreReference"}


def draw_shape(canvas: Canvas, shape: Shape) -> None:
    """Escolhe o desenho pelo tipo do elemento; tipos desconhecidos viram um retângulo."""
    painters = (
        (EVENT_KINDS, draw_event),
        (GATEWAY_KINDS, draw_gateway),
        (TASK_KINDS, draw_task),
        (POOL_KINDS, draw_pool),
        (DATA_KINDS, draw_data_object),
        (frozenset({"textAnnotation"}), draw_annotation),
    )
    for kinds, painter in painters:
        if shape.kind in kinds:
            painter(canvas, shape)
            break
    if shape.kind in EXTERNAL_LABEL_KINDS:
        draw_external_label(canvas, shape)


def draw_external_label(canvas: Canvas, shape: Shape) -> None:
    """Nome de eventos, gateways e dados, fora da forma (no ``BPMNLabel`` ou abaixo)."""
    if not shape.name:
        return
    if shape.label:
        x, y, w, _ = shape.label
        lines = wrap_text(shape.name, max(w + 24, DEFAULT_LABEL_WIDTH))
        canvas.text(lines, x + w / 2, y + LINE_HEIGHT * len(lines) / 2)
        return
    lines = wrap_text(shape.name, DEFAULT_LABEL_WIDTH)
    canvas.text(
        lines,
        shape.x + shape.width / 2,
        shape.y + shape.height + 4 + LINE_HEIGHT * len(lines) / 2,
    )


def draw_arrow(
    canvas: Canvas, tip: tuple[float, float], origin: tuple[float, float], *, filled: bool
) -> None:
    """Ponta de seta em ``tip``, vinda da direção de ``origin``."""
    angle = math.atan2(tip[1] - origin[1], tip[0] - origin[0])
    back = (tip[0] - ARROW_LENGTH * math.cos(angle), tip[1] - ARROW_LENGTH * math.sin(angle))
    left = (
        back[0] + ARROW_HALF_WIDTH * math.sin(angle),
        back[1] - ARROW_HALF_WIDTH * math.cos(angle),
    )
    right = (
        back[0] - ARROW_HALF_WIDTH * math.sin(angle),
        back[1] + ARROW_HALF_WIDTH * math.cos(angle),
    )
    canvas.style(1.5, fill="0 g")
    if filled:
        canvas.polygon([tip, left, right], mode="f")
    else:
        canvas.line([left, tip, right])


def draw_edge(canvas: Canvas, edge: Edge) -> None:
    """Fluxo de sequência (seta cheia), de mensagem (tracejado, seta vazada) ou associação."""
    points = list(edge.points)
    dashed = {
        "messageFlow": (6, 4),
        "association": (2, 3),
        "dataInputAssociation": (2, 3),
        "dataOutputAssociation": (2, 3),
    }.get(edge.kind, ())
    has_arrow = edge.kind != "association"
    end_filled = edge.kind == "sequenceFlow"
    if has_arrow:
        tip, before = points[-1], points[-2]
        length = math.dist(tip, before) or 1.0
        shorten = min(ARROW_LENGTH * 0.9, length)
        points[-1] = (
            tip[0] + (before[0] - tip[0]) / length * shorten,
            tip[1] + (before[1] - tip[1]) / length * shorten,
        )
    canvas.style(1.5, dash=dashed)
    canvas.line(points)
    if edge.kind == "messageFlow":
        canvas.style(1.5)
        canvas.ellipse(edge.points[0], (3.5, 3.5))
    if has_arrow:
        canvas.style(1.5)
        draw_arrow(canvas, edge.points[-1], edge.points[-2], filled=end_filled)
    if edge.name:
        if edge.label:
            x, y, w, h = edge.label
            canvas.text(wrap_text(edge.name, max(w, 24)), x + w / 2, y + h / 2)
        else:
            mid = edge.points[len(edge.points) // 2]
            canvas.text([edge.name], mid[0], mid[1] - 8)


# ------------------------------------------------------------------ conversão
def drawing_bounds(shapes: list[Shape], edges: list[Edge]) -> tuple[float, float, float, float]:
    """Retângulo que contém todo o desenho (formas, rótulos e pontos das arestas)."""
    xs: list[float] = []
    ys: list[float] = []
    for shape in shapes:
        xs += [shape.x, shape.x + shape.width]
        ys += [shape.y, shape.y + shape.height + (22 if shape.name and not shape.label else 0)]
        if shape.label:
            xs += [shape.label[0], shape.label[0] + shape.label[2]]
            ys += [shape.label[1], shape.label[1] + shape.label[3]]
    for edge in edges:
        xs += [point[0] for point in edge.points]
        ys += [point[1] for point in edge.points]
        if edge.label:
            xs += [edge.label[0], edge.label[0] + edge.label[2]]
            ys += [edge.label[1], edge.label[1] + edge.label[3]]
    return min(xs), min(ys), max(xs), max(ys)


def render_bpmn(source: str) -> bytes:
    """Lê o texto de um ``.bpmn`` e devolve o PDF.

    Raises:
        ValueError: se o arquivo não tem a parte gráfica (``bpmndi:BPMNShape``).
    """
    root = ET.fromstring(source)  # ruff: ignore[suspicious-xml-element-tree-usage]# arquivo do próprio autor
    model = read_model(root)
    shapes = read_shapes(root, model)
    edges = read_edges(root, model)
    if not shapes:
        message = (
            "the file has no graphical part (bpmndi:BPMNShape); open it in the modeler and save"
        )
        raise ValueError(message)
    min_x, min_y, max_x, max_y = drawing_bounds(shapes, edges)
    width = max_x - min_x + 2 * PADDING
    height = max_y - min_y + 2 * PADDING
    canvas = Canvas(min_x - PADDING, min_y - PADDING, height)
    pools = [shape for shape in shapes if shape.kind in POOL_KINDS]
    others = [shape for shape in shapes if shape.kind not in POOL_KINDS]
    for shape in sorted(pools, key=lambda item: -item.width * item.height):
        draw_shape(canvas, shape)
    for shape in others:
        draw_shape(canvas, shape)
    for edge in edges:
        draw_edge(canvas, edge)
    return build_pdf(canvas, width, height)


def render_files(pairs: list[tuple[str, str]]) -> int:
    """Converte cada (entrada, saída); devolve 0 se tudo deu certo e 1 se algum falhou."""
    status = 0
    for source_path, output_path in pairs:
        try:
            pdf = render_bpmn(Path(source_path).read_text(encoding="utf-8"))
        except (OSError, ValueError, ET.ParseError) as error:
            print(f"error converting {source_path}: {error}", file=sys.stderr)
            status = 1
            continue
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_bytes(pdf)
        print(f"{source_path} -> {output_path}")
    return status


def main(arguments: list[str]) -> int:
    """Uso: ``bpmn_render.py entrada.bpmn saida.pdf [entrada saida ...]``."""
    if not arguments or len(arguments) % 2:
        print(
            "usage: bpmn_render.py <input.bpmn> <output.pdf> [<input> <output> ...]",
            file=sys.stderr,
        )
        return 2
    return render_files(list(zip(arguments[::2], arguments[1::2])))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
