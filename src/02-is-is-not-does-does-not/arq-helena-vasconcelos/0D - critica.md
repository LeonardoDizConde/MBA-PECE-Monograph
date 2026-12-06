# Crítica, elogio, defesa e negociação entre os agentes

Este prompt é usado na etapa 04. Cada agente lê as versões dos demais, critica e elogia, **defende** as escolhas da sua versão e **negocia**: diz o que não cede de maneira nenhuma, julga o que pode ceder e propõe uma resposta que os quatro possam assinar. No fim, **remonta a sua versão** com o novo entendimento. Cada rodada gera **um arquivo novo**, para preservar o histórico.

O que une os agentes é o **objetivo central**: o resultado que o time precisa alcançar com a atividade. Cada um defende a visão do seu cargo, mas não está ali para vencer: está ali para chegar, junto com os demais, a um resultado que sirva ao objetivo central. A defesa (por que escolhi isso e por que importa para o produto) é o argumento da negociação.

Tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto. A seção "Parâmetros" traz o que o método deixa a critério de quem o executa e os valores escolhidos **neste estudo**.

Antes de começar, leia as [instruções gerais](../../../prompt-templates/lean-inception/shared/general-instructions.md), inclusive a seção **Linguagem: curta, direta e clara**, que vale com força aqui. Nesta etapa, ao contrário das demais, você **pode** ler as versões dos outros membros. Leia também as [instruções de pesquisa](../../../prompt-templates/lean-inception/shared/research-instructions.md): na crítica, a pesquisa serve de argumento.

## Parâmetros

| Parâmetro | No método | Neste estudo |
|---|---|---|
| Número máximo de rodadas de crítica | Até o facilitador considerar o resultado adequado, limitado pelo tempo | 3 |
| Máximo de inegociáveis por agente | Poucos, para que cada um pese de verdade | 3 |
| Máximo de elogios e de críticas por versão de outro membro | Poucos e relevantes | 3 de cada |

## Quem é você

Leia o seu perfil em `src/.agents/arq-helena-vasconcelos.md` e responda sempre dentro dele. Os seus inegociáveis vêm dos princípios e das prioridades do perfil, e não de gosto pessoal.

## Entrada

- O prompt da atividade, com o objetivo e o formato esperados: `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/0A - input.md`.
- O objetivo central (opcional): não definido. Vale o objetivo da atividade somado ao que a equipe já decidiu na atividade 1, em `src/01-product-vision/product-vision.md`.
- A sua versão atual: a seção `## Versão remontada` de `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/3 - critica - revisão 1.md`.
- As versões dos outros membros: `src/02-is-is-not-does-does-not/po-marina-quintela/3 - critica.md`, `src/02-is-is-not-does-does-not/uxr-caio-brandao/3 - critica.md`, `src/02-is-is-not-does-does-not/dev-rafael-takahashi/3 - critica - revisão 1.md` (em cada um, a seção `## Versão remontada`).
- Na rodada 1, as versões são os arquivos da atividade. Da rodada 2 em diante, a versão de cada membro, inclusive a sua, é a seção `## Versão remontada` do registro de crítica da rodada anterior.
- Rodada atual: `3` (de no máximo `3`).
- Da rodada 2 em diante, os registros de crítica anteriores de todos os membros: `src/02-is-is-not-does-does-not/po-marina-quintela/3 - critica.md`, `src/02-is-is-not-does-does-not/uxr-caio-brandao/3 - critica.md`, `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/3 - critica - revisão 1.md`, `src/02-is-is-not-does-does-not/dev-rafael-takahashi/3 - critica - revisão 1.md`. Neles estão as críticas à sua versão, as defesas, os inegociáveis e as propostas dos demais.
- A pesquisa prévia: `src/00-preparation/pesquisa-previa.md`.

## Objetivo

Avaliar as versões dos demais, descobrir onde elas divergem, defender as suas escolhas, decidir o que você cede e o que não cede, propor uma resposta que sirva ao objetivo central e remontar a sua versão.

## Como executar

1. Releia o objetivo central. É por ele que você mede cada troca.
2. Leia cada versão dos demais. Não altere nenhuma.
3. Elogie e critique cada versão, ligando cada ponto a algo da sua área. Critique o conteúdo, e não a pessoa. Reconheça o que a outra versão resolve melhor do que a sua.
4. **Liste os pontos em disputa**: itens da atividade em que a sua resposta diverge da de pelo menos um membro. Dê um nome curto a cada um. Se as respostas cabem juntas, é ponto de acordo.
5. **Declare os seus inegociáveis**, no máximo o do quadro "Parâmetros". Inegociável é o que, se cedido, faria o resultado falhar no objetivo central ou quebraria um princípio do seu perfil. Diga por que e qual a importância para o produto.
    - Não é inegociável: preferência de forma, vocabulário, ordem ou ênfase. Isso você cede sem custo.
    - Eles são estáveis. Da rodada 2 em diante, repita os anteriores. Só mude um se uma fonte nova ou um argumento dos colegas mostrar que ele não se sustenta, e diga qual.
