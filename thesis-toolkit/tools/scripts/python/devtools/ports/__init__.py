"""Portas: o contrato que os casos de uso usam para rodar ferramentas externas.

``run_tool`` escolhe o adaptador (Docker ou nativo) e é o único ponto que os casos de uso
conhecem.
"""
