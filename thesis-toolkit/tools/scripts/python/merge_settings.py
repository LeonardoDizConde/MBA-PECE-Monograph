#!/usr/bin/env python3
"""Mescla um arquivo de configuração do toolkit em um que já existe, sem sobrescrever o seu.

Usado pelo ``setup-root`` (``.sh`` e ``.ps1``) para ``.vscode/*.json``. Só biblioteca padrão, de
propósito: roda em qualquer Python 3 (inclusive o de uma imagem Docker, quando o computador não
tem Python).

Regras (nada que já existe no destino é alterado ou removido):

* JSON com comentários (``settings.json``, ``launch.json``, ``extensions.json``):
  - chave que falta no destino é acrescentada, com o texto original (comentários inclusos);
  - lista cujo item falta é acrescentada: objetos se comparam por ``name`` ou ``id``, os demais
    valores por igualdade;
  - objeto presente nos dois é mesclado de forma recursiva;
  - valor diferente para a mesma chave **fica como está** (o seu vence).
* O fim de linha do destino (LF ou CRLF) é respeitado nos trechos acrescentados.

Uso: ``merge_settings.py [--dry-run] [--output ARQUIVO] ORIGEM DESTINO``. Imprime uma linha:
``unchanged kept <m>``, ``merged <n> kept <m>`` ou ``error <mensagem>``; sai com 0 (1 em erro).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


WHITESPACE = " \t\r\n﻿"
SCALAR_END = ",]} \t\r\n/"
INDENT = "    "
EXPECTED_ARGUMENT_COUNT = 2

ERROR_UNCLOSED_BLOCK_COMMENT = "unclosed /* comment"
ERROR_TRAILING_TEXT = "extra text after the value"
ERROR_UNCLOSED_STRING = "unclosed string"
ERROR_UNEXPECTED_END = "unexpected end"
ERROR_UNCLOSED_OBJECT = "unclosed object"
ERROR_UNCLOSED_ARRAY = "unclosed array"
ERROR_INVALID_KEY = "invalid key"
ERROR_MISSING_COLON = "missing ':'"
ERROR_INVALID_VALUE = "invalid value"
ERROR_ROOT_NOT_OBJECT = "the root must be an object"
USAGE = "usage: merge_settings.py [--dry-run] [--output FILE] SOURCE TARGET"


class JsoncError(ValueError):
    """JSON com comentários inválido."""


class Node:
    """Um valor do JSON, com a posição dele no texto."""

    def __init__(self, kind: str, start: int) -> None:
        """Cria o nó; ``kind`` é ``object``, ``array`` ou ``scalar``."""
        self.kind = kind
        self.start = start
        self.end = start
        self.members: list[tuple[str, Node]] = []
        self.items: list[Node] = []
        self.text = ""


class Parser:
    """Leitor mínimo de JSON com comentários (``//``, ``/* */``) e vírgula final."""

    def __init__(self, text: str) -> None:
        """Prepara o leitor para ``text``."""
        self.text = text
        self.position = 0

    def skip(self) -> None:
        """Avança sobre espaços e comentários.

        Raises:
            JsoncError: se um comentário ``/*`` não for fechado.
        """
        text = self.text
        while self.position < len(text):
            if text[self.position] in WHITESPACE:
                self.position += 1
            elif text.startswith("//", self.position):
                newline = text.find("\n", self.position)
                self.position = len(text) if newline < 0 else newline + 1
            elif text.startswith("/*", self.position):
                closing = text.find("*/", self.position + 2)
                if closing < 0:
                    raise JsoncError(ERROR_UNCLOSED_BLOCK_COMMENT)
                self.position = closing + 2
            else:
                break

    def parse(self) -> Node:
        """Lê o documento inteiro.

        Raises:
            JsoncError: se o texto não for JSON com comentários válido.
        """
        self.skip()
        node = self.value()
        self.skip()
        if self.position != len(self.text):
            raise JsoncError(ERROR_TRAILING_TEXT)
        return node

    def string(self) -> str:
        """Lê uma string JSON e devolve o valor dela.

        Raises:
            JsoncError: se a string não for fechada.
        """
        start = self.position
        self.position += 1
        while self.position < len(self.text):
            character = self.text[self.position]
            if character == "\\":
                self.position += 2
                continue
            if character == '"':
                self.position += 1
                return json.loads(self.text[start : self.position])
            self.position += 1
        raise JsoncError(ERROR_UNCLOSED_STRING)

    def value(self) -> Node:
        """Lê um valor (objeto, lista ou escalar).

        Raises:
            JsoncError: se o valor for inválido ou o texto acabar antes dele.
        """
        if self.position >= len(self.text):
            raise JsoncError(ERROR_UNEXPECTED_END)
        start = self.position
        character = self.text[start]
        if character == "{":
            node = self.object_node(start)
        elif character == "[":
            node = self.array_node(start)
        else:
            node = self.scalar_node(start)
        node.end = self.position
        node.text = self.text[start : self.position]
        return node

    def member(self) -> tuple[str, Node]:
        """Lê ``"chave": valor`` (a posição está na aspa da chave).

        Raises:
            JsoncError: se a chave ou o ``:`` estiverem errados.
        """
        if self.text[self.position] != '"':
            raise JsoncError(ERROR_INVALID_KEY)
        key = self.string()
        self.skip()
        if self.text[self.position : self.position + 1] != ":":
            raise JsoncError(ERROR_MISSING_COLON)
        self.position += 1
        self.skip()
        return key, self.value()

    def object_node(self, start: int) -> Node:
        """Lê ``{ ... }``.

        Raises:
            JsoncError: se o objeto não for fechado.
        """
        node = Node("object", start)
        self.position += 1
        while True:
            self.skip()
            if self.position >= len(self.text):
                raise JsoncError(ERROR_UNCLOSED_OBJECT)
            character = self.text[self.position]
            if character == "}":
                self.position += 1
                return node
            if character == ",":
                self.position += 1
            else:
                node.members.append(self.member())

    def array_node(self, start: int) -> Node:
        """Lê ``[ ... ]``.

        Raises:
            JsoncError: se a lista não for fechada.
        """
        node = Node("array", start)
        self.position += 1
        while True:
            self.skip()
            if self.position >= len(self.text):
                raise JsoncError(ERROR_UNCLOSED_ARRAY)
            character = self.text[self.position]
            if character == "]":
                self.position += 1
                return node
            if character == ",":
                self.position += 1
                continue
            node.items.append(self.value())

    def scalar_node(self, start: int) -> Node:
        """Lê string, número, ``true``, ``false`` ou ``null``.

        Raises:
            JsoncError: se não houver um valor ali.
        """
        node = Node("scalar", start)
        if self.text[start] == '"':
            self.string()
            return node
        while self.position < len(self.text) and self.text[self.position] not in SCALAR_END:
            self.position += 1
        if self.position == start:
            raise JsoncError(ERROR_INVALID_VALUE)
        return node


def plain(node: Node) -> object:
    """O valor Python do nó (para comparar)."""
    if node.kind == "object":
        return {key: plain(value) for key, value in node.members}
    if node.kind == "array":
        return [plain(item) for item in node.items]
    return json.loads(node.text)


def identity(node: Node) -> object:
    """Como reconhecer o mesmo item de lista: ``name``, ``id`` ou o próprio valor."""
    if node.kind == "object":
        for key, value in node.members:
            if key in {"name", "id"} and value.kind == "scalar":
                return (key, plain(value))
    return json.dumps(plain(node), sort_keys=True)


def line_indent(text: str, position: int) -> str:
    """O recuo (espaços e tabs) da linha em que ``position`` está."""
    line_start = text.rfind("\n", 0, position) + 1
    line = text[line_start:position]
    return line[: len(line) - len(line.lstrip())]


class Merger:
    """Calcula as inserções no texto do destino."""

    def __init__(self, source_text: str, target_text: str) -> None:
        """Guarda os dois textos; ``result()`` devolve o destino com as inserções."""
        self.source_text = source_text
        self.target_text = target_text
        self.eol = "\r\n" if "\r\n" in target_text else "\n"
        self.insertions: list[tuple[int, str]] = []
        self.added = 0
        self.kept = 0

    def after_last(self, last_end: int) -> tuple[int, bool]:
        """Posição para inserir depois do último item e se já há uma vírgula ali."""
        parser = Parser(self.target_text)
        parser.position = last_end
        parser.skip()
        if self.target_text[parser.position : parser.position + 1] == ",":
            return parser.position + 1, True
        return last_end, False

    def reindent(self, entry: tuple[str, str], indent: str) -> str:
        """Troca o recuo do texto de origem pelo do destino e usa o fim de linha do destino."""
        text, source_indent = entry
        first, *rest = text.replace("\r\n", "\n").split("\n")
        lines = [first]
        for line in rest:
            body = line[len(source_indent) :] if line.startswith(source_indent) else line.lstrip()
            lines.append(indent + body)
        return self.eol.join(lines)

    def append(self, container: Node, entries: list[tuple[str, str]], *, key_style: bool) -> None:
        """Acrescenta textos ao fim de um objeto ou lista do destino."""
        if not entries:
            return
        text = self.target_text
        children = [value for _, value in container.members] if key_style else container.items
        base_indent = line_indent(text, container.start)
        if children:
            multiline = "\n" in text[container.start : children[-1].start]
            indent = line_indent(text, children[-1].start) if multiline else base_indent + INDENT
            position, has_comma = self.after_last(children[-1].end)
            body = ("," + self.eol).join(indent + self.reindent(entry, indent) for entry in entries)
            insertion = ("" if has_comma else ",") + self.eol + body
            if has_comma:
                insertion += ","
            self.insertions.append((position, insertion))
        else:
            indent = base_indent + INDENT
            body = ("," + self.eol).join(indent + self.reindent(entry, indent) for entry in entries)
            insertion = self.eol + body + self.eol + base_indent
            self.insertions.append((container.start + 1, insertion))
        self.added += len(entries)

    def merge_object(self, source: Node, target: Node) -> None:
        """Acrescenta as chaves que faltam e mescla os objetos que existem nos dois."""
        existing = dict(target.members)
        new_entries: list[tuple[str, str]] = []
        for key, source_value in source.members:
            if key not in existing:
                entry = f"{json.dumps(key, ensure_ascii=False)}: {source_value.text}"
                new_entries.append((entry, line_indent(self.source_text, source_value.start)))
                continue
            self.merge_value(source_value, existing[key])
        self.append(target, new_entries, key_style=True)

    def merge_array(self, source: Node, target: Node) -> None:
        """Acrescenta os itens que faltam (por ``name``/``id`` ou igualdade)."""
        known = {identity(item): item for item in target.items}
        new_entries: list[tuple[str, str]] = []
        for source_item in source.items:
            key = identity(source_item)
            if key not in known:
                indent = line_indent(self.source_text, source_item.start)
                new_entries.append((source_item.text, indent))
                continue
            if source_item.kind == "object" and known[key].kind == "object":
                self.merge_object(source_item, known[key])
        self.append(target, new_entries, key_style=False)

    def merge_value(self, source: Node, target: Node) -> None:
        """Mescla dois valores do mesmo caminho; escalares diferentes ficam como estão."""
        if source.kind == "object" and target.kind == "object":
            self.merge_object(source, target)
        elif source.kind == "array" and target.kind == "array":
            self.merge_array(source, target)
        elif plain(source) != plain(target):
            self.kept += 1

    def result(self) -> str:
        """O texto do destino com todas as inserções aplicadas."""
        text = self.target_text
        for position, insertion in sorted(self.insertions, reverse=True):
            text = text[:position] + insertion + text[position:]
        return text


def merge_json(source_text: str, target_text: str) -> tuple[str, int, int]:
    """Mescla ``source_text`` em ``target_text``; devolve (texto, acrescentados, mantidos).

    Raises:
        JsoncError: se algum dos textos não for um objeto JSON válido.
    """
    source = Parser(source_text).parse()
    target = Parser(target_text).parse()
    if source.kind != "object" or target.kind != "object":
        raise JsoncError(ERROR_ROOT_NOT_OBJECT)
    merger = Merger(source_text, target_text)
    merger.merge_object(source, target)
    return merger.result(), merger.added, merger.kept


def validate(text: str) -> None:
    """Confere que o resultado continua sendo JSON (com comentários) válido."""
    json.dumps(plain(Parser(text).parse()))


def parse_arguments(arguments: list[str]) -> tuple[bool, Path | None, list[str]]:
    """Separa ``--dry-run``, ``--output ARQUIVO`` e os caminhos."""
    dry_run = "--dry-run" in arguments
    output_path = None
    positional: list[str] = []
    skip_next = False
    for index, argument in enumerate(arguments):
        if skip_next:
            skip_next = False
        elif argument == "--output" and index + 1 < len(arguments):
            output_path = Path(arguments[index + 1])
            skip_next = True
        elif not argument.startswith("--"):
            positional.append(argument)
    return dry_run, output_path, positional


def read_text_keeping_newlines(path: Path) -> str:
    """Lê o arquivo sem converter CRLF em LF (``read_text`` converteria)."""
    with path.open(encoding="utf-8", newline="") as opened_file:
        return opened_file.read()


def merge_files(source_path: Path, target_path: Path) -> tuple[str, int, int]:
    """Lê os dois arquivos e devolve (texto mesclado, acrescentados, mantidos), já validado."""
    merged, added, kept = merge_json(
        read_text_keeping_newlines(source_path),
        read_text_keeping_newlines(target_path),
    )
    validate(merged)
    return merged, added, kept


def main(arguments: list[str]) -> int:
    """Ponto de entrada; devolve o código de saída."""
    dry_run, output_path, positional = parse_arguments(arguments)
    if len(positional) != EXPECTED_ARGUMENT_COUNT:
        print(f"error {USAGE}")
        return 1
    source_path, target_path = Path(positional[0]), Path(positional[1])
    try:
        merged, added, kept = merge_files(source_path, target_path)
    except (OSError, UnicodeDecodeError, JsoncError, json.JSONDecodeError) as error:
        print(f"error {error}")
        return 1
    if added and not dry_run:
        # Com --output o destino original não é tocado (usado quando o merge roda em Docker
        # com a raiz montada somente leitura; quem chamou copia o resultado depois).
        (output_path or target_path).write_text(merged, encoding="utf-8", newline="")
    print(f"merged {added} kept {kept}" if added else f"unchanged kept {kept}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