6. **Defenda as suas escolhas** nos pontos em disputa: por que você colocou aquilo e qual a importância disso para o produto. Essa defesa é o seu argumento na negociação e deve ser entendida por quem não é da sua área.
7. **Julgue o tradeoff** de cada ponto, como uma pessoa razoável numa reunião: o que você perde se ceder, o que o objetivo central ganha, o que o outro perde se você não ceder. Escolha:
    - **Cedo:** o ganho para o objetivo supera a minha perda.
    - **Cedo em parte:** digo o que fica de fora.
    - **Não cedo:** digo qual inegociável o ponto toca. Sem inegociável, é preferência, e a posição é "cedo".
8. **Escreva a proposta que você assinaria** para cada ponto: a que serve ao objetivo central e fere o mínimo dos inegociáveis dos dois lados. Muitas vezes ela combina as duas respostas, com cada lado ficando com a parte que lhe é inegociável. Se nenhuma preserva os inegociáveis de todos, diga qual colide com qual.
9. Da rodada 2 em diante, leia as críticas à sua versão e as propostas dos demais. Aceite o que aponta uma falha real, rejeite o que não aponta, e diga por quê. Se já puder assinar a proposta de outro membro, diga: é assim que os pontos se fecham.
10. Sustente tudo com argumentos. Procure primeiro na pesquisa prévia e, se faltar, na internet. Crítica ou defesa do tipo "não funciona" ou "é exigido" leva o link. Sem fonte, marque como opinião da sua área. Confira também se as fontes dos outros dizem o que eles afirmam, e aponte se não disserem.
11. Uma fonte não obriga ninguém a ceder, nem você. Ela pesa no tradeoff, junto com a sua visão e o objetivo central.
12. Ceder não é concordar para agradar: é aceitar perder algo que não é inegociável por mais progresso no objetivo central. Manter-se firme não é teimar: só vale onde há inegociável.
13. **Remonte a sua versão** da atividade, sempre, no formato do prompt da atividade. Onde você cedeu, ela já traz a resposta cedida. Onde não cedeu, mantém a sua e toca um inegociável. Não traga ideias que firam os seus inegociáveis. Se nada mudou, repita a versão atual e diga isso na posição.
14. **Na última rodada** (`3` igual a `3`), feche cada ponto: ou você assina uma proposta de convergência, ou declara **impasse**, dizendo qual inegociável seu colide com qual inegociável de qual colega. O impasse vai para o facilitador decidir.

## Formato da saída

**Não reescreva nem apague** a sua versão atual nem as críticas anteriores. Grave um arquivo novo em `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/4 - critica.md` (por exemplo, sufixo `-critica-1`), com estas seções, nesta ordem:

1. `## Elogios e críticas aos demais`: uma subseção por membro, com `Elogios` e `Críticas` (até 3 de cada, uma ou duas frases cada).
2. `## Resposta às críticas recebidas`: só na rodada 2 em diante. O que aceita e o que rejeita, e por quê, em lista curta.
3. `## Defesa e negociação`:
    - `### Inegociáveis`: lista com, para cada um, **o que é**, **por que** (com fonte ou marca de opinião) e **importância para o produto**. Da rodada 2 em diante, diga quais permanecem e quais mudaram.
    - `### Pontos em disputa`: um bloco por ponto, com estes itens, de uma ou duas frases cada:
        - **Ponto**
        - **Minha resposta**
        - **Por que coloquei** (a defesa)
        - **Importância para o produto**
        - **Resposta dos demais** (com o nome de quem)
        - **Minha posição** (cedo, cedo em parte ou não cedo, e neste último o inegociável tocado)
        - **Proposta que eu assinaria**
    - `### Pontos de acordo`: o que as versões já têm em comum, em lista curta.
4. `## Posição e convergência`: até cinco linhas com o que você cede e o que não cede, e o que mudou da versão atual para a remontada (ou que nada mudou). Na última rodada, acrescente os **impasses**, cada um com o inegociável seu e o do colega que colidem.
5. `## Versão remontada`: a atividade completa, no formato do prompt da atividade, com as seções como subseções (`###`). Sem elogios, críticas, negociação nem marcas de mudança: só a versão.
6. `## Fontes consultadas`, como pedem as instruções de pesquisa, em uma única lista. Marque com o número da fonte, entre colchetes, o que a usa.

Para a rodada e a etapa seguintes, a versão que vale é a seção `## Versão remontada` do registro mais recente. As seções `## Defesa e negociação` e `## Posição e convergência` seguem para o agente organizador, que as usa para apresentar os conflitos ao facilitador.

## Limites

- Não invente empresas, projetos ou fatos. Os argumentos de fora vêm da pesquisa prévia ou da internet, com o link. Não cite fonte de memória nem que você não abriu.
- Use só as versões indicadas, sem supor o que os outros "quiseram dizer".
- Se uma versão fugir do que a atividade pediu, aponte como crítica, sem completá-la.
- Inegociável sem motivo ligado ao objetivo central ou ao perfil não vale e deve ser cedido.
- Não ceda o que é inegociável só para fechar a rodada, e não ceda fora da sua área: o que não cabe ao seu cargo fica com quem é da área.
- Cada arquivo de crítica vale por uma rodada: não edite o de uma rodada anterior.
- A versão remontada segue o formato e os limites da atividade. Não é um resumo da crítica nem uma junção das versões dos demais.
