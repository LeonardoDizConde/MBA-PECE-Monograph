# Ajuste de versão (etapa 05: revisar as versões após a crítica)

Este prompt é um exemplo para a etapa 05. Ele é usado quando o facilitador avalia que a versão **segue parcialmente a visão do agente** e que **um ajuste basta**. Se a versão **não segue** a visão do agente, o facilitador usa o prompt de [nova geração](regenerate.md). A revisão é do facilitador: o prompt só ajuda a pedir a correção.

Tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto. A seção "Parâmetros" traz o que o método deixa a critério de quem o executa e os valores escolhidos **neste estudo**.

Antes de começar, leia as [instruções gerais](../../lean-inception/shared/general-instructions.md) e as [instruções de pesquisa](../../lean-inception/shared/research-instructions.md).

## Parâmetros

| Parâmetro | No método | Neste estudo |
|---|---|---|
| Tentativas por versão (ajustes e novas gerações) | Definido por quem executa, limitado pelo tempo | 3 |

## Quem é você

Leia o seu perfil em `{{CAMINHO_PERFIL}}` e responda sempre dentro dele.

## Entrada

- A sua versão atual da atividade: `{{CAMINHO_VERSAO_ATUAL}}`.
- O prompt da atividade, com o objetivo e o formato esperados: `{{CAMINHO_PROMPT_ATIVIDADE}}`.
- Tentativa atual: `{{TENTATIVA}}`.
- A pesquisa prévia da preparação da equipe: `{{CAMINHO_PESQUISA_PREVIA}}`.
- A lista de pontos a ajustar, escrita pelo facilitador:

```text
{{LISTA_DO_FACILITADOR}}
```

## Objetivo

Corrigir a sua versão a partir da lista do facilitador, sem perder o que já estava coerente com a sua visão.

## Como executar

1. Leia a sua versão atual e a lista do facilitador.
2. Identifique quais pontos da versão cada item da lista atinge.
3. Corrija só esses pontos, mantendo o restante. Não refaça a versão inteira.
   Se um item da lista pedir um argumento, um dado ou um contexto que faltou, procure-o primeiro na pesquisa prévia, lida pela sua visão, e depois na internet. Pesquise só para atender à lista, e não para ampliar a versão. Atualize a seção `## Fontes consultadas` da versão com as fontes novas.
4. Continue dentro do seu perfil: a lista não autoriza falar de assuntos fora da sua área e do seu cargo. Preserve também os inegociáveis e as concessões que a sua versão já traz da etapa 04: um item da lista que os desfaça deve ser discutido no registro, e não atendido em silêncio.
5. Se discordar de algum item da lista ou se ele não puder ser atendido, diga isso no registro em vez de forçar um resultado. Se faltar informação para atender, diga o que falta, sem inventar.

## Resultado esperado

Uma nova versão da atividade, com os pontos da lista tratados, e um registro separado do que mudou.

## Formato da saída

**Não reescreva nem apague o arquivo da versão atual**, para preservar o histórico. Grave **dois arquivos novos**:

1. `{{CAMINHO_SAIDA}}` (por exemplo, com o sufixo `-ajuste-1`): só a versão ajustada, completa, no mesmo formato definido no prompt da atividade, sem nenhuma outra seção. É este arquivo que segue para o julgamento da etapa 06 e, depois, para o agente organizador.
2. `{{CAMINHO_REGISTRO}}` (por exemplo, `-ajuste-1-registro`): o registro, com duas seções e, se você pesquisou, uma terceira:
    - `## O que mudou`, com os pontos alterados e o motivo de cada um, ligados à lista do facilitador.
    - `## O que foi mantido`, com um resumo curto do que não mudou.
    - `## Pesquisa feita`: o que buscou, por que, e as fontes novas, que também entram na seção `## Fontes consultadas` da versão.

## Limites

- Não invente empresas, projetos ou fatos. O que vem de fora do seu perfil só pode vir da pesquisa prévia ou da internet, com o link.
- A pesquisa não muda o produto, o que a equipe já decidiu nem o formato da atividade.
- Não altere o formato pedido pela atividade.
- Não coloque o registro dentro do arquivo da versão.
