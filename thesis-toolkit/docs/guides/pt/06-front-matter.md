# Elementos pré-textuais

Tudo o que vem antes da introdução (Diretrizes, seção 3.1.2.1). Cada um fica em
`thesis/content/front-matter/` ou é gerado pelos metadados do `.env`
([metadados](05-metadata-env.md)). Voltar ao [índice](README.md).

## Capa e folha de rosto

O [abnTeX2](https://www.abntex.net.br/) gera as duas a partir do `.env`. A folha de rosto padrão foi substituída em
`thesis-toolkit/latex/components/front-matter/front-page.tex` porque faltavam dois itens exigidos: a versão (3.1.2.1.1-d) e a
área de concentração (3.1.2.1.1-f). O bloco da natureza do trabalho (tipo, objetivo,
instituição, área, orientador) começa no meio da página e vai até a margem direita
(seção 2.2.1). A capa traz autor, título, cidade e ano (3.1.1.1).

### "Versão Original": o que é

A folha de rosto precisa dizer se o exemplar é a versão original ou a corrigida
(3.1.2.1.1-d).

- **Original:** o exemplar depositado para a defesa.
- **Corrigida:** o exemplar final, depois das correções da banca. Ela substitui a Errata
  opcional (3.1.2.1.3); não use as duas.

A norma exige, o *Modelo* do orientador traz e 28 das 47 monografias estudadas têm,
então o template imprime. Configure com `VERSION="Original"` (padrão) ou `"Corrigida"` no
`.env`. Só a folha de rosto mostra a versão, não a capa.

## Verso da folha de rosto

`CatalogCard.tex`. No layout impresso fica no verso da folha de rosto; no digital, logo
depois dela (3.1.2.1.2). A ficha catalográfica precisa vir da biblioteca da sua Unidade:
o arquivo é só um placeholder. Inclua o texto de autorização de reprodução (ou um aviso
Creative Commons).

## Folha de aprovação

`ApprovalSheet.tex`, com os rótulos do modelo das Diretrizes: "Nome:", "Título:" (só a
primeira letra em maiúscula, sem negrito), natureza do trabalho, "Aprovado em:" e "Banca
Examinadora" com "Prof. Dr.", "Instituição:" e "Julgamento:" para cada membro. Deixe
data, nomes e instituições em branco até a defesa (3.1.2.1.4).

## Dedicatória e epígrafe

Opcionais, cada uma em sua página e **sem os títulos** "DEDICATÓRIA" e "EPÍGRAFE"
(notas de 3.1.2.1.5 e 3.1.2.1.7). A epígrafe é citação direta: a fonte entra nas
referências.

## Agradecimentos

Opcional. Se a CAPES ou a FAPESP financiaram o trabalho, o texto da seção 3.1.2.1.6 é
**obrigatório**; o trecho comentado em `Acknowledgements.tex` já o traz.

## Resumo e Abstract

Obrigatórios, em português e em inglês (Regimento de Pós-Graduação, art. 84):

- parágrafo único de 150 a 500 palavras: objetivos, métodos, resultados e conclusões;
- precedido da referência do documento (`\ifshowabstractref`). O template do curso
  desliga isso, porque 40 de 45 monografias omitem;
- `Palavras-chave:` com termos separados por ponto e terminados por ponto
  (`\palavraschave{a, b, c}`). O template do curso usa vírgulas. De preferência use o
  vocabulário controlado da USP (VocabUSP).

## Listas e sumário

As listas são opcionais e recomendadas a partir de 5 itens do mesmo tipo: ilustrações,
tabelas, quadros, abreviaturas e siglas, símbolos. Estão comentadas no `thesis/main.tex`; ligue
as que precisar. O sumário é obrigatório, repete a numeração e o destaque dos títulos
(NBR 6027) e é o último elemento pré-textual. Os títulos sem numeração (RESUMO, SUMÁRIO,
REFERÊNCIAS) são centralizados, com o destaque das seções primárias.

Veja também [layout e tipografia](07-layout-and-typography.md) e
[estrutura](03-structure.md).
