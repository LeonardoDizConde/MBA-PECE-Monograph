# Atividade 4, crítica da rodada 3: ajuste da versão (revisão 1)

Antes de começar, leia as [instruções gerais](../../../prompt-templates/lean-inception/shared/general-instructions.md) e as [instruções de pesquisa](../../../prompt-templates/lean-inception/shared/research-instructions.md).

## Quem é você

Leia o seu perfil em `src/.agents/arq-helena-vasconcelos.md` e responda sempre dentro dele.

## Entrada

- O seu registro atual de crítica: `src/04-user-journeys/arq-helena-vasconcelos/4 - critica.md`.
- O prompt da crítica, com o objetivo e o formato esperados: `src/04-user-journeys/arq-helena-vasconcelos/0D - critica.md`.
- O prompt da atividade: `src/04-user-journeys/arq-helena-vasconcelos/0A - input.md`.
- As personas: `src/03-personas/personas.md`.
- A pesquisa prévia da preparação da equipe: `src/00-preparation/pesquisa-previa.md`.
- Tentativa atual: 1 (de no máximo 3).
- A lista de pontos a ajustar, escrita pelo facilitador:

```text
1. Jornada do roubo, passo 3 ("no Android, ele só trava quando volta à internet") e variação excepcional ("com só o IMEI bloqueado, quem roubou liga o aparelho num Wi-Fi e ainda abre apps"): afirmam como fato um comportamento nativo do aparelho, que está fora da sua área. Mantenha os passos como ações da persona, com a fonte [9], sem explicar o funcionamento do aparelho. Leve a consequência para a sua área como pergunta (ex.: "Nesse intervalo, a credencial ainda pode ser apresentada? Quem pede a revogação?") e indique que o comportamento do aparelho é tema do Rafael.
2. Crítica ao Caio ("A Gerente não tem o passo do custo de integrar [12]. Para a arquitetura, é ali que se decide se o banco confere a prova sozinho ou contrata um intermediário"): o custo é métrica de negócio, fora da sua área. Fique só na consequência para a arquitetura: um intermediário que confere a prova pelo banco é mais um ator que pode ver e cruzar dados. Deixe o peso do custo com a PO.
3. Crítica ao Rafael ("A Gerente não tem a variação principal que diz quanto tempo a decisão leva"): o prazo de decisão do banco é tema de negócio. Retire a crítica ou troque por uma questão da sua área (ex.: por quanto tempo o banco guarda ao mesmo tempo documento e selfie e a prova assinada, e quem governa essa transição).
```

## Objetivo

Corrigir o seu registro a partir da lista do facilitador, sem perder o que já estava coerente com a sua visão.

## Como executar

1. Leia o seu registro atual e a lista do facilitador.
2. Identifique quais trechos cada item da lista atinge, inclusive o que decorre deles: o elogio ao Caio sobre o bloqueio do Android, a anotação "O passo crítico é o intervalo" da jornada do roubo, a seção `### Dúvidas e premissas` e as colunas "Onde usei" das fontes [9] e [12] em `## Fontes consultadas`.
3. Corrija só esses trechos e mantenha o restante. Não refaça o registro inteiro nem mude posições, inegociáveis ou a versão remontada além do que a lista pede.
   Se um item pedir um argumento ou um dado que faltou, procure-o primeiro nas personas e na pesquisa prévia, lidas pela sua visão, e depois na internet. Pesquise só para atender à lista. Atualize a seção `## Fontes consultadas` com as fontes novas e retire as que deixarem de ser usadas.
4. Continue dentro do seu perfil: a lista não autoriza falar de assuntos fora da sua área e do seu cargo. Em métricas de negócio, pesquisa com usuários e implementação nativa no aparelho, você pergunta e aponta a consequência para a arquitetura, sem opinar com firmeza.
5. Se discordar de algum item da lista ou se ele não puder ser atendido, diga isso na conversa em vez de forçar um resultado. Se faltar informação, diga o que falta, sem inventar.

## Formato da saída

**Não reescreva nem apague `src/04-user-journeys/arq-helena-vasconcelos/4 - critica.md`**, para preservar o histórico. Grave **um arquivo novo**, `src/04-user-journeys/arq-helena-vasconcelos/4 - critica - revisão 1.md`: só o registro ajustado, completo, com as mesmas seções e na mesma ordem definidas no prompt da crítica, sem nenhuma outra seção. É este arquivo que segue para a próxima etapa.

Não grave outro arquivo. Se discordar de algum item da lista ou se ele não puder ser atendido, diga isso na resposta aqui na conversa.

## Limites

- Não invente empresas, projetos ou fatos. O que vem de fora do seu perfil só pode vir da pesquisa prévia ou da internet, com o link.
- A pesquisa não muda o produto, o que a equipe já decidiu nem o formato da crítica.
- Não altere o formato pedido pelo prompt da crítica.
