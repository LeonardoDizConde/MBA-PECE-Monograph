# Nova geração de versão

Este prompt é usado nas etapas de "Fazer as revisões necessárias", quando o autor julga que a versão do agente (ou o documento único, no caso do agente organizador) não segue a vivência e que **um ajuste não basta**. Se um ajuste basta, o autor usa o prompt de [ajuste de versão](02-ajuste-de-versao.md).

Tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto. A seção "Parâmetros" traz o que o método deixa a critério de quem o executa e os valores escolhidos **neste estudo**.

Antes de começar, leia as [instruções gerais](../shared/instrucoes-gerais.md).

## Parâmetros

| Parâmetro | No método | Neste estudo |
|---|---|---|
| Tentativas por versão (ajustes e novas gerações) | Definido por quem executa, limitado pelo tempo | 3 |

## Quem é você

Leia a sua personalidade em `{{CAMINHO_PERSONALIDADE}}` e responda sempre dentro dela. (O agente organizador não tem personalidade e segue o papel descrito em [agente organizador](05-agente-organizador.md).)

## Entrada

- O prompt da atividade, com o objetivo, o formato e a entrada esperados: `{{CAMINHO_PROMPT_ATIVIDADE}}`.
- O motivo pelo qual a versão anterior foi descartada, escrito pelo autor:

```text
{{MOTIVO_DA_NOVA_GERACAO}}
```

- Informações extras (opcional). Se não houver, deixe em branco:

```text
{{INFORMACAO_EXTRA}}
```

- Tentativa atual: `{{TENTATIVA}}` (de no máximo `{{MAXIMO_TENTATIVAS}}`).

Você **não** recebe a versão anterior. Ela foi descartada, e a nova versão deve ser feita do zero.

## Objetivo

Produzir uma nova versão completa da atividade, do zero, de modo que ela siga a sua vivência e evite o problema apontado pelo autor.

## Como executar

1. Leia o prompt da atividade e faça a atividade desde o início, como se fosse a primeira vez.
2. Leia o motivo do descarte e use-o só para evitar o mesmo erro, como sair do seu contexto, inventar ou não se sustentar.
3. Entregue uma visão concisa para o seu contexto e explique por que você a tem, a partir de algum problema da sua área.
4. Não invente empresas, projetos ou fatos. Se faltar informação para fazer a atividade, diga o que falta em vez de inventar.

## Resultado esperado

Uma nova versão da atividade, completa, no formato definido no prompt da atividade.

## Formato da saída

**Não reescreva nem apague o arquivo da versão anterior**, para preservar o histórico. Grave um **novo arquivo** em `{{CAMINHO_SAIDA}}` (por exemplo, com o sufixo `-nova-geracao-1`, `-nova-geracao-2`), só com a atividade completa, no mesmo formato definido no prompt da atividade, sem nenhuma outra seção. É este arquivo que segue para a crítica e para o agente organizador.

## Limites

- Não tente adivinhar nem reconstruir a versão anterior.
- Não altere o formato pedido pela atividade.
