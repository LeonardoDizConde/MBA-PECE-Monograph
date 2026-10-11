# Uso de IA generativa no trabalho

A seção **1.5 da introdução** ("Uso de Inteligência Artificial (IA) Generativa") existe
para você declarar, com clareza, se e como usou ferramentas de IA. Ela fica antes da
seção "Estrutura do Trabalho", que passa a ser a 1.6. Está nos dois formatos: no [LaTeX](https://www.latex-project.org/)
(`thesis/content/chapters/01-introduction/Introduction.tex`) e no
[modelos em Word](../../../templates/). Voltar ao [índice](README.md).

## Por que declarar

- **Transparência.** Orientador e banca avaliam o seu trabalho; precisam saber o que foi
  seu e o que veio de uma ferramenta.
- **Responsabilidade.** O texto, as citações e os resultados continuam sendo seus. A
  ferramenta pode errar com muita confiança, inclusive inventando referências.
- **Regra da sua Unidade.** Cursos e programas definem limites de uso. Pergunte ao
  orientador e leia o regulamento do programa; esta seção é o lugar de registrar o que foi
  combinado.

## O que escrever

Se **não usou**, uma frase basta: "Não foram usadas ferramentas de IA generativa na
elaboração deste trabalho."

Se **usou**, responda em poucas linhas:

| Pergunta | Exemplo |
| --- | --- |
| Qual ferramenta e versão? | "Claude Sonnet 5.5, em outubro de 2026" |
| Para quê? | revisão de ortografia, tradução do resumo, sugestão de estrutura, geração e revisão de código, formatação em LaTeX |
| Em quais partes? | "Resumo e Abstract; scripts do Capítulo 3" |
| O que você revisou? | "Todo texto gerado foi relido e reescrito; todo código foi executado e testado" |
| Que dados foram enviados? | "Nenhum dado pessoal ou confidencial; só trechos do meu próprio texto" |
| Onde estão os prompts? | "Apêndice B", se o orientador ou a banca pediu |

## Regras de bolso

1. **Não cite a IA como autora.** Autoria é de pessoas. Declare o uso nesta seção.
2. **Confira toda referência na fonte original.** Referência sugerida por IA pode não
   existir.
3. **Não envie dados sigilosos** (dados de empresa, de pacientes, de clientes) a
   ferramentas externas sem autorização.
4. **Revise e entenda** o que entrega. Se você não consegue defender um parágrafo ou um
   trecho de código na banca, não o inclua.
5. **Guarde os prompts** importantes, caso peçam. O Apêndice é um bom lugar.

## Se a IA ajudou no LaTeX e no código

Assistentes são úteis para escrever macros, depurar erros de compilação e gerar scripts.
Isso conta como uso e vai na declaração ("formatação em LaTeX, scripts de análise"). O
resultado precisa passar nos testes do repositório (`make thesis:lint`, `make thesis:test:pdf`), que
medem o PDF independentemente de quem escreveu o código.

## Onde editar

| Formato | Arquivo |
| --- | --- |
| LaTeX | `thesis/content/chapters/01-introduction/Introduction.tex`, `\section{Uso de Inteligência Artificial (IA) Generativa}` |
| Word | `thesis-toolkit/templates/poli-usp/pece/mba-software-engineering/word/model.docx`, título 1.5 do capítulo 1 |

O texto que vem no modelo é um guia entre colchetes: substitua pela sua declaração.
