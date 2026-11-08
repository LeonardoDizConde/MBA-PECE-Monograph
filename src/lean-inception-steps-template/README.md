# Prompts das atividades do Lean Inception (modelo)

Cada arquivo numerado é o prompt de **geração individual** de uma atividade, na ordem em que as atividades são executadas. O `kick-off` e o `showcase` não têm arquivo, porque dependem de pessoas.

Os arquivos em `shared/` guardam o que é comum a todas as atividades, e cada prompt aponta para eles. A personalidade de cada agente fica em outro caminho, fora destes arquivos.

## Campos a substituir

Antes de usar um prompt, troque os campos entre chaves duplas.

| Campo | O que é |
|---|---|
| `{{CAMINHO_PERSONALIDADE}}` | Arquivo com a personalidade que o agente vai adotar |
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

Cada prompt lista, na seção "Entrada", só os campos de resultado de que precisa.

## Atividades

A ordem segue a agenda de um Lean Inception usada na monografia.

1. `01-visao-de-produto.md`
2. `02-produto-e-nao-e-faz-nao-faz.md`
3. `03-descricao-de-personas.md`
4. `04-jornadas-dos-usuarios.md`
5. `05-brainstorming-de-funcionalidades.md`
6. `06-revisao-tecnica-negocio-ux.md`
7. `07-funcionalidades-nas-jornadas.md`
8. `08-sequenciador-de-funcionalidades.md`
9. `09-canvas-mvp.md`

## Prompts do ciclo

Além dos prompts das atividades, a pasta `ciclo/` guarda os prompts das outras etapas do método. Em cada um, tudo fora da seção "Parâmetros" é o **método** e vale para qualquer produto, e a tabela "Parâmetros" mostra o que o método deixa a critério de quem o executa e o valor escolhido **neste estudo** (por exemplo, 3 agentes e 3 tentativas).

1. `ciclo/01-preparacao-equipe.md`: usado uma vez, antes da primeira atividade, com uma LLM comum, para propor a equipe de agentes. Campos: `{{DESCRICAO_PRODUTO}}`, `{{PRODUTO_REFERENCIA_1}}` a `{{PRODUTO_REFERENCIA_3}}`, `{{CONHECIMENTOS_QUE_FALTAM}}`, `{{INFORMACAO_EXTRA}}` (opcional), `{{QUANTIDADE_MINIMA}}` e `{{QUANTIDADE_MAXIMA}}`.
2. `ciclo/02-ajuste-de-versao.md`: sugestão de melhoria do autor, usada nas etapas "Fazer as revisões necessárias" quando um ajuste basta. Campos: `{{CAMINHO_PERSONALIDADE}}`, `{{CAMINHO_VERSAO_ATUAL}}`, `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{TENTATIVA}}`, `{{SUGESTAO_DO_AUTOR}}`, `{{CAMINHO_SAIDA}}` (só a versão) e `{{CAMINHO_REGISTRO}}` (o que mudou).
3. `ciclo/03-critica-elogio-defesa.md`: crítica, elogio e defesa entre os agentes. Campos: `{{CAMINHO_PERSONALIDADE}}`, `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{CAMINHO_VERSAO_ATUAL}}`, `{{CAMINHOS_VERSOES_DOS_DEMAIS}}`, `{{RODADA}}`, `{{MAXIMO_RODADAS}}`, `{{CAMINHOS_CRITICAS_ANTERIORES}}`, `{{CAMINHO_SAIDA_CRITICA}}` (registro) e `{{CAMINHO_SAIDA_VERSAO}}` (só se mudar o escopo).
4. `ciclo/04-nova-geracao.md`: usado nas mesmas etapas quando um ajuste não basta. O agente refaz a versão do zero, sem receber a versão descartada. Campos: `{{CAMINHO_PERSONALIDADE}}`, `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{MOTIVO_DA_NOVA_GERACAO}}`, `{{INFORMACAO_EXTRA}}` (opcional), `{{TENTATIVA}}`, `{{MAXIMO_TENTATIVAS}}` e `{{CAMINHO_SAIDA}}`.
5. `ciclo/05-agente-organizador.md`: o agente organizador reúne as versões finais em um documento único. Campos: `{{CAMINHO_PROMPT_ATIVIDADE}}`, `{{CAMINHOS_VERSOES_FINAIS}}`, `{{CAMINHOS_CRITICAS}}`, `{{REGRA_DE_DECISAO}}`, `{{CAMINHO_SAIDA}}` (só o documento) e `{{CAMINHO_REGISTRO}}` (origem, divergências e lacunas).

Os prompts 2 a 5 não reescrevem nem apagam arquivos anteriores: cada ajuste, rodada de crítica, nova geração e junção grava arquivos **novos**, para preservar o histórico. O arquivo de versão contém só a versão, no formato da atividade, e é o único que segue adiante. O que registra mudanças, críticas e origens fica em arquivo separado, para não contaminar a etapa seguinte.

## Fonte

Cada prompt tem um exemplo do livro, de outro produto, e as referências do site do Caroli. O passo a passo de cada atividade segue o livro *Lean Inception: como alinhar pessoas e construir o produto certo*, de Paulo Caroli (2018), adaptado para um agente que produz a sua versão individual.
