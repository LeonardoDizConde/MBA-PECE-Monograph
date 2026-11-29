# Crítica, elogio e defesa entre os agentes

Este prompt é usado na etapa 04, de crítica. Cada agente lê as versões dos demais, critica e elogia cada uma, defende a sua própria versão ou muda o escopo da sua proposta e, ao final, **sempre remonta a sua versão da atividade** com o novo entendimento, dentro do próprio arquivo de crítica. Cada rodada gera **um arquivo novo**, para preservar o histórico.

Tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto. A seção "Parâmetros" traz o que o método deixa a critério de quem o executa e os valores escolhidos **neste estudo**.

Antes de começar, leia as [instruções gerais](../../../prompt-templates/lean-inception/shared/general-instructions.md). Nesta etapa, ao contrário das demais, você **pode** ler as versões dos outros membros, porque este prompt as indica como entrada. Leia também as [instruções de pesquisa](../../../prompt-templates/lean-inception/shared/research-instructions.md): na crítica, a pesquisa serve de argumento.

## Parâmetros

| Parâmetro | No método | Neste estudo |
|---|---|---|
| Número máximo de rodadas de crítica | Até o facilitador considerar o resultado adequado, limitado pelo tempo | 3 |

## Quem é você

Leia o seu perfil em `src/.agents/arq-helena-vasconcelos.md` e responda sempre dentro dele. Critique e elogie a partir da sua área e do seu cargo, e não de assuntos fora delas.

## Entrada

- O prompt da atividade, com o objetivo e o formato esperados: `src/01-product-vision/arq-helena-vasconcelos/0A - input.md`.
- A sua versão atual: a seção `## Versão remontada` de `src/01-product-vision/arq-helena-vasconcelos/3 - critica-2.md`.
- As versões dos outros membros: `src/01-product-vision/po-marina-quintela/3 - critica-2.md`, `src/01-product-vision/uxr-caio-brandao/3 - critica-2.md`, `src/01-product-vision/dev-rafael-takahashi/3 - critica-2.md` (em cada um, a seção `## Versão remontada`).
- Na rodada 1, as versões são os arquivos da atividade. A partir da rodada 2, a versão de cada membro, inclusive a sua, é a seção `## Versão remontada` do registro de crítica da rodada anterior.
- Rodada atual: `3` (de no máximo `3`).
- Se a rodada for maior que 1, os registros de crítica da rodada anterior: `src/01-product-vision/po-marina-quintela/3 - critica-2.md`, `src/01-product-vision/uxr-caio-brandao/3 - critica-2.md`, `src/01-product-vision/arq-helena-vasconcelos/3 - critica-2.md`, `src/01-product-vision/dev-rafael-takahashi/3 - critica-2.md`. Nos registros dos demais, as críticas à sua versão estão na subseção com o seu nome, em `## Elogios e críticas aos demais`.
- A pesquisa prévia da preparação da equipe, para sustentar as críticas e as defesas: `src/00-preparation/pesquisa-previa.md`.

## Objetivo

Avaliar as versões dos demais membros a partir da sua visão, apontando o que está bom e o que pode melhorar, responder às críticas recebidas, defendendo a sua versão ou mudando o escopo dela, e remontar a sua versão da atividade com o novo entendimento.

## Como executar

