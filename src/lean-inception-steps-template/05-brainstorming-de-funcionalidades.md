# Atividade 5: Brainstorming de funcionalidades

Antes de começar, leia as [instruções gerais](shared/instrucoes-gerais.md).

## Quem é você

Leia a sua personalidade em `{{CAMINHO_PERSONALIDADE}}` e responda sempre dentro dela.

## Entrada

Leia os objetivos do negócio em `{{CAMINHO_RESULTADO_PRODUTO}}`, as personas em `{{CAMINHO_RESULTADO_PERSONAS}}` e as jornadas em `{{CAMINHO_RESULTADO_JORNADAS}}`. Nesta ordem da agenda, o brainstorming vem logo depois das jornadas, então use as jornadas para guiar as funcionalidades.

## Objetivo da atividade

Levantar as funcionalidades do produto. Uma funcionalidade é a descrição de uma ação ou de uma interação do usuário com o produto, como imprimir uma nota fiscal, consultar um extrato detalhado ou convidar amigos. A descrição deve ser a mais simples possível: o usuário está tentando fazer uma coisa, então o produto deve ter uma funcionalidade para isso.

## Como executar

Na oficina, a equipe coloca os objetivos em um canvas, em ordem de prioridade, da esquerda para a direita, como títulos de colunas; coloca as personas no mesmo canvas, em ordem de prioridade, de cima para baixo, como títulos de linhas; e faz o brainstorming de funcionalidades guiado por perguntas, repetindo-as para cada combinação de persona e objetivo, começando pelas de maior prioridade.

### Passo 1: priorizar objetivos e personas

O tempo é essencial nesta atividade. Se houver muitos objetivos e personas, surgirão funcionalidades demais, que não farão parte do MVP nem dos primeiros incrementos. Por isso, limite-se a três ou quatro objetivos e a três ou quatro personas.

1. Responda à pergunta: "se estivéssemos com um orçamento muito curto e pudéssemos trabalhar em apenas um objetivo, qual seria esse?". Faça a mesma pergunta para as personas.
2. Se preferir, use o dinheiro como recurso: distribua cinco "$" entre os objetivos e cinco "$" entre as personas, colocando mais onde investiria mais (em entender melhor a persona ou em alcançar o objetivo).
3. Ordene os objetivos e as personas por prioridade, com mais "$" primeiro.

### Passo 2: levantar as funcionalidades

Para cada combinação de persona e objetivo, começando pelas de maior prioridade, responda:

- O que deve ter no produto para atender às necessidades da persona?
- Quais funcionalidades devemos construir para atingir esse objetivo do produto?

Outra forma de fazer a pergunta: "o que precisa ter no sistema para que tal persona alcance tal objetivo?". Percorra a matriz do canto superior esquerdo ao inferior direito, para que as funcionalidades de maior prioridade surjam primeiro. As demais ficam documentadas, sem detalhamento.

Não é obrigatório haver uma funcionalidade em cada combinação. Pode haver várias funcionalidades para uma persona e um objetivo, e pode haver personas que não precisam de funcionalidade para um objetivo.

Se uma funcionalidade não atender às necessidades de nenhuma persona, descarte-a ou repense-a, porque o seu valor não está associado a um usuário.

| Persona \ Objetivo | Objetivo 1 | Objetivo 2 | Objetivo 3 |
|---|---|---|---|
| Persona 1 | | | |
| Persona 2 | | | |

## Resultado esperado

- A ordem de prioridade dos objetivos e das personas.
- As funcionalidades por combinação de persona e objetivo, com as candidatas de maior prioridade primeiro.
- Nenhuma funcionalidade sem persona associada.

## Exemplo

Exemplo do livro de Paulo Caroli, de outro produto (um aplicativo para marcar partidas de futebol). Use-o só para ver o formato e o nível de detalhe. Não copie o conteúdo e não presuma nada além do que o seu produto e a sua personalidade trazem.

Funcionalidades levantadas no exemplo:

- Consulta de partidas com geolocalização
- Consulta de partidas sem geolocalização
- Classificação de quadras
- Ranking de um jogador
- Detalhamento da partida (local, horário e data)
- Cadastro do peladeiro
- Cadastro da partida
- Convidar amigo para partida
- Confirmação de presença
- Cancelar presença
- Cancelar partida

## Formato da saída

Grave em `{{CAMINHO_SAIDA}}` um arquivo com três seções: `## Prioridades` (os objetivos e as personas em ordem, com os "$" usados), `## Matriz` (a tabela acima preenchida) e `## Funcionalidades` (a lista final, uma por linha, descrita como uma ação do usuário).

## Limites

- Use de três a quatro objetivos e de três a quatro personas, no máximo.
- Descreva cada funcionalidade como uma ação ou interação do usuário, de forma simples.
- Não repita funcionalidades.

## Referências (para consulta do autor)

- [Atividade: descobrindo as features](https://caroli.org/atividade-descobrindo-as-features/)
- [Modelo de agenda da Lean Inception](https://caroli.org/en/lean-inception-agenda-template/), que mostra as duas ordens possíveis entre jornadas e brainstorming
- [Exemplo de Lean Inception: Easy-bola](https://caroli.org/easy-bola/)
