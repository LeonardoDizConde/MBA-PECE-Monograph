# Modelos de prompt

A pasta `lean-inception/` guarda os prompts das atividades do Lean Inception, e a pasta `method-flow/` guarda os prompts das demais etapas do método (preparação da equipe e ciclo de revisão).

Cada arquivo numerado é o prompt de **geração individual** de uma atividade, na ordem em que as atividades são executadas. O `kick-off` e o `showcase` não têm arquivo, porque dependem de pessoas.

Os arquivos em `lean-inception/shared/` guardam o que é comum a todas as atividades, e cada prompt aponta para eles: `general-instructions.md` (papel, formato e limites) e `research-instructions.md` (de onde vêm o contexto e os argumentos). O perfil de cada agente fica em outro caminho, fora destes arquivos.

## Pesquisa

Cada agente parte de duas bases além do seu perfil:

1. **A pesquisa prévia**, que é o resultado da preparação da equipe (`method-flow/00-team-preparation.md`, seções 1 a 4: entendimento, casos de sucesso, visões e competências dos interessados, pontos legais e artigos). Ela é a mesma para todos, e cada agente a lê pela sua visão.
2. **A pesquisa nova na internet**, feita pelo próprio agente, com foco no que a atividade pede. Cada atividade tem a seção "Pesquisa para esta atividade", que diz o que aproveitar da pesquisa prévia e o que buscar.

A pesquisa dá contexto e argumentos, mas não muda o produto, o que a equipe já decidiu nem o passo a passo da atividade. Toda fonte usada vai na seção `## Fontes consultadas` do arquivo de saída, com o link. O agente organizador (etapas 07 e 08) é neutro e não pesquisa: ele só reúne as fontes que os membros trouxeram.

## Campos a substituir

Antes de usar um prompt, troque os campos entre chaves duplas.

| Campo | O que é |
|---|---|
| `{{CAMINHO_PERFIL}}` | Arquivo com o perfil que o agente vai adotar |
| `{{CAMINHO_PESQUISA_PREVIA}}` | Arquivo com as seções 1 a 4 da saída da preparação da equipe (a pesquisa prévia), igual para todos os agentes |
| `{{CAMINHO_SAIDA}}` | Arquivo onde o agente grava a sua versão |
| `{{CAMINHO_DESCRICAO_PRODUTO}}` | Arquivo com a descrição do produto (só na atividade 1) |
| `{{CAMINHO_RESULTADO_VISAO}}` | Resultado da atividade 1 |
| `{{CAMINHO_RESULTADO_PRODUTO}}` | Resultado da atividade 2 (é e não é, objetivos e trade-offs) |
| `{{CAMINHO_RESULTADO_PERSONAS}}` | Resultado da atividade 3 |
| `{{CAMINHO_RESULTADO_FUNCIONALIDADES}}` | Resultado da atividade 5 |
| `{{CAMINHO_RESULTADO_REVISAO}}` | Resultado da atividade 6 |
| `{{CAMINHO_RESULTADO_JORNADAS}}` | Resultado da atividade 4 |
| `{{CAMINHO_RESULTADO_FUNCIONALIDADES_NAS_JORNADAS}}` | Resultado da atividade 7 |
| `{{CAMINHO_RESULTADO_SEQUENCIADOR}}` | Resultado da atividade 8 |
| `{{OBJETIVO_CENTRAL}}` | (Etapa 04, opcional) o resultado comum que os agentes devem buscar na crítica. Em branco, vale o objetivo da atividade somado ao que a equipe já decidiu |

Cada prompt de atividade lista, na seção "Entrada", só os campos de resultado de que precisa, e todos usam `{{CAMINHO_PESQUISA_PREVIA}}`.

## Atividades

A ordem segue a agenda de um Lean Inception usada na monografia.

