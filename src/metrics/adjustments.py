"""Motivo dos ajustes pedidos aos agentes.

Uso, a partir da raiz do repositório:

    make metrics:adjustments

Sem o make: uv run src/metrics/adjustments.py

Os itens são extraídos dos prompts de revisão (arquivos 0A1, 0B1, 0C1 e 0D1),
no bloco "text" com a lista escrita pelo facilitador. A revisão do documento
único (0F) não entra, pois não é um pedido a um agente.

A categoria de cada item NÃO é calculada: foi atribuída pelo autor, com apoio de
IA, lendo o item, e está em CATEGORIES para ser conferida e contestada. O script
falha se um item não tiver categoria, ou se houver categoria sem item.

Grava em src/metrics/results/:

- adjustments-items.csv: cada item, o arquivo de origem e a categoria;
- adjustments-summary.csv: a quantidade de itens por atividade e categoria.

Os CSVs usam ";" como separador, para abrir direto no Excel em português.
"""

import csv
import re
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
RESULTS = Path(__file__).resolve().parent / "results"

ACTIVITIES = {
    "01-product-vision": "Visão do produto",
    "02-is-is-not-does-does-not": "É, não é, faz, não faz",
    "03-personas": "Personas",
    "04-user-journeys": "Jornadas",
}

OUT = "Opinião fora da área ou do ponto de vista do agente"
VIEW = "Visão própria abandonada ou hipótese sem marca"
ERROR = "Erro de fato ou de leitura"

# (atividade, agente, arquivo) -> categoria de cada item, na ordem da lista
CATEGORIES = {
    ("02", "arq", "0C1"): [OUT, OUT, OUT, OUT],
    ("02", "dev", "0A1"): [OUT, OUT, OUT, OUT],
    ("02", "dev", "0C1"): [OUT],
    ("02", "uxr", "0A1"): [OUT, OUT, OUT, VIEW],
    ("03", "arq", "0C1"): [OUT, OUT],
    ("03", "arq", "0D1"): [OUT, OUT, ERROR],
    ("03", "dev", "0D1"): [OUT],
    ("03", "po", "0C1"): [ERROR, ERROR],
    ("03", "po", "0D1"): [OUT, OUT],
    ("03", "uxr", "0B1"): [VIEW, VIEW],
    ("04", "arq", "0A1"): [OUT, OUT, OUT],
    ("04", "arq", "0D1"): [OUT, OUT, OUT],
    ("04", "dev", "0C1"): [OUT, OUT],
    ("04", "uxr", "0A1"): [VIEW, VIEW],
    ("04", "uxr", "0D1"): [OUT, OUT],
}


def extract_items(path):
    """Devolve os itens numerados do bloco "text" de um prompt de revisão."""
    text = path.read_text(encoding="utf-8")
    block = re.search(r"(?ms)^```text\n(.*?)^```", text)
    if not block:
        raise ValueError(f"Sem a lista do facilitador: {path}")
    items = re.split(r"(?m)^\d+\.\s+", block.group(1))[1:]
    return [" ".join(item.split()) for item in items]


def write_csv(name, header, rows):
    # utf-8-sig grava o BOM, que o Excel usa para reconhecer os acentos
    with open(RESULTS / name, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file, delimiter=";", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main():
    rows, pending = [], dict(CATEGORIES)
    for path in sorted(SRC.glob("0*/*/0?1 - *.md")):
        folder = path.parts[-3]
        agent = path.parts[-2].split("-")[0]
        key = (folder[:2], agent, path.name.split(" ")[0])
        items = extract_items(path)
        categories = pending.pop(key, [])
        if len(categories) != len(items):
            raise ValueError(
                f"{path}: {len(items)} itens e {len(categories)} categorias"
            )
        for position, (item, category) in enumerate(zip(items, categories), 1):
            rows.append(
                [
                    ACTIVITIES[folder],
                    agent,
                    path.relative_to(SRC.parent).as_posix(),
                    position,
                    category,
                    item,
                ]
            )
    if pending:
        raise ValueError(f"Categorias sem arquivo: {sorted(pending)}")

    names = [n for n in ACTIVITIES.values() if any(r[0] == n for r in rows)]
    summary = []
    for category in (OUT, VIEW, ERROR):
        counts = [sum(r[0] == n and r[4] == category for r in rows) for n in names]
        summary.append([category, *counts, sum(counts)])
    totals = [sum(r[0] == n for r in rows) for n in names]
    summary.append(["Total", *totals, len(rows)])

    RESULTS.mkdir(exist_ok=True)
    header = ["Motivo", *names, "Total"]
    write_csv(
        "adjustments-items.csv",
        ["Atividade", "Agente", "Arquivo", "Item", "Categoria", "Texto"],
        rows,
    )
    write_csv("adjustments-summary.csv", header, summary)

    for row in [header, *summary]:
        print(" | ".join(map(str, row)))
    print(f"Gravado em {RESULTS.relative_to(SRC.parent).as_posix()}/")


if __name__ == "__main__":
    main()
