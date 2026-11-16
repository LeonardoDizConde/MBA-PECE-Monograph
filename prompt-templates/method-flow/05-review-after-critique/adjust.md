# Ajuste de versão (etapa 05: revisar as versões após a crítica)

Este prompt é um exemplo para a etapa 05. Ele é usado quando o facilitador avalia que a versão **segue parcialmente a visão do agente** e que **um ajuste basta**. Se a versão **não segue** a visão do agente, o facilitador usa o prompt de [nova geração](regenerate.md). A revisão é do facilitador: o prompt só ajuda a pedir a correção.

Tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto. A seção "Parâmetros" traz o que o método deixa a critério de quem o executa e os valores escolhidos **neste estudo**.

Antes de começar, leia as [instruções gerais](../../lean-inception/shared/general-instructions.md).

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
4. Continue dentro do seu perfil: a lista não autoriza falar de assuntos fora da sua área e do seu cargo.
5. Se discordar de algum item da lista ou se ele não puder ser atendido, diga isso no registro em vez de forçar um resultado. Se faltar informação para atender, diga o que falta, sem inventar.

## Resultado esperado

Uma nova versão da atividade, com os pontos da lista tratados, e um registro separado do que mudou.

## Formato da saída

**Não reescreva nem apague o arquivo da versão atual**, para preservar o histórico. Grave **dois arquivos novos**:

1. `{{CAMINHO_SAIDA}}` (por exemplo, com o sufixo `-ajuste-1`): só a versão ajustada, completa, no mesmo formato definido no prompt da atividade, sem nenhuma outra seção. É este arquivo que segue para o julgamento da etapa 06 e, depois, para o agente organizador.
2. `{{CAMINHO_REGISTRO}}` (por exemplo, `-ajuste-1-registro`): o registro, com duas seções:
    - `## O que mudou`, com os pontos alterados e o motivo de cada um, ligados à lista do facilitador.
    - `## O que foi mantido`, com um resumo curto do que não mudou.

## Limites

- Não invente empresas, projetos ou fatos.
- Não altere o formato pedido pela atividade.
- Não coloque o registro dentro do arquivo da versão.
