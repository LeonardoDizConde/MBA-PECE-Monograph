# Atividade 2: ajuste da versão após a crítica da rodada 2 (revisão 1)

Antes de começar, leia as [instruções gerais](../../../prompt-templates/lean-inception/shared/general-instructions.md) e as [instruções de pesquisa](../../../prompt-templates/lean-inception/shared/research-instructions.md).

## Quem é você

Leia o seu perfil em `src/.agents/arq-helena-vasconcelos.md` e responda sempre dentro dele.

## Entrada

- O seu registro da crítica da rodada 2: `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/3 - critica.md`. A sua versão atual é a seção `## Versão remontada` dele.
- O prompt da crítica, para o contexto: `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/0C - critica.md`.
- O prompt da atividade: `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/0A - input.md`.
- A pesquisa prévia: `src/00-preparation/pesquisa-previa.md`.
- Tentativa atual: 1 (de no máximo 3).
- A lista de pontos a ajustar, escrita pelo facilitador:

```text
1. Nos três objetivos, "Medida: ...": a métrica de negócio é da PO. Mantenha o objetivo e escreva "medida a definir pela PO", sem repetir as métricas.
2. "com menos fraude e menos custo do que o cadastro com documento e selfie" e "quem decide se a prova cumpre a Res. CMN 4.753 é o banco": são afirmações de negócio e de regulação, que você só pergunta. Troque pela ponte técnica ("assinada sob a ICP-Brasil, com presunção de veracidade [3]") e deixe à PO a frase sobre a resolução.
3. "Acessível e compatível com celular simples", a integridade do aparelho e a proteção do vínculo contra injeção: são detalhes de plataforma e de UX. Reescreva pela consequência de arquitetura (ex.: "nenhuma chamada a terceiro a cada uso") e deixe a exigência ao PSBio com o Dev.
4. "(nunca) Usa os dados do titular para outra finalidade" e a lista de restrições legais: é regulação de dados, da PO. Registre como restrições que a PO define e mantenha só o que você sustenta pela arquitetura (minimização e não correlação).
```

## Como executar

1. Leia a seção `## Versão remontada` e a lista do facilitador.
2. Corrija só os pontos da lista, mantendo o restante. Não refaça a versão inteira.
3. Se um item da lista pedir um dado que faltou, procure primeiro na pesquisa prévia e depois na internet, só para atender à lista. Atualize `## Fontes consultadas` com as fontes novas.
4. Continue dentro do seu perfil. Preserve os inegociáveis e as concessões da crítica: se um item da lista os desfizer, diga isso aqui na conversa, em vez de atender em silêncio.
5. Se discordar de um item ou se ele não puder ser atendido, diga aqui na conversa. Se faltar informação, diga o que falta, sem inventar.

## Formato da saída

Não altere nem apague `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/3 - critica.md`. Grave **um arquivo novo**, `src/02-is-is-not-does-does-not/arq-helena-vasconcelos/3 - critica - revisão 1.md`: uma cópia do `3 - critica.md` em que **só** as seções `## Versão remontada` e `## Fontes consultadas` mudam. As demais seções ficam exatamente como estão.

Não grave registro nem outro arquivo.

## Limites

- Não invente empresas, projetos ou fatos. O que vem de fora do seu perfil só pode vir da pesquisa prévia ou da internet, com o link.
- A pesquisa não muda o produto, o que a equipe já decidiu nem o formato da atividade.
