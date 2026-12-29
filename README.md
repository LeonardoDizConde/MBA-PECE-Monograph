# Lean Inception com agentes de LLM

Repositório da monografia de MBA em Engenharia de Software (PECE, Poli-USP) que propõe um método para conduzir o *Lean Inception* com o apoio de modelos de linguagem de larga escala (LLMs). Agentes assumem o lugar dos membros ativos da oficina, e uma pessoa, o facilitador, conduz e revisa o processo.

O método foi aplicado, como prova de conceito, às quatro primeiras atividades da concepção de uma carteira virtual biométrica.

## O que há no repositório

| Caminho | Conteúdo |
|---|---|
| `thesis/` | Texto da monografia em LaTeX. O PDF é gerado em `thesis/output/`, que não vai para o git |
| `prompt-templates/lean-inception/` | *Prompts* das nove atividades da oficina |
| `prompt-templates/method-flow/` | *Prompts* das demais etapas do método (equipe, ajuste, crítica e organizador) |
| `src/.agents/` | Perfis dos quatro agentes |
| `src/00-preparation/` | Descrição do produto, preparação da equipe e pesquisa prévia |
| `src/01-product-vision/` | Atividade 1, visão do produto |
| `src/02-is-is-not-does-does-not/` | Atividade 2, o produto é, não é, faz e não faz |
| `src/03-personas/` | Atividade 3, descrição de personas |
| `src/04-user-journeys/` | Atividade 4, jornadas dos usuários |
| `src/ideas-parking-lot.md` | Estacionamento de ideias da oficina |
| `src/prompt-cost.xlsx` | Chamadas, custo, *tokens* e tempo da execução |
| `src/metrics/` | Código das métricas do capítulo 6 e os resultados em CSV |
| `thesis-toolkit/` | Ferramenta de compilação da monografia ([licença própria](thesis-toolkit/LICENSE)) |

O modelo da oficina segue o livro *Lean Inception*, de Paulo Caroli (2018). O *kick-off* e o *showcase* ficaram fora do método, e as atividades 5 a 9 têm *prompt*, mas não foram executadas.

## Como ler uma atividade

Cada pasta de atividade tem uma subpasta por agente e, na raiz, o documento único do organizador.

| Arquivo | Conteúdo | Etapa do método |
|---|---|---|
| `0A - input.md` | *Prompt* da versão inicial | 01 |
| `1 - individual.md` | Versão inicial do agente | 02 |
| `0B`, `0C` e `0D - critica.md` | *Prompts* das três rodadas de crítica | 04 |
| `2`, `3` e `4 - critica.md` | Crítica de cada rodada. A seção `## Versão remontada` é a versão que segue adiante | 04 |
| `0E-organizar.md` | *Prompt* do organizador | 07 |
| `0F-organizar-revisão.md` | *Prompt* de ajuste do documento único, quando houve | 08 |

Os arquivos com "revisão" no nome são os ajustes pedidos pelo facilitador (etapas 03, 05 e 08) e o resultado deles. Vale sempre a revisão de número mais alto. As versões descartadas depois de uma mudança no *prompt* não foram guardadas.

## Métricas

É preciso ter o [uv](https://docs.astral.sh/uv/) e o GNU Make.

```bash
make python:install        # instala as bibliotecas do pyproject.toml
make metrics:similarity    # similaridade entre as versões dos agentes
make metrics:adjustments   # motivo dos ajustes pedidos aos agentes
```

Os resultados são gravados em `src/metrics/results/`, em CSV com `;` como separador e vírgula decimal.

- A **similaridade** usa TF-IDF e similaridade do cosseno, antes e depois das rodadas de crítica. Ela compara as palavras usadas, e não o sentido do texto.
- Os **motivos dos ajustes** vêm dos itens numerados dos *prompts* de revisão. A categoria de cada item foi atribuída pelo autor, com apoio de IA, e está declarada em `src/metrics/adjustments.py`.

## Compilar a monografia

É preciso ter o GNU Make e o Docker. A compilação roda em um contêiner e dispensa instalar o LaTeX.

```bash
make thesis:check          # confere os requisitos
make thesis:build:main     # gera o PDF em thesis/output/
make thesis:help           # mostra todos os outros comandos
```

Quem já tem o TeX Live instalado pode usar `make thesis:native:build:main`.

## Publicar uma release

No GitHub, em **Actions > Release > Run workflow**, na `main`. O campo de versão é opcional: vazio, usa a próxima (a primeira é `v1.0.0`). O workflow cria a tag, compila o PDF, valida as regras da ABNT e publica a release.

## Repetir o método em outro produto

O capítulo 4 da monografia descreve o método, e [`prompt-templates/README.md`](prompt-templates/README.md) explica cada *prompt* e os campos a preencher. Em resumo:

1. **Preparar a equipe**, uma única vez. Descreva o produto, use `method-flow/00-team-preparation.md`, revise a proposta e grave um perfil por agente.
2. **Gerar as versões iniciais.** Para cada atividade, envie o *prompt* de `lean-inception/` a cada agente, em um contexto isolado.
3. **Revisar** cada versão e, se preciso, pedir um ajuste ou uma nova geração (`method-flow/03-review-initial-versions/`).
4. **Criticar, elogiar e defender** (`method-flow/04-critique-praise-defense.md`), em rodadas, com cada agente lendo as versões dos demais.
5. **Revisar e julgar** se o resultado está adequado (`method-flow/05-review-after-critique/`).
6. **Juntar em um documento único** com o agente organizador (`method-flow/07-organizer-agent.md`) e decidir os conflitos que ele apresentar.
7. **Conferir o documento único** (`method-flow/08-review-single-document/`) e usá-lo como entrada da atividade seguinte.

Neste estudo foram usados quatro agentes, três rodadas de crítica e até três ajustes ou novas gerações por revisão. Na conferência do documento único, vale verificar se algo foi perdido ou acrescentado, o que ocorreu na execução relatada no capítulo 6.
