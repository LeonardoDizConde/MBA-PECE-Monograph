#!/usr/bin/env python3
"""Ponto de entrada das ferramentas de desenvolvimento do repositório.

Uso: ``python thesis-toolkit/tools/scripts/python/dev.py <comando>`` (``--help`` lista os
comandos). O
Makefile
só chama este arquivo. A lógica está no pacote
``thesis-toolkit/tools/scripts/python/devtools/`` (casos
de uso,
portas e adaptadores; veja o ``__init__.py`` dele).

Esta é a implementação em Python. Há um equivalente em shell
(``thesis-toolkit/tools/scripts/shell``),
com os
mesmos comandos, para quem não quer instalar o Python; quem roda escolhe qual usar. Requisitos no
computador: Python 3.9 ou mais novo e Docker. Todo o LaTeX roda dentro de um container
do TeX Live; nada de LaTeX precisa ser instalado.
"""

from __future__ import annotations

import sys

from devtools.adapters.cli import main


if __name__ == "__main__":
    sys.exit(main())
