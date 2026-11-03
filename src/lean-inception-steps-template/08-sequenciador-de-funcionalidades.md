# Atividade 8: Sequenciador de funcionalidades

Antes de começar, leia as [instruções gerais](shared/instrucoes-gerais.md).

## Quem é você

Leia a sua personalidade em `{{CAMINHO_PERSONALIDADE}}` e responda sempre dentro dela.

## Entrada

Leia as jornadas em `{{CAMINHO_RESULTADO_JORNADAS}}` e as funcionalidades associadas a elas, com cores e marcações, em `{{CAMINHO_RESULTADO_FUNCIONALIDADES_NAS_JORNADAS}}`.

## Objetivo da atividade

Definir a ordem em que as funcionalidades serão entregues, identificar o MVP e os seus incrementos e estimar esforço, tempo e custo. O MVP é a combinação mínima de funcionalidades que podem ser disponibilizadas para validar um pequeno conjunto de hipóteses sobre o negócio.

A atividade tem duas partes: construir o sequenciador e calcular o esforço, o tempo e o custo.

## Como executar

### Parte 1: construir o sequenciador

O sequenciador é uma sequência de ondas numeradas (1, 2, 3 e assim por diante), aproximadamente do mesmo tamanho. Na oficina, é um flip chart com linhas numeradas, em que a altura de uma linha comporta um cartão e a largura comporta três cartões. O objetivo é fazer o que é mais impactante o mais cedo possível, nas primeiras ondas.

1. Comece pelo ponto de partida: a primeira funcionalidade da jornada mais prioritária.
2. Escolha a próxima funcionalidade e decida, respeitando as regras abaixo, se ela entra na onda `n` ou na onda `n+1`.
3. Se ficar em dúvida entre duas funcionalidades que respeitam as regras, responda: "qual dessas duas é mais prioritária para o MVP?". Não pergunte se uma funcionalidade é importante, porque a resposta é sempre "sim".
4. Use as marcações das atividades anteriores para decidir: valor de negócio, valor de UX, esforço e nível de confiança (a cor).
5. Quando a combinação de funcionalidades atingir uma versão mínima que pode ser disponibilizada para validar uma hipótese do negócio, nomeie-a MVP. Os incrementos seguintes podem ser chamados de MVP 2 e assim por diante.

As seis regras do sequenciador:

| Regra | O que diz | Para que serve |
|---|---|---|
| 1 | Uma onda tem, no máximo, três cartões | Limita o trabalho em paralelo e evita itens parcialmente prontos |
| 2 | Uma onda não tem mais de um cartão vermelho | Evita um período com muita incerteza |
| 3 | Uma onda não tem três cartões só amarelos ou vermelhos | Evita um período com muita incerteza |
| 4 | A soma do esforço não passa de cinco "E" | Evita um período com esforço demais |
| 5 | A soma do valor não é menor que quatro "$" e quatro corações | Garante entrega constante de valor ao negócio e aos usuários |
| 6 | Se um cartão depende de outro, o outro está em uma onda anterior | Evita problemas de dependência |

| Onda | Funcionalidades | Cores | Esforço (soma de E) | Valor de negócio (soma de $) | Valor de UX (soma de corações) |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |

### Parte 2: esforço, tempo e custo

As ondas têm tamanho parecido, então basta estimar uma amostra de duas ou três ondas e usar a média para o sequenciador inteiro. Isso responde à pergunta "quando estará pronto?". Escolha ondas de amostra que tenham uma boa mistura de níveis de confiança (cores) e uma boa variação na soma de esforço.

**Passo 1: detalhar a amostra em tarefas**

1. Selecione duas ou três ondas.
2. Para cada funcionalidade dessas ondas, descreva os pedaços menores dela, que aqui são chamados de tarefas.
3. Marque cada tarefa com o identificador da funcionalidade (F1, F2 e assim por diante).
4. Seja específico, mas não tente documentar as tarefas perfeitamente nesta fase.

**Passo 2: dimensionar as tarefas**