1. `lean-inception/01-product-vision.md`
2. `lean-inception/02-is-is-not-does-does-not.md`
3. `lean-inception/03-personas.md`
4. `lean-inception/04-user-journeys.md`
5. `lean-inception/05-features-brainstorming.md`
6. `lean-inception/06-technical-business-ux-review.md`
7. `lean-inception/07-features-in-journeys.md`
8. `lean-inception/08-feature-sequencer.md`
9. `lean-inception/09-mvp-canvas.md`

## Prompts do fluxo do método

Além dos prompts das atividades, a pasta `method-flow/` guarda os prompts das outras etapas do método. Em cada um, tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto, e a tabela "Parâmetros" mostra o que o método deixa a critério de quem o executa e o valor escolhido **neste estudo** (por exemplo, 4 agentes e 3 tentativas).

- `method-flow/00-team-preparation.md`: usado uma vez, antes da primeira atividade, com uma LLM comum, para propor a equipe de agentes. Campos: `{{DESCRICAO_PRODUTO}}`, `{{PRODUTO_REFERENCIA_1}}` a `{{PRODUTO_REFERENCIA_3}}` com o tipo de cada um em `{{TIPO_REFERENCIA_1}}` a `{{TIPO_REFERENCIA_3}}` (equivalente ou relacionado), `{{PAIS_OU_REGIAO}}`, `{{CONHECIMENTOS_QUE_FALTAM}}`, `{{INFORMACAO_EXTRA}}` (opcional), `{{QUANTIDADE_MINIMA}}` e `{{QUANTIDADE_MAXIMA}}`.
- `method-flow/03-review-initial-versions/`: exemplos para a etapa 03. A revisão é do facilitador, e cada arquivo cobre uma situação.
    - `adjust.md`: a versão segue parcialmente a visão do agente. O facilitador traz a lista de pontos a ajustar. Campos: `{{CAMINHO_PERFIL}}`, `{{CAMINHO_VERSAO_ATUAL}}`, `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{CAMINHO_PESQUISA_PREVIA}}`, `{{TENTATIVA}}`, `{{LISTA_DO_FACILITADOR}}`, `{{CAMINHO_SAIDA}}` (só a versão) e `{{CAMINHO_REGISTRO}}` (o que mudou e, se houve, a pesquisa feita).
    - `regenerate.md`: a versão não segue a visão do agente. O agente refaz a versão do zero, sem receber a versão descartada. Campos: `{{CAMINHO_PERFIL}}`, `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{CAMINHO_PESQUISA_PREVIA}}`, `{{MOTIVO_DA_NOVA_GERACAO}}`, `{{INFORMACAO_EXTRA}}` (opcional), `{{TENTATIVA}}`, `{{MAXIMO_TENTATIVAS}}` e `{{CAMINHO_SAIDA}}`.
