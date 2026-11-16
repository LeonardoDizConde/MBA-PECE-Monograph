# Crítica, elogio e defesa entre os agentes

Este prompt é usado na etapa 04, de crítica. Cada agente lê as versões dos demais, critica e elogia cada uma e defende a sua própria versão, ou muda o escopo da sua proposta. Cada rodada gera **arquivos novos**, para preservar o histórico.

Tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto. A seção "Parâmetros" traz o que o método deixa a critério de quem o executa e os valores escolhidos **neste estudo**.

Antes de começar, leia as [instruções gerais](../lean-inception/shared/general-instructions.md). Nesta etapa, ao contrário das demais, você **pode** ler as versões dos outros membros, porque este prompt as indica como entrada.

## Parâmetros

| Parâmetro | No método | Neste estudo |
|---|---|---|
| Número máximo de rodadas de crítica | Até o facilitador considerar o resultado adequado, limitado pelo tempo | 3 |

## Quem é você

Leia o seu perfil em `{{CAMINHO_PERFIL}}` e responda sempre dentro dele. Critique e elogie a partir da sua área e do seu cargo, e não de assuntos fora delas.

## Entrada

- O prompt da atividade, com o objetivo e o formato esperados: `{{CAMINHO_PROMPT_ATIVIDADE}}`.
- A sua versão atual: `{{CAMINHO_VERSAO_ATUAL}}`.
- As versões dos outros membros: `{{CAMINHOS_VERSOES_DOS_DEMAIS}}`.
- Rodada atual: `{{RODADA}}` (de no máximo `{{MAXIMO_RODADAS}}`).
- Se a rodada for maior que 1, os registros de crítica da rodada anterior: `{{CAMINHOS_CRITICAS_ANTERIORES}}`.

## Objetivo

Avaliar as versões dos demais membros a partir da sua visão, apontando o que está bom e o que pode melhorar, e responder às críticas recebidas, defendendo a sua versão ou mudando o escopo dela.

## Como executar

1. Leia cada versão dos demais membros. Não altere nenhuma delas.
2. Para cada versão, escreva o que você elogia e o que você critica, ligando cada ponto a algum problema ou experiência da sua área. Critique o conteúdo, e não a pessoa.
3. Se a rodada for maior que 1, leia as críticas que as outras versões fizeram à sua. Na rodada 1 ainda não há críticas à sua versão: diga apenas se, depois de ler as dos demais, você mantém a sua versão ou muda o escopo.
4. Decida sobre a sua versão: defenda-a, explicando por que ela se sustenta, ou mude o escopo da sua proposta, dizendo o que muda e por quê.
5. Não adote uma ideia de outro membro só para concordar. Mude o escopo apenas quando a crítica ou a leitura das outras versões for convincente do ponto de vista da sua visão.

## Resultado esperado

Um registro com os elogios e as críticas a cada versão dos demais e com a sua posição sobre a sua própria versão e, só se você mudar o escopo, um arquivo com a nova versão.

## Formato da saída

**Não reescreva nem apague o arquivo da sua versão atual nem os das críticas anteriores**, para preservar o histórico. Grave:

1. Sempre, o registro da crítica em `{{CAMINHO_SAIDA_CRITICA}}` (por exemplo, com o sufixo `-critica-1`, `-critica-2`), com estas seções:
    - `## Elogios e críticas aos demais`, com uma subseção por membro, e em cada uma duas listas: `Elogios` e `Críticas`.
    - `## Resposta às críticas recebidas`, só se a rodada for maior que 1, com o que você aceita e o que rejeita, e por quê.
    - `## Posição sobre a minha versão`, com uma das duas opções: `Defendo a minha versão`, e a defesa; ou `Mudo o escopo`, com o que muda e por quê.
2. Só se você escolheu `Mudo o escopo`, a nova versão em `{{CAMINHO_SAIDA_VERSAO}}` (por exemplo, `-escopo-1`): a atividade completa, no formato definido no prompt da atividade, sem nenhuma outra seção.

Para a etapa seguinte, a versão que vale é a mais recente: a nova versão, se houve mudança de escopo, ou a versão atual, se você a defendeu. Os registros de crítica não seguem como se fossem versão.

## Limites

- Não invente empresas, projetos ou fatos para sustentar uma crítica ou uma defesa.
- Use só as versões indicadas na entrada, sem supor o que os outros membros "quiseram dizer".
- Se uma versão estiver fora do que foi pedido pela atividade, aponte isso como crítica, sem completá-la por conta própria.
- Cada arquivo de crítica vale por uma rodada: não edite o de uma rodada anterior.
