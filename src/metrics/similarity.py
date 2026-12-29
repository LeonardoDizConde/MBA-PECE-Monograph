"""Similaridade de cosseno entre as versões dos agentes, por atividade.

Uso, a partir da raiz do repositório:

    make metrics:similarity

Sem o make: uv run src/metrics/similarity.py

Usa o scikit-learn, declarado no pyproject.toml da raiz (instalar com
"make python:install"). Lê os arquivos das atividades em src/ e grava três CSVs em src/metrics/results/:

- similarity-summary.csv: média, mínimo e máximo por atividade e momento;
- similarity-pairs.csv: a similaridade de cada par de agentes;
- similarity-files.csv: os arquivos comparados e a contagem de palavras.

Os CSVs usam ";" como separador e vírgula decimal, para abrir direto no Excel em
português.

Como é calculado
----------------
1. Para cada atividade são comparadas as versões dos 4 agentes, em dois momentos:
   - antes da crítica: "1 - individual.md";
   - depois da crítica: a seção "Versão remontada" de "4 - critica.md"
     (3ª rodada).
   Quando existe um arquivo "... revisão N.md", vale a revisão de maior número.
2. De cada texto são retirados os links, as marcas de fonte, como [12], e as
   seções finais (fontes consultadas, anotações e hipóteses).
3. Contam como palavra as sequências de 3 letras ou mais, em minúsculas. Não há
   lista de stopwords nem redução das palavras ao radical.
4. Cada texto vira um vetor TF-IDF (TfidfVectorizer do scikit-learn): o peso
   da palavra é o número de vezes em que ela aparece (TF) multiplicado por
   ln((1 + N) / (1 + df)) + 1 (IDF), em que N é o número de textos comparados
   (4) e df é em quantos deles a palavra está. O IDF é calculado para cada
   atividade e momento, separadamente.
5. A similaridade de um par é o cosseno do ângulo entre os dois vetores, de 0
   (nenhuma palavra em comum) a 1 (mesmas palavras nas mesmas proporções). São
   6 pares por atividade e momento, e o resultado é a média deles.
"""

import csv
import itertools
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SRC = Path(__file__).resolve().parent.parent
RESULTS = Path(__file__).resolve().parent / "results"

ACTIVITIES = [
    ("Visão do produto", "01-product-vision"),
    ("É, não é, faz, não faz", "02-is-is-not-does-does-not"),
    ("Personas", "03-personas"),
    ("Jornadas", "04-user-journeys"),
]
AGENTS = [
    ("PO", "po-marina-quintela"),
    ("UX", "uxr-caio-brandao"),
    ("Arq", "arq-helena-vasconcelos"),
    ("Dev", "dev-rafael-takahashi"),
]
MOMENTS = [("antes", "1 - individual"), ("depois", "4 - critica")]


def pick_file(folder, stem):
    """Devolve a última revisão de um arquivo, ou o original se não houver."""
    original = folder / f"{stem}.md"
    revisions = {}
    for path in folder.glob(f"{stem} - revisão *.md"):
        revisions[int(path.stem.rsplit(" ", 1)[1])] = path
    if revisions:
        return revisions[max(revisions)]
    if not original.exists():
        raise FileNotFoundError(original)
    return original


def extract_text(path, moment):
    """Recorta o trecho do arquivo que entra na comparação."""
    text = path.read_text(encoding="utf-8")
    if moment == "depois":
        parts = re.split(r"(?m)^## Versão remontada", text, maxsplit=1)
        if len(parts) != 2:
            raise ValueError(f"Sem a seção 'Versão remontada': {path}")
        text = parts[1]
    text = re.split(
        r"(?m)^## (?:Fontes consultadas|Anotações para a discussão|Hipóteses)",
        text,
    )[0]
    return re.sub(r"https?://\S+|\[\d+\]", "", text)


def make_vectorizer():
    return TfidfVectorizer(
        lowercase=True,
        token_pattern=r"[a-zà-ú]{3,}",
        smooth_idf=True,
        sublinear_tf=False,
        norm="l2",
    )


def number(value):
    return f"{value:.2f}".replace(".", ",")


def write_csv(name, header, rows):
    # utf-8-sig grava o BOM, que o Excel usa para reconhecer os acentos
    with open(RESULTS / name, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file, delimiter=";", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main():
    pairs = list(itertools.combinations(range(len(AGENTS)), 2))
    pair_names = [f"{AGENTS[i][0]}-{AGENTS[j][0]}" for i, j in pairs]
    summary, detail, files = [], [], []
    count_words = make_vectorizer().build_analyzer()

    for activity, folder in ACTIVITIES:
        for moment, stem in MOMENTS:
            texts = []
            for agent, agent_folder in AGENTS:
                path = pick_file(SRC / folder / agent_folder, stem)
                texts.append(extract_text(path, moment))
                files.append(
                    [
                        activity,
                        moment,
                        agent,
                        path.relative_to(SRC.parent).as_posix(),
                        len(count_words(texts[-1])),
                    ]
                )
            similarity = cosine_similarity(make_vectorizer().fit_transform(texts))
            values = [similarity[i, j] for i, j in pairs]
            mean = sum(values) / len(values)
            summary.append(
                [
                    activity,
                    moment,
                    number(mean),
                    number(min(values)),
                    number(max(values)),
                ]
            )
            detail.append([activity, moment, *map(number, values)])

    RESULTS.mkdir(exist_ok=True)
    header = ["Atividade", "Momento", "Média", "Mínimo", "Máximo"]
    write_csv("similarity-summary.csv", header, summary)
    write_csv("similarity-pairs.csv", ["Atividade", "Momento", *pair_names], detail)
    write_csv(
        "similarity-files.csv",
        ["Atividade", "Momento", "Agente", "Arquivo", "Palavras"],
        files,
    )

    for row in [header, *summary]:
        print(" | ".join(row))
    print(f"Gravado em {RESULTS.relative_to(SRC.parent).as_posix()}/")


if __name__ == "__main__":
    main()
