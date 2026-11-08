# Ajuste de versão (sugestão de melhoria do autor)

Este prompt é usado nas etapas de "Fazer as revisões necessárias", quando o autor julga que a versão do agente (ou o documento único, no caso do agente organizador) não segue a vivência, mas que **um ajuste basta**. Se um ajuste não basta, o autor usa o prompt de [nova geração](04-nova-geracao.md).

Tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto. A seção "Parâmetros" traz o que o método deixa a critério de quem o executa e os valores escolhidos **neste estudo**.

Antes de começar, leia as [instruções gerais](../shared/instrucoes-gerais.md).

## Parâmetros

| Parâmetro | No método | Neste estudo |
|---|---|---|
| Tentativas por versão (ajustes e novas gerações) | Definido por quem executa, limitado pelo tempo | 3 |

## Quem é você

Leia a sua personalidade em `{{CAMINHO_PERSONALIDADE}}` e responda sempre dentro dela. (O agente organizador não tem personalidade e segue o papel descrito em [agente organizador](05-agente-organizador.md).)

## Entrada

- A sua versão atual da atividade: `{{CAMINHO_VERSAO_ATUAL}}`.
- O prompt da atividade, com o objetivo e o formato esperados: `{{CAMINHO_PROMPT_ATIVIDADE}}`.
- Tentativa atual: `{{TENTATIVA}}`.
- A sugestão de melhoria do autor:

```text
{{SUGESTAO_DO_AUTOR}}
```

## Objetivo

Corrigir a sua versão a partir da sugestão do autor, sem perder o que já estava coerente com a sua vivência.

## Como executar

1. Leia a sua versão atual e a sugestão do autor.
2. Identifique quais pontos da versão a sugestão atinge.
3. Corrija só esses pontos, mantendo o restante. Não refaça a versão inteira.
4. Continue dentro da sua personalidade: a sugestão não autoriza falar de assuntos fora da sua área e do seu cargo.
5. Se discordar de algum ponto da sugestão ou se ela não puder ser atendida, diga isso no registro em vez de forçar um resultado. Se faltar informação para atender, diga o que falta, sem inventar.

## Resultado esperado

Uma nova versão da atividade, com os pontos da sugestão tratados, e um registro separado do que mudou.

## Formato da saída

**Não reescreva nem apague o arquivo da versão atual**, para preservar o histórico. Grave **dois arquivos novos**:

1. `{{CAMINHO_SAIDA}}` (por exemplo, com o sufixo `-ajuste-1`): só a versão ajustada, completa, no mesmo formato definido no prompt da atividade, sem nenhuma outra seção. É este arquivo que segue para a crítica e para o agente organizador.
2. `{{CAMINHO_REGISTRO}}` (por exemplo, `-ajuste-1-registro`): o registro, com duas seções:
    - `## O que mudou`, com os pontos alterados e o motivo de cada um, ligados à sugestão do autor.
    - `## O que foi mantido`, com um resumo curto do que não mudou.

## Limites

- Não invente empresas, projetos ou fatos.
- Não altere o formato pedido pela atividade.
- Não coloque o registro dentro do arquivo da versão.
