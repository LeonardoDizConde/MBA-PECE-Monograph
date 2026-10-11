# Arquitetura: princípios (SOLID, DRY e Clean Architecture)

Os princípios por trás da organização do repositório, os trade-offs e como decidir uma mudança nova. A árvore de pastas está em [estrutura](03-structure.md). Voltar ao
[índice](README.md). Para criar componente, template ou comando: [arquitetura e extensão](15-architecture-and-extending.md).

## 1. Princípios aplicados

### SOLID

| Princípio | No repositório | Como se verifica |
| --- | --- | --- |
| **S** Responsabilidade única | um componente por arquivo; um módulo por caso de uso nas ferramentas | revisão |
| **O** Aberto para extensão | uma instituição nova é uma pasta em `thesis-toolkit/templates/`; `thesis/main.tex` e `abnt/generic` não mudam | `test_template_mains.py` |
| **L** Substituição de Liskov | todo template troca o `abnt/generic` sem quebrar o `thesis/main.tex`; o contrato são os ganchos e os testes do PDF | o PDF do template do `main.tex` é compilado e validado; os testes estáticos conferem os demais |
| **I** Segregação de interfaces | um template implementa só os ganchos de que precisa | os ganchos têm padrão em `thesis-toolkit/latex/template.tex` |
| **D** Inversão de dependência | o `thesis/main.tex` depende de ganchos (`\templatecover`), não de templates; os casos de uso dependem de `run_tool`, não de `docker` | `ports/runner.py` |

### DRY

| Fato | Fonte única | Como se verifica |
| --- | --- | --- |
| Imagens e versões das ferramentas | `thesis-toolkit/tools/scripts/tools.env` | `make thesis:check:versions` |
| Metadados de template | `thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/meta/template.meta` | `make thesis:template` e os testes do PDF o leem |
| Textos de ajuda por idioma | `thesis-toolkit/tools/scripts/help/<idioma>.txt` | `make thesis:help:pt/en/es` |
| Regras da ABNT nos testes | as docstrings dos testes; a tabela do guia 16 é **gerada** | `make thesis:docs:rules` e `test_rules_table.py` |
| [Python](https://www.python.org/) x shell | duas implementações, **provadas equivalentes** | `test_parity.py`: mesmos comandos, mesmas opções por ferramenta e o mesmo `env.tex` byte a byte |

### Clean Architecture, traduzida

| Camada | Termo acadêmico | Onde está |
| --- | --- | --- |
| **Entidades** | o trabalho e suas partes, a norma | `thesis-toolkit/latex/`, `thesis-toolkit/templates/` (LaTeX) e as regras nos testes |
| **Casos de uso** | o que o autor faz: compilar, conferir, testar, trocar de template, restaurar | `thesis-toolkit/tools/scripts/python/devtools/use_cases/` e `thesis-toolkit/tools/scripts/shell/lib/use_cases/` |
| **Portas** | o contrato para rodar uma ferramenta | `ports/runner.py` (`run_tool`) |
| **Adaptadores** | como se aciona e onde roda | `adapters/`: `cli`, `menu`, `docker`, `native`, `bpmn_render` |
| **Frameworks e drivers** | o que está por baixo | [TeX Live](https://www.tug.org/texlive/), [Ghostscript](https://www.ghostscript.com/), [Docker](https://www.docker.com/), [pytest](https://docs.pytest.org/), [PyMuPDF](https://pymupdf.readthedocs.io/) |

A regra de dependência: **o de dentro não conhece o de fora**. Os casos de uso não sabem se o
TeX roda em Docker ou no computador, nem se quem chamou foi o `make`, o IDE ou o Compose.

## 2. Trade-offs

| Ganho | Custo |
| --- | --- |
| Componentes agrupados por assunto em `latex/components/` | caminhos do LaTeX mais longos no `thesis/main.tex` e nos exemplos |
| Template novo é uma pasta | cada template repete o `thesis/main.tex` (um teste impede que ele se afaste do original) |
| Toolkit separado do trabalho (`thesis/`) | é preciso rodar o `setup-root` uma vez para instalar os arquivos da raiz |
| Responsabilidades claras (S e D) | cerimônia: com pouco código, camadas demais pesam |

## 3. Como decidir uma mudança nova

Faça três perguntas, nesta ordem:

1. **A norma ou a instituição manda?** Se for da instituição, vai no template dela
   (`thesis-toolkit/templates/<instituição>/[<sub>/]<curso>/`). Se for da ABNT, vai no `abnt/generic`.
2. **Mais de uma instituição precisa?** Suba para o `abnt/generic` ou para `latex/components/`.
3. **Há um teste que prove?** Sem teste de conformidade, a regra é opinião.
