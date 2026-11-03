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

## Fonte

Cada prompt tem um exemplo do livro, de outro produto, e as referências do site do Caroli. O passo a passo de cada atividade segue o livro *Lean Inception: como alinhar pessoas e construir o produto certo*, de Paulo Caroli (2018), adaptado para um agente que produz a sua versão individual.