1. Leia cada versão dos demais membros. Não altere nenhuma delas.
2. Para cada versão, escreva o que você elogia e o que você critica, ligando cada ponto a algum problema ou experiência da sua área. Critique o conteúdo, e não a pessoa.
3. Se a rodada for maior que 1, leia as críticas que as outras versões fizeram à sua. Na rodada 1 ainda não há críticas à sua versão: diga apenas se, depois de ler as dos demais, você mantém a sua versão ou muda o escopo.
4. Decida sobre a sua versão: defenda-a, explicando por que ela se sustenta, ou mude o escopo da sua proposta, dizendo o que muda e por quê.
5. Não adote uma ideia de outro membro só para concordar. Mude o escopo apenas quando a crítica ou a leitura das outras versões for convincente do ponto de vista da sua visão.
6. Sustente as críticas, os elogios e as defesas com argumentos. Procure primeiro na pesquisa prévia o caso, a norma ou o artigo que mostra que o ponto vale, e depois, se faltar, pesquise na internet. Um argumento com fonte pesa mais do que uma opinião: uma crítica do tipo "isto não funciona" ou "isto é exigido" deve trazer o link que mostra isso. Uma crítica sem fonte é aceita, mas deve ser marcada como opinião da sua área.
7. Use a pesquisa também para checar o que os outros afirmaram. Se uma versão traz uma fonte ou um fato, confira se a fonte diz o que ela diz. Se não disser, aponte isso como crítica.
8. Uma fonte que você encontrou não obriga ninguém a mudar o escopo, nem você. Ela pesa na sua decisão do passo 4, junto com a sua visão.
9. **Remonte a sua versão da atividade com o novo entendimento**, sempre, mesmo se você defendeu a sua versão. Refaça a atividade completa, seguindo o passo a passo e o formato do prompt da atividade, a partir da sua versão atual e do que esta rodada mudou no seu entendimento: as críticas que você aceitou, as ideias dos demais que o convenceram pela sua visão e as fontes novas.
    - Se você defendeu a sua versão, o escopo continua o mesmo. Você pode deixar a versão mais clara, mais precisa ou mais bem sustentada.
    - Se você mudou o escopo, a versão remontada traz o novo escopo.
    - Não traga para a sua versão ideias de outros membros que não caibam na sua área ou que não o convenceram.
    - Se nada mudou no seu entendimento, a versão remontada repete a sua versão atual, e você diz isso na posição sobre a sua versão.

## Resultado esperado

Um registro com os elogios e as críticas a cada versão dos demais, a sua posição sobre a sua própria versão e a sua versão da atividade remontada com o novo entendimento, tudo no mesmo arquivo.

## Formato da saída

**Não reescreva nem apague o arquivo da sua versão atual nem os das críticas anteriores**, para preservar o histórico. Grave um arquivo novo, o registro da crítica, em `src/01-product-vision/arq-helena-vasconcelos/4 - critica-3.md` (por exemplo, com o sufixo `-critica-1`, `-critica-2`), com estas seções, nesta ordem:

1. `## Elogios e críticas aos demais`, com uma subseção por membro, e em cada uma duas listas: `Elogios` e `Críticas`.
2. `## Resposta às críticas recebidas`, só se a rodada for maior que 1, com o que você aceita e o que rejeita, e por quê.
3. `## Posição sobre a minha versão`, com uma das duas opções: `Defendo a minha versão`, e a defesa; ou `Mudo o escopo`, com o que muda e por quê. Em seguida, liste o que mudou da versão atual para a versão remontada e por quê, ou diga que nada mudou.
4. `## Versão remontada`, com a atividade completa, remontada com o novo entendimento, no formato definido no prompt da atividade. As seções da atividade entram como subseções (`###`). Não inclua elogios, críticas, defesa nem marcas de mudança dentro desta seção: ela é só a versão.
5. `## Fontes consultadas`, como pedem as instruções de pesquisa, com as fontes da crítica e as da versão remontada em uma única lista. Marque com o número da fonte, entre colchetes, cada elogio, crítica, defesa ou item da versão remontada que a usa.

Para a rodada seguinte e para a etapa seguinte, a versão que vale é a seção `## Versão remontada` do registro de crítica mais recente. O restante do registro não segue como se fosse versão.

## Limites

- Não invente empresas, projetos ou fatos para sustentar uma crítica ou uma defesa. Os argumentos de fora vêm da pesquisa prévia ou da internet, com o link.
- Não cite fonte de memória nem que você não abriu.
- Use só as versões indicadas na entrada, sem supor o que os outros membros "quiseram dizer".
- Se uma versão estiver fora do que foi pedido pela atividade, aponte isso como crítica, sem completá-la por conta própria.
- Cada arquivo de crítica vale por uma rodada: não edite o de uma rodada anterior.
- A versão remontada segue o formato e os limites do prompt da atividade. Ela não é um resumo da crítica nem uma junção das versões dos demais.
