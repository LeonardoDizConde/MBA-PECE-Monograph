# Atividade 6: Revisão técnica, de negócio e de UX

Antes de começar, leia as [instruções gerais](shared/instrucoes-gerais.md).

## Quem é você

Leia a sua personalidade em `{{CAMINHO_PERSONALIDADE}}` e responda sempre dentro dela.

## Entrada

Leia as funcionalidades em `{{CAMINHO_RESULTADO_FUNCIONALIDADES}}`.

## Objetivo da atividade

O brainstorming gerou muitas funcionalidades em pouco tempo. É preciso gastar mais tempo para detalhá-las, reavaliá-las, normalizá-las e, se possível, descartar o que não faz sentido levar adiante. Para isso, cada funcionalidade é avaliada quanto ao esforço, ao valor para o negócio, à experiência do usuário (UX) e ao nível de confiança sobre o que e como construí-la. As cores e as marcações ajudam as atividades seguintes a priorizar, estimar e planejar.

A atividade tem duas partes: o gráfico do semáforo e a tabela de esforço, negócio e UX. Cada funcionalidade passa primeiro pelo gráfico e logo em seguida pela tabela.

## Como executar

### Parte 1: funcionalidades no gráfico do semáforo

O gráfico do semáforo tem dois eixos:

- Eixo X: o nível de confiança técnico, ou seja, em como fazer.
- Eixo Y: o nível de confiança sobre o que o negócio e os usuários querem, ou seja, em o que fazer.

Na oficina, um membro lê a funcionalidade em voz alta e a posiciona no gráfico, e a equipe discute até haver consenso. Para cada funcionalidade, responda:

- Eixo X: quão confiante você está sobre como fazer essa funcionalidade? Você já fez isso antes? Sabe como fazer? "Sim" indica confiança alta; "mais ou menos", "talvez" ou "acho que sim" indicam confiança média; "não" indica confiança baixa.
- Eixo Y: quão confiante você está sobre o que o negócio e os usuários querem dessa funcionalidade? Você sabe o que querem? As respostas seguem a mesma regra.

Combine os dois níveis e atribua uma cor, como as de um semáforo: verde indica confiança alta, amarelo indica média e vermelho indica baixa. Se a funcionalidade ficar na parte inferior esquerda do gráfico, com confiança baixa nos dois eixos, marque-a com um "X" na cor vermelha.

Uma funcionalidade vermelha com "X" representa um risco altíssimo. Divida-a em pedaços menores, esclareça-a antes de seguir ou descarte-a. Só leve adiante as funcionalidades verdes, amarelas ou vermelhas sem "X".

### Parte 2: funcionalidades na tabela de esforço, negócio e UX

Para cada funcionalidade, responda às três perguntas, cada uma em uma escala de três níveis:

- Quanto trabalho (esforço) para criar essa funcionalidade? Marque E, EE ou EEE, para esforço baixo, médio ou alto.
- Quanto valor para o negócio essa funcionalidade gera? Marque $, $$ ou $$$. O livro sugere ler essa escala como valor alto, muito alto ou altíssimo, porque quase ninguém do negócio diz que uma funcionalidade tem valor baixo.
- Quanto os usuários vão gostar dessa funcionalidade? Marque 1, 2 ou 3 corações, para aprovação baixa, média ou alta.

Anote, para cada funcionalidade, o que ajudou a decidir, como dúvidas, premissas, decisões e incertezas. Essas anotações complementam a descrição da funcionalidade nas atividades seguintes.

| Funcionalidade | Confiança técnica (eixo X) | Confiança em negócio e UX (eixo Y) | Cor | Esforço (E, EE ou EEE) | Valor de negócio ($, $$ ou $$$) | Valor de UX (1 a 3 corações) | Anotações |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Resultado esperado

Todas as funcionalidades coloridas e marcadas, cada uma com as anotações que explicam as marcações. Por exemplo, uma funcionalidade pode ter esforço médio, valor de UX alto, valor de negócio baixo e confiança alta.

## Exemplo

Exemplo do livro de Paulo Caroli, de outro produto (um aplicativo para marcar partidas de futebol). Use-o só para ver o formato e o nível de detalhe. Não copie o conteúdo e não presuma nada além do que o seu produto e a sua personalidade trazem.

Algumas funcionalidades do exemplo, depois do gráfico do semáforo e da tabela:

| Funcionalidade | Cor | Esforço | Valor de negócio | Valor de UX |
|---|---|---|---|---|
| Ranking de um jogador | verde | EE | $ | 2 corações |
| Módulo de notificação | verde | EEE | $ | 2 corações |
| Cadastro da partida | vermelho | E | $$$ | 3 corações |
| Classificação de quadras | vermelho | E | $ | 3 corações |

Anotações do exemplo, escritas no verso do cartão: "usar a API do Google para geolocalização" e "assumir que só vai funcionar para celulares mais modernos".

## Formato da saída

Grave em `{{CAMINHO_SAIDA}}` um arquivo com a tabela acima preenchida e, abaixo, uma seção `## Funcionalidades de risco altíssimo` com as vermelhas com "X" e o que fazer com cada uma (dividir, esclarecer ou descartar).

## Limites

- Use apenas as cores verde, amarelo e vermelho, e as escalas de três níveis.
- Registre a sua opinião e as suas anotações, sem inventar dados.
- Não leve adiante a funcionalidade vermelha com "X".

## Referências (para consulta do autor)

- [Cartaz da revisão técnica, de negócio e de UX](https://caroli.org/wp-content/uploads/2018/10/RevTecNegUX-ImprimirA1.pdf)
- [Exemplo de Lean Inception: Easy-bola](https://caroli.org/easy-bola/)
