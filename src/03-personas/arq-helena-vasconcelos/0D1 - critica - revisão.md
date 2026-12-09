# Atividade 3: ajuste da crítica da rodada 3 (revisão 1)

Antes de começar, leia as [instruções gerais](../../../prompt-templates/lean-inception/shared/general-instructions.md) e as [instruções de pesquisa](../../../prompt-templates/lean-inception/shared/research-instructions.md).

## Quem é você

Leia o seu perfil em `src/.agents/arq-helena-vasconcelos.md` e responda sempre dentro dele.

## Entrada

- O seu registro da crítica da rodada 3: `src/03-personas/arq-helena-vasconcelos/4 - critica.md`.
- O prompt da crítica, para o contexto: `src/03-personas/arq-helena-vasconcelos/0D - critica.md`.
- O prompt da atividade: `src/03-personas/arq-helena-vasconcelos/0A - input.md`.
- O ajuste que você já fez na rodada 2: `src/03-personas/arq-helena-vasconcelos/3 - critica - revisão 1.md`.
- A versão atual da Marina na rodada 2: `src/03-personas/po-marina-quintela/3 - critica - revisão 1.md`.
- O perfil do Desenvolvedor Mobile, para saber o que é da área dele: `src/.agents/dev-rafael-takahashi.md`.
- Tentativa atual: 1 (de no máximo 3).
- A lista de pontos a ajustar, escrita pelo facilitador:

```text
1. Críticas ao Caio, segundo item ("A Bia tem 'uns 25 anos', mas o dado do Perfil é de 16 a 24 anos..."): é o mesmo ponto que a revisão 1 da rodada 2 já tinha corrigido. Criticar o recorte de público de uma persona é método de pesquisa com usuários, que o seu perfil põe fora da sua área. Troque a crítica firme por uma pergunta ao Caio, como já fez na revisão 1, ou por outra crítica da sua área (confiança, privacidade, padrões e normas). Mantenha no máximo 3 críticas ao Caio.
2. Inegociável 1 ("Por que") e crítica à Marina sobre a Lia ("Digital fraca não libera a chave; aí vale o bloqueio de tela"): voltou a afirmação, com voz própria, do mecanismo nativo ("Só a biometria Class 3 libera chaves"), que a revisão 1 da rodada 2 já tinha atribuído ao Rafael. Atribua o mecanismo ao Rafael (é área e inegociável dele) e fique com a consequência para a arquitetura: quem consegue confirmar pelo titular e o caminho mais fraco da cadeia de confiança. Não mude a sua posição ("não cedo") nem as propostas.
3. Críticas à Marina, segundo item ("A Bia ainda 'faz transações pelo celular, por onde passam 78%...'"), ponto 5 de "Pontos em disputa" e "Impasses" de "Posição e convergência": você leu o `3 - critica.md` da Marina, e não a revisão 1 dela. Na revisão 1, o dado de transações saiu da Bia e foi para o "O que eu vejo" da Gerente do funil, que é a proposta que você assina no ponto 5. Tire a crítica (ou troque por outra da sua área, com no máximo 3 críticas à Marina), atualize a "Resposta dos demais" do ponto 5 e tire a Marina e o dado de transações da frase de "Impasses" sobre o que ainda depende dos colegas.
```

## Como executar

1. Leia o `4 - critica.md`, a lista do facilitador e a revisão 1 da Marina.
2. Corrija só os pontos da lista, mantendo o restante. Não refaça a crítica nem a versão inteira.
3. Nas personas da `## Versão remontada`, o aparelho e o que destrava a chave são acordo dos quatro membros e ficam como estão.
4. Continue dentro do seu perfil. Preserve os inegociáveis e as demais concessões da crítica: se um item da lista os desfizer, diga isso aqui na conversa, em vez de atender em silêncio.
5. Se discordar de um item ou se ele não puder ser atendido, diga aqui na conversa. Se faltar informação, diga o que falta, sem inventar.

## Formato da saída

Não altere nem apague `src/03-personas/arq-helena-vasconcelos/4 - critica.md`. Grave **um arquivo novo**, `src/03-personas/arq-helena-vasconcelos/4 - critica - revisão 1.md`: uma cópia do `4 - critica.md` em que **só** mudam as subseções `### Marina Quintela Saraiva (PO)` e `### Caio Brandão Lemos (UX Researcher)` de `## Elogios e críticas aos demais`, o "Por que" do inegociável 1, o ponto 5 de `### Pontos em disputa`, o item "Impasses" de `## Posição e convergência` e, se a mudança alterar onde cada fonte é usada, a coluna "Onde usei" de `## Fontes consultadas` (inclusive a fonte 30, que passa a citar a revisão 1 da Marina). As demais seções ficam exatamente como estão.

Não grave registro nem outro arquivo.

## Limites

- Não invente empresas, projetos ou fatos. O que vem de fora do seu perfil só pode vir da pesquisa prévia ou da internet, com o link.
- A pesquisa não muda o produto, o que a equipe já decidiu nem o formato da atividade.
