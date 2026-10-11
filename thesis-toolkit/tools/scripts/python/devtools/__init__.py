"""Ferramentas de desenvolvimento do repositório (compilar, validar e configurar).

A organização segue a Clean Architecture (thesis-toolkit/docs/guides/pt/18-architecture.md): quem
está
dentro não conhece quem está fora.

- ``settings`` e ``common``: o núcleo compartilhado (constantes, pastas, imagens Docker, chaves
  do .env, mensagem de erro e saída do programa);
- ``use_cases/``: o que o autor faz, um módulo por tarefa: ``build`` (compilar e limpar),
  ``diagrams`` (Mermaid e BPMN em PDF), ``lint`` (formatar e validar), ``environment`` (.env e
  ``thesis/.cache/env.tex``), ``templates`` (listar e ler o template), ``scaffold`` (``setup``),
  ``backups`` (``restore``), ``setup`` (shell, check, hooks), ``versions`` e ``help``;
- ``ports/``: o contrato ``run_tool`` com que os casos de uso pedem ferramentas externas;
- ``adapters/``: a borda: ``cli`` (linha de comando, chamada por
``thesis-toolkit/tools/scripts/python/dev.py``),
  ``menu`` (setas no terminal), ``docker`` e ``native`` (onde a ferramenta roda) e
  ``bpmn_render`` (desenha BPMN em Python puro).
"""
