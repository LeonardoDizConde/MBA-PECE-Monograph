r"""Gera a tabela de regras de thesis-toolkit/docs/guides/pt/16-tests-and-releases.md a partir das docstrings.

Uma regra, uma tabela: a frase "Dado ..., quando ..., então ... [Seção X]" de cada teste de
conformidade (``test_layout.py`` e ``test_document.py``) é a fonte; a doc só a repete.

Uso:
    python thesis-toolkit/tests/rules_table.py           imprime a tabela
    python thesis-toolkit/tests/rules_table.py --write   atualiza o guia
    python thesis-toolkit/tests/rules_table.py --check   falha se o guia estiver desatualizado
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path


TESTS_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = TESTS_DIRECTORY.parents[1]
sys.path.insert(0, str(TESTS_DIRECTORY))


RULE_PATTERN = re.compile(r"^(?P<sentence>.*?)\s*\[(?P<norm>[^\]]+)\]")
CONFORMITY_FILES = ("test_layout.py", "test_document.py")
GUIDE_FILE = (
    REPOSITORY_ROOT / "thesis-toolkit" / "docs" / "guides" / "pt" / "16-tests-and-releases.md"
)
START_MARKER = "<!-- rules:start (gerado por thesis-toolkit/tests/rules_table.py) -->"
END_MARKER = "<!-- rules:end -->"
HEADER = "| Regra | Norma | Arquivo |\n| --- | --- | --- |"


def collect_rules() -> list[tuple[str, str, str]]:
    """Linhas (frase, norma, arquivo) dos testes de conformidade, na ordem do código."""
    rows = []
    for file_name in CONFORMITY_FILES:
        tree = ast.parse((TESTS_DIRECTORY / file_name).read_text(encoding="utf-8"))
        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
                docstring = ast.get_docstring(node) or node.name
                text = " ".join(docstring.split())
                found = RULE_PATTERN.match(text)
                sentence, norm = (found["sentence"], found["norm"]) if found else (text, "n/a")
                rows.append((sentence.rstrip(". "), norm, file_name))
    return rows


def render_table() -> str:
    """A tabela em Markdown, entre os marcadores."""
    lines = [START_MARKER, "", HEADER]
    lines += [f"| {sentence} | {norm} | `{file}` |" for sentence, norm, file in collect_rules()]
    lines += ["", END_MARKER]
    return "\n".join(lines)


def updated_guide() -> str:
    """O guia com a tabela regenerada."""
    guide = GUIDE_FILE.read_text(encoding="utf-8")
    start = guide.index("<!-- rules:start")
    end = guide.index(END_MARKER) + len(END_MARKER)
    return guide[:start] + render_table() + guide[end:]


def main(arguments: list[str]) -> int:
    """Imprime, grava ou confere a tabela, conforme a opção."""
    if "--write" in arguments:
        GUIDE_FILE.write_text(updated_guide(), encoding="utf-8", newline="\n")
        print(f"{GUIDE_FILE.relative_to(REPOSITORY_ROOT)} atualizado.")
        return 0
    if "--check" in arguments:
        outdated = GUIDE_FILE.read_text(encoding="utf-8") != updated_guide()
        if outdated:
            print("a tabela de regras do guia 16 está desatualizada: rode make thesis:docs:rules")
        return int(outdated)
    print(render_table())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
