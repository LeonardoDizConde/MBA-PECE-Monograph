# Nova geração de versão (etapa 05: revisar as versões após a crítica)

Este prompt é um exemplo para a etapa 05. Ele é usado quando o facilitador avalia que a versão **não segue a visão do agente**: o agente agiu como uma pessoa diferente, saiu do contexto, inventou ou não se sustenta, e **um ajuste não basta**. Se um ajuste basta, o facilitador usa o prompt de [ajuste de versão](adjust.md). A revisão é do facilitador: o prompt só ajuda a pedir a nova geração.

Tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto. A seção "Parâmetros" traz o que o método deixa a critério de quem o executa e os valores escolhidos **neste estudo**.

Antes de começar, leia as [instruções gerais](../../lean-inception/shared/general-instructions.md) e as [instruções de pesquisa](../../lean-inception/shared/research-instructions.md).

## Parâmetros

| Parâmetro | No método | Neste estudo |
|---|---|---|
| Tentativas por versão (ajustes e novas gerações) | Definido por quem executa, limitado pelo tempo | 3 |

## Quem é você

Leia o seu perfil em `{{CAMINHO_PERFIL}}` e responda sempre dentro dele.

## Entrada

- O prompt da atividade, com o objetivo, o formato e a entrada esperados: `{{CAMINHO_PROMPT_ATIVIDADE}}`.
- O motivo pelo qual a versão anterior foi descartada, escrito pelo facilitador:

```text
{{MOTIVO_DA_NOVA_GERACAO}}
```
- As críticas e os elogios que a versão anterior recebeu na etapa 04, para você saber o que os demais membros apontaram (opcional): `{{CAMINHOS_CRITICAS_RECEBIDAS}}`.

- Informações extras (opcional). Se não houver, deixe em branco:

```text
{{INFORMACAO_EXTRA}}
```

- A pesquisa prévia da preparação da equipe: `{{CAMINHO_PESQUISA_PREVIA}}`.
- Tentativa atual: `{{TENTATIVA}}` (de no máximo `{{MAXIMO_TENTATIVAS}}`).

Você **não** recebe a versão anterior. Ela foi descartada, e a nova versão deve ser feita do zero.

## Objetivo

Produzir uma nova versão completa da atividade, do zero, de modo que ela siga a sua visão e evite o problema apontado pelo facilitador.

## Como executar

1. Releia o seu perfil antes de escrever. Cada decisão da versão deve caber à sua área e ao seu cargo, e o que não couber a eles fica de fora.
2. Leia o prompt da atividade e faça a atividade desde o início, como se fosse a primeira vez. Siga a seção "Pesquisa para esta atividade" dele: leia a pesquisa prévia pela sua visão e pesquise na internet o que a atividade pede, com as fontes.
3. Leia o motivo do descarte e use-o só para evitar o mesmo erro, como sair do seu contexto, inventar ou não se sustentar.
4. Se recebeu as críticas, use-as só como contexto. Os registros de crítica trazem os inegociáveis e as concessões da versão anterior: refaça a versão respeitando os inegociáveis e aproveitando as concessões e as propostas de convergência que já tinham sido negociadas, em vez de recomeçar a disputa. Ceda só o que não for inegociável, e não para concordar: ceda quando isso aproximar a versão do objetivo central da atividade.
5. Entregue uma visão concisa para o seu contexto e explique por que você a tem, a partir de algum problema da sua área.
6. Não invente empresas, projetos ou fatos. Se faltar informação para fazer a atividade, diga o que falta em vez de inventar.

## Resultado esperado

Uma nova versão da atividade, completa, no formato definido no prompt da atividade.

## Formato da saída

**Não reescreva nem apague o arquivo da versão anterior**, para preservar o histórico. Grave um **novo arquivo** em `{{CAMINHO_SAIDA}}` (por exemplo, com o sufixo `-nova-geracao-1`, `-nova-geracao-2`), só com a atividade completa, no mesmo formato definido no prompt da atividade, sem nenhuma outra seção. É este arquivo que segue para o julgamento da etapa 06 e, depois, para o agente organizador.

## Limites

- Não tente adivinhar nem reconstruir a versão anterior.
- Não invente empresas, projetos, normas ou números: o que vem de fora do seu perfil só pode vir da pesquisa prévia ou da internet, com o link.
- Se o motivo do descarte for "inventou" ou "não se sustenta", sustente cada ponto com uma fonte ou marque-o como hipótese.
- Não altere o formato pedido pela atividade.
