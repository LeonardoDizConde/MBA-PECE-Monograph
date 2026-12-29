# Atividade 6: Revisão técnica, de negócio e de UX

Antes de começar, leia as [instruções gerais](shared/general-instructions.md).

## Quem é você

Leia o seu perfil em `{{CAMINHO_PERFIL}}` e responda sempre dentro dele.

## Entrada

Leia as funcionalidades em `{{CAMINHO_RESULTADO_FUNCIONALIDADES}}` e a pesquisa prévia da preparação da equipe em `{{CAMINHO_PESQUISA_PREVIA}}`.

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

## Pesquisa para esta atividade

Siga as [instruções de pesquisa](shared/research-instructions.md). Esta é a atividade em que a pesquisa mais muda a resposta, porque a confiança de um membro depende do que ele sabe. Uma funcionalidade que parecia vermelha por falta de conhecimento pode virar amarela ou verde depois de uma boa fonte, e o contrário também.

- **Da pesquisa prévia:** os casos mostram o que já foi construído e com que resultado, os pontos legais mostram o que é obrigatório e o que pode barrar a funcionalidade, e os artigos mostram riscos e boas práticas. Leia pela sua visão: o técnico avalia a confiança técnica e o esforço, o negócio avalia o valor e a confiança sobre o que o negócio e os usuários querem, o usuário avalia a aprovação (os corações) e a confiança sobre o que eles querem.
- **Na internet:** para a **confiança técnica e o esforço**, padrões, bibliotecas, maturidade da tecnologia e implementações parecidas; para o **valor de negócio**, evidências de adoção, de ganho ou de custo em casos parecidos; para o **valor de UX**, estudos de usabilidade e relatos de usuários; para o **risco**, exigências legais e de segurança que a funcionalidade traz.
- **Como usar:** a fonte sustenta uma cor ou uma marcação, e o link vai nas anotações da funcionalidade. Se a fonte mostrar que ninguém consegue fazer isso hoje, ou que é proibido, isso baixa a confiança. Se você não encontrou nada, a confiança continua sendo a que você tem, e a anotação diz "não encontrei fonte". Não suba uma cor ou uma marcação só porque um produto de referência tem a funcionalidade: ter não é o mesmo que ter funcionado.

## Resultado esperado

Todas as funcionalidades coloridas e marcadas, cada uma com as anotações que explicam as marcações. Por exemplo, uma funcionalidade pode ter esforço médio, valor de UX alto, valor de negócio baixo e confiança alta.

## Exemplo

Exemplo do livro de Paulo Caroli, de outro produto (um aplicativo para marcar partidas de futebol). Use-o só para ver o formato e o nível de detalhe. Não copie o conteúdo e não presuma nada além do que o seu produto e o seu perfil trazem.

Algumas funcionalidades do exemplo, depois do gráfico do semáforo e da tabela:

| Funcionalidade | Cor | Esforço | Valor de negócio | Valor de UX |
|---|---|---|---|---|
| Ranking de um jogador | verde | EE | $ | 2 corações |
| Módulo de notificação | verde | EEE | $ | 2 corações |
| Cadastro da partida | vermelho | E | $$$ | 3 corações |
| Classificação de quadras | vermelho | E | $ | 3 corações |

Anotações do exemplo, escritas no verso do cartão: "usar a API do Google para geolocalização" e "assumir que só vai funcionar para celulares mais modernos".

## Formato da saída

Grave em `{{CAMINHO_SAIDA}}` um arquivo com a tabela acima preenchida e, abaixo, uma seção `## Funcionalidades de risco altíssimo` com as vermelhas com "X" e o que fazer com cada uma (dividir, esclarecer ou descartar), e termine com `## Fontes consultadas`. Na coluna "Anotações", marque com o número da fonte, entre colchetes, o que ela sustenta.

## Limites

- Use apenas as cores verde, amarelo e vermelho, e as escalas de três níveis.
- Registre a sua opinião e as suas anotações, sem inventar dados.
- Avalie só o que a sua área pode avaliar: a sua pesquisa não faz de você especialista no eixo dos outros.
- Não leve adiante a funcionalidade vermelha com "X".

## Referências (para consulta do facilitador)

- [Cartaz da revisão técnica, de negócio e de UX](https://caroli.org/wp-content/uploads/2018/10/RevTecNegUX-ImprimirA1.pdf)
- [Exemplo de Lean Inception: Easy-bola](https://caroli.org/easy-bola/)
