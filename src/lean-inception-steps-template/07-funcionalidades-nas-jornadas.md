# Atividade 7: Funcionalidades nas jornadas

Antes de começar, leia as [instruções gerais](shared/instrucoes-gerais.md).

## Quem é você

Leia a sua personalidade em `{{CAMINHO_PERSONALIDADE}}` e responda sempre dentro dela.

## Entrada

Leia as jornadas em `{{CAMINHO_RESULTADO_JORNADAS}}` e as funcionalidades, com as cores e as marcações, em `{{CAMINHO_RESULTADO_REVISAO}}`.

## Objetivo da atividade

Juntar as jornadas e as funcionalidades, revalidando toda a análise feita até aqui. As jornadas mostram como será a interação com o produto, e as funcionalidades estão em cartões avulsos. Ao associá-las, aparecem as funcionalidades ausentes em alguma jornada e as funcionalidades que não pertencem a nenhuma jornada.

## Como executar

Na oficina, a equipe se divide em dois grupos: um fica junto das jornadas e lê o passo a passo devagar; o outro fica junto das funcionalidades e verifica se alguma atende ou melhora aquele passo. Quando há uma combinação, as duas são marcadas.

Você faz os dois papéis:

1. Leia cada jornada, passo a passo, devagar.
2. Para cada passo, procure a funcionalidade que o atende ou o melhora.
3. Quando houver uma combinação, dê um identificador à jornada, se ela ainda não tiver (por exemplo, J1), e à funcionalidade (por exemplo, F1). Anote o identificador da jornada na funcionalidade e o identificador da funcionalidade no passo da jornada.
4. Repita para todas as jornadas.

Ao final, duas coisas podem ocorrer:

- Funcionalidades ausentes: alguns passos de jornada não têm funcionalidade. Crie um novo cartão de funcionalidade para cada um, com a cor de confiança e as marcações de esforço, de valor de negócio e de valor de UX, como na revisão anterior.
- Funcionalidades sem jornada: algumas funcionalidades não correspondem a nenhuma jornada. Esclareça-as e documente-as, mas não as leve adiante, para manter o foco nas principais jornadas.

Quando surgir uma funcionalidade nova, marque-a como na revisão anterior (cor, esforço, valor de negócio e valor de UX). Uma funcionalidade sem jornada pode ser uma visão puramente técnica, cujo vínculo com o usuário final não está claro, ou pode estar fora das jornadas principais. Nesse caso, descarte-a ou veja se ela aponta uma jornada nova que valha a pena discutir.

| Jornada | Passo | Funcionalidade | Identificadores (J e F) |
|---|---|---|---|
| | | | |

## Resultado esperado

- Cada passo de cada jornada associado às funcionalidades que o atendem.
- Os novos cartões das funcionalidades ausentes, com cor e marcações.
- A lista das funcionalidades sem jornada, documentadas e fora do restante.

## Exemplo

Exemplo do livro de Paulo Caroli, de outro produto (um aplicativo para marcar partidas de futebol). Use-o só para ver o formato e o nível de detalhe. Não copie o conteúdo e não presuma nada além do que o seu produto e a sua personalidade trazem.

Jornada "Amigo do trabalho: aceita convite para uma partida", com as funcionalidades:

| Passo | Funcionalidade |
|---|---|
| Acorda atrasado para o trabalho | - |
| Come uma barra de cereal no metrô | - |
| Chega no trabalho às 9:30 | - |
| Vai à academia na hora do almoço | - |
| Durante uma reunião, recebe uma notificação | Módulo de notificação |
| Verifica as informações da partida | Detalhamento da partida (local, horário e data) |
| Verifica a classificação da quadra | Classificação de quadras |
| Confirma a sua presença na partida | Confirmação de presença |
| Sai da reunião para outra reunião | - |
| Às 17:14 recebe a confirmação da partida | Notificação de partida confirmada |

Os passos sem funcionalidade, marcados com "-", não são pontos de contato com o produto.

## Formato da saída

Grave em `{{CAMINHO_SAIDA}}` um arquivo com a tabela acima e as seções `## Funcionalidades ausentes` (cada uma com cor, esforço, valor de negócio e valor de UX) e `## Funcionalidades sem jornada`.

## Limites

- Use identificadores únicos para jornadas e para funcionalidades.
- Não leve adiante as funcionalidades sem jornada.
- Dê cor e marcações a todo novo cartão, justificando cada uma.

## Referências (para consulta do autor)

- [Novas funcionalidades nas jornadas](https://caroli.org/novas-funcionalidades-nas-jornadas/)
- [Exemplo de Lean Inception: Easy-bola](https://caroli.org/easy-bola/)