1. Compare as tarefas duas a duas: como esta tarefa se compara, em esforço, a esta outra? Ambas P? Uma P e a outra M? G?
2. Dê a cada tarefa um tamanho de camiseta: P (pequena), M (média) ou G (grande). Se necessário, crie XP ou XG, para extra-pequena ou extragrande.
3. Defina os limites entre os tamanhos e reposicione as tarefas para deixar os tamanhos claros.

**Passo 3: entender tempo e custo**

1. Para cada tamanho, estime quanto tempo uma dupla de desenvolvedores leva para completar uma tarefa. Considere uma dupla em que um sabe mais do negócio e o outro menos, um é mais sênior e o outro mais júnior, um tem mais experiência na tecnologia e o outro menos.
2. Estime o tempo de duas ou três tarefas do mesmo tamanho e faça a média.
3. Repita para os outros tamanhos.
4. Converta o tempo em custo só se a sua personalidade ou a descrição do produto trouxerem o custo da equipe. Se não trouxerem, diga que esse dado falta.

**Passo 4: tirar a média**

1. Some o tempo das tarefas de cada funcionalidade e depois o das funcionalidades de cada onda de amostra.
2. Calcule a média por onda.
3. Projete a média para o sequenciador inteiro e para o MVP, e responda: "quando estará pronto?".

| Tarefa | Funcionalidade | Tamanho (P, M, G) | Tempo estimado |
|---|---|---|---|
| | | | |

## Resultado esperado

- O sequenciador com as ondas, respeitando as seis regras, e o MVP e os incrementos identificados.
- As tarefas da amostra com tamanho e tempo, a média por onda e a projeção do tempo para o MVP e para o sequenciador inteiro.

## Exemplo

Exemplo do livro de Paulo Caroli, de outro produto (um aplicativo para marcar partidas de futebol). Use-o só para ver o formato e o nível de detalhe. Não copie o conteúdo e não presuma nada além do que o seu produto e a sua personalidade trazem.

Sequenciador do exemplo, com os MVPs identificados:

| Funcionalidade | Onda | MVP |
|---|---|---|
| Cadastro da partida | 1 | 1 |
| Cadastro do peladeiro | 1 | 1 |
| Consulta de partidas sem geolocalização | 1 | 1 |
| Confirmação de presença | 2 | 2 |
| Detalhamento da partida (local, horário e data) | 2 | 2 |
| Cancelar presença | 2 | 2 |
| Cancelar partida | 3 | 3 |
| Módulo de notificação | 3 | 3 |
| Notificação de partida confirmada | 4 | 3 |
| Notificação de partida cancelada | 4 | 3 |
| Detalhes financeiros da partida | 4 | 4 |
| Convidar amigos para partida | 5 | 4 |
| Ranking dos jogadores (visualização) | 5 | 4 |

Exemplo de estimativa por amostragem, de outro time: cada tarefa foi estimada, em dias, para uma dupla de desenvolvedores, com 1/4 de dia para tarefas pequenas, meio dia para médias, dois dias para grandes e cinco dias para extragrandes. A soma por onda foi de doze dias, onze dias e meio e nove dias para as ondas 2, 3 e 4, e a média usada foi de dez dias para uma dupla por onda.

## Formato da saída

Grave em `{{CAMINHO_SAIDA}}` um arquivo com as seções `## Sequenciador` (a tabela de ondas e uma frase por onda dizendo como as regras foram respeitadas), `## MVP e incrementos`, `## Tarefas da amostra` (a tabela de tarefas) e `## Esforço, tempo e custo` (a média por onda e a projeção).

## Limites

- Respeite as seis regras em cada onda e diga se alguma não pôde ser respeitada.
- Use só os tamanhos P, M e G, e XP ou XG se for realmente necessário.
- Não invente o custo da equipe: se faltar, diga que falta.

## Referências (para consulta do autor)

- [Sequenciador de features](https://caroli.org/sequenciador-de-features/)
- [Exemplo de Lean Inception: Easy-bola](https://caroli.org/easy-bola/)

Atenção: a página do blog descreve as regras da onda de forma um pouco diferente do livro (por exemplo, sem a regra das dependências e com um mínimo de duas funcionalidades por onda). Este prompt segue o livro.
