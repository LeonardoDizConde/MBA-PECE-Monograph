# Atividade 3: Descrição de personas

Antes de começar, leia as [instruções gerais](../../../prompt-templates/lean-inception/shared/general-instructions.md).

## Quem é você

Leia o seu perfil em `src/.agents/arq-helena-vasconcelos.md` e responda sempre dentro dele.

## Entrada

Leia a visão do produto em `src/01-product-vision/product-vision.md` e o resultado da atividade anterior em `src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`, com os objetivos do negócio. Leia também a pesquisa prévia da preparação da equipe em `src/00-preparation/pesquisa-previa.md`.

## Objetivo da atividade

Identificar as personas. Para descobrir as funcionalidades de um produto, é importante ter em mente os usuários e os seus objetivos. Uma persona representa um usuário do produto ou do serviço e descreve não só o seu papel, mas também as suas necessidades específicas. Isso cria uma representação realista dos usuários e ajuda a descrever as funcionalidades do ponto de vista de quem vai interagir com o produto.

A atividade tem duas partes: o quadrante para identificar os tipos de personas e o mapa de empatia de cada persona.

## Como executar

### Parte 1: quadrantes para identificar tipos de personas

Na oficina, o time se divide em duplas ou trios, cada grupo cria uma persona com o modelo abaixo, apresenta-a a todos, e as pessoas trocam de grupo e repetem. Ao fim, há um conjunto de personas que descreve os diferentes tipos de usuários do produto. Quem conhece os objetivos do negócio e as necessidades dos usuários ajuda a criar as personas.

1. Crie uma persona usando o modelo de quadrantes.
2. Se houver mais de um tipo de usuário relevante, crie uma persona para cada um.
3. No lugar do desenho, descreva em texto a aparência e a rotina da persona.

| Quadrante | O que descrever |
|---|---|
| Apelido e desenho | Um apelido para a persona e a descrição, em texto, de como ela é |
| Perfil | Características da persona, em itens curtos |
| Comportamento | Como a persona age, em itens curtos |
| Necessidades | O que a persona precisa, em itens curtos |

### Parte 2: mapa de empatia

O mapa de empatia é um modelo visual para identificar e entender uma persona, com a persona no centro. Ele tem quatro áreas principais, que completam a frase "o que eu ___ ?", e duas áreas extras, as dores e os ganhos.

1. Escolha a persona a ser analisada.
2. Para ela, descreva cada área do mapa de empatia.
3. Repita para as próximas personas.

| Área | O que descrever |
|---|---|
| O que eu vejo | O que a persona vê |
| O que eu ouço | O que a persona ouve |
| O que eu penso | O que a persona pensa |
| O que eu falo | O que a persona fala |
| Dores | Os problemas e as frustrações |
| Ganhos | O que a persona quer conseguir |

## Resultado esperado

- Um conjunto de personas que representa os diferentes tipos de usuários.
- O mapa de empatia de cada persona.

As personas são uma construção inicial, e não definitiva. Elas devem ser baseadas no que se sabe sobre os usuários, e agora esse conhecimento inclui a pesquisa prévia e a sua pesquisa na internet (veja a seção abaixo). O que continuar sem fonte, deixe explícito que é uma hipótese e que precisa ser revisada quando houver mais conhecimento.

## Pesquisa para esta atividade

Siga as [instruções de pesquisa](../../../prompt-templates/lean-inception/shared/research-instructions.md). Aqui, a pesquisa serve para as personas representarem pessoas reais, e não só o que você imagina delas.

- **Da pesquisa prévia:** as pessoas interessadas dos casos de sucesso e a tabela de visões e competências mostram quem usa produtos como este, em que nível de maturidade e conhecimento, e o que valoriza e teme. Use-as para variar as personas por maturidade, e não só por papel. Leia pela sua visão: o usuário olha as necessidades e o contexto de vida, o negócio olha quem gera valor e quem decide, o técnico olha os recursos e os dispositivos que a persona tem.
- **Na internet:** dados públicos sobre o público do produto (pesquisas de uso de tecnologia, de acessibilidade, de adoção, estatísticas oficiais), relatos de usuários de produtos de referência e estudos sobre as dores desse público.
- **Como usar:** cada característica da persona que vier de uma fonte leva o número dela. O que for imaginado continua sendo hipótese e vai para a lista `## Hipóteses`. Não use o nome ou a história de uma pessoa real como persona, e não crie persona para um perfil que não aparece nas fontes nem nos objetivos.

## Exemplo

Exemplo do livro de Paulo Caroli, de outro produto (um aplicativo para marcar partidas de futebol). Use-o só para ver o formato e o nível de detalhe. Não copie o conteúdo e não presuma nada além do que o seu produto e o seu perfil trazem.

Persona "Joãozinho bom de bola":

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Joãozinho bom de bola |
| Perfil | 28 anos, casado, sem filhos, gerente de marketing digital, formado |
| Comportamento | amigável, competitivo, assíduo, exigente com a quadra, passa horas nas redes sociais |
| Necessidades | jogar toda semana com qualquer pessoa e local, partidas de alto nível, jogar à noite nos fins de semana |

O livro não traz um mapa de empatia preenchido. Siga o formato da tabela da parte 2 acima.

## Formato da saída

Grave em `src/03-personas/arq-helena-vasconcelos/1 - individual.md` um arquivo com uma seção `## Persona: <apelido>` para cada persona, contendo a tabela de quadrantes e a tabela do mapa de empatia, uma lista `## Hipóteses` com o que foi assumido sem dados e a seção `## Fontes consultadas`. Marque com o número da fonte, entre colchetes, cada item das tabelas que usa uma.

## Limites

- Crie só as personas que fazem sentido para o produto e para os objetivos.
- Seja conciso em cada campo, em itens curtos.
- Não invente dados de pesquisa: o que não tem fonte é uma hipótese.
- Uma persona é um tipo de usuário, e não uma pessoa real: não copie uma pessoa de um caso.

## Referências (para consulta do facilitador)

- [Atividade: identificando personas](https://caroli.org/atividade-identificando-personas/)
- [Atividade de personas: Lean Inception versus Discovery](https://caroli.org/atividade-de-personas-lean-inception-versus-discovery/)
- [Exemplo de Lean Inception: Easy-bola](https://caroli.org/easy-bola/)