- `method-flow/04-critique-praise-defense.md`: crítica, elogio, defesa e negociação entre os agentes, em que a pesquisa serve de argumento. Cada agente **defende** as suas escolhas (por que as colocou e qual a importância para o produto), e essa defesa é o argumento da negociação. Ele defende a visão do seu cargo, mas negocia como uma pessoa numa reunião, em busca de um **objetivo central** comum: declara poucos **inegociáveis** (o que não cede de maneira nenhuma, sempre com motivo ligado ao objetivo ou ao perfil), julga o tradeoff dos **pontos em disputa** (cedo, cedo em parte ou não cedo, e só se pode não ceder onde há um inegociável) e propõe uma resposta que assinaria. Na última rodada, o que não fechou vira **impasse**, registrado para o facilitador. Campos: `{{CAMINHO_PERFIL}}`, `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{OBJETIVO_CENTRAL}}` (opcional: se vazio, vale o objetivo da atividade somado ao que a equipe já decidiu), `{{CAMINHO_PESQUISA_PREVIA}}`, `{{CAMINHO_VERSAO_ATUAL}}`, `{{CAMINHOS_VERSOES_DOS_DEMAIS}}`, `{{RODADA}}`, `{{MAXIMO_RODADAS}}`, `{{CAMINHOS_CRITICAS_ANTERIORES}}` (de todos os membros) e `{{CAMINHO_SAIDA_CRITICA}}` (registro da crítica, que termina com a seção `## Versão remontada`: a atividade refeita com o novo entendimento, que é a versão que segue para a rodada e a etapa seguintes).
- `method-flow/05-review-after-critique/`: exemplos para a etapa 05, com as mesmas duas situações da etapa 03 (`adjust.md` e `regenerate.md`). Na nova geração, o campo opcional `{{CAMINHOS_CRITICAS_RECEBIDAS}}` traz as críticas que a versão anterior recebeu.
- `method-flow/07-organizer-agent.md`: o agente organizador gera **um único arquivo, só com a atividade final**. Onde os membros concordam, ele junta. Onde não chegaram a uma conclusão única, ele passa **por cada conflito, um por vez**, apresentando todas as visões (com o porquê e os inegociáveis de cada uma), até duas sugestões de união e as opções de escolha, sem recomendar, e espera a decisão do facilitador antes de seguir. Tudo o que não entra no arquivo (as opções não escolhidas e a sobra fora do formato) é perguntado ao facilitador: **estacionamento de ideias ou descartar**. Campos: `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{CAMINHOS_VERSOES_FINAIS}}`, `{{CAMINHOS_CRITICAS}}`, `{{REGRA_DE_DECISAO}}`, `{{CAMINHO_SAIDA}}` (só a atividade final) e `{{CAMINHO_ESTACIONAMENTO}}` (o estacionamento de ideias da oficina, um só para todas as atividades, ao qual o organizador só acrescenta).
- `method-flow/08-review-single-document/`: exemplos para a etapa 08, com o agente organizador. O agente organizador é neutro, então a escala da visão do agente não vale aqui, e ele não pesquisa.
    - `adjust.md`: o documento perdeu ou inventou poucos pontos. Campos: `{{CAMINHO_DOCUMENTO_ATUAL}}`, `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{CAMINHOS_VERSOES_FINAIS}}`, `{{CAMINHOS_CRITICAS}}`, `{{REGRA_DE_DECISAO}}`, `{{TENTATIVA}}`, `{{LISTA_DO_FACILITADOR}}`, `{{CAMINHO_SAIDA}}` (só a atividade final), `{{CAMINHO_ESTACIONAMENTO}}` e `{{CAMINHO_REGISTRO}}` (o que mudou e o que foi mantido).
    - `regenerate.md`: o documento se afastou muito. O organizador refaz a junção do zero, sem receber o documento descartado. Campos: os mesmos, com `{{MOTIVO_DA_NOVA_GERACAO}}` e `{{MAXIMO_TENTATIVAS}}` no lugar de `{{CAMINHO_DOCUMENTO_ATUAL}}`, `{{LISTA_DO_FACILITADOR}}` e `{{CAMINHO_REGISTRO}}`.

Os números seguem as etapas do método. As etapas 01, 02, 06 e 09 não têm arquivo aqui: a 01 e a 02 usam os prompts de `lean-inception/`, e a 06 e a 09 são decisões do facilitador.

Os prompts de ajuste, nova geração, crítica e organizador não reescrevem nem apagam arquivos anteriores: cada um grava arquivos **novos**, para preservar o histórico. O arquivo de versão contém só a versão, no formato da atividade, e é o único que segue adiante. O que registra mudanças, críticas e origens fica em arquivo separado, para não contaminar a etapa seguinte. A exceção é a crítica (etapa 04): o registro traz no fim a seção `## Versão remontada`, e só essa seção segue adiante como versão.

## Fonte

Cada prompt tem um exemplo do livro, de outro produto, e as referências do site do Caroli. O passo a passo de cada atividade segue o livro *Lean Inception: como alinhar pessoas e construir o produto certo*, de Paulo Caroli (2018), adaptado para um agente que produz a sua versão individual.
