# USP guidelines (5th ed.): requirements, enumerated

Extraído **exclusivamente** de `guidelines-usp-5th-ed.pdf` (nesta pasta):
"Diretrizes para Apresentação de Dissertações e Teses da USP: Parte I (ABNT)",
5ª edição, 2024, Agência de Bibliotecas e Coleções Digitais da USP. Cada
requisito cita a seção correspondente e, quando houver, o valor exato (não
parafraseado). Os requisitos de cada seção estão numerados; a numeração
recomeça a cada seção.

Este arquivo é só a enumeração da norma: não compara com o template LaTeX nem
com as monografias do curso. O template
`abnt` foi conferido contra ela; ver `thesis-toolkit/docs/guides/pt/04-templates.md`.

Requisitos marcados **N/A** indicam que a diretriz **não especifica** aquele
aspecto: não é uma violação possível, é uma escolha em aberto do template.

---

## 0. Normas ABNT referenciadas (Seção 1, nota de rodapé 1)

A diretriz é baseada nestas normas ABNT (verificar vigência atual no site
da ABNT ou biblioteca da Unidade — a diretriz alerta explicitamente para
usar "as normas vigentes", ou seja, uma edição pode ter sido substituída
desde 2024):

1. NBR 6023 — Referências — Elaboração
2. NBR 6024 — Numeração progressiva das seções de um documento —
   Apresentação
3. NBR 6027 — Sumário — Apresentação
4. NBR 6028 — Resumo — Apresentação
5. NBR 10520 — Citações em documentos — Apresentação
6. NBR 12225 — Lombada — Apresentação
7. NBR 14724 — Trabalhos acadêmicos — Apresentação

## 1. Formato do documento e papel

1. Papel branco ou reciclado (Seção 2.2)
2. Formato A4: 21 cm x 29,7 cm (Seção 2.2)
3. Texto digitado na cor preta; outras cores permitidas **somente** para
   ilustrações (Seção 2.2)
4. Idioma: português, inglês ou outro idioma conforme o Regulamento do
   Programa — mas título, resumo e palavras-chave são obrigatórios em
   português **e** inglês, mesmo que o corpo do texto esteja em outro
   idioma (Seção 2, citando Resolução CoPGr n° 7493/2018, Art. 84)
5. Redação objetiva, clara e concisa; evitar frases introdutórias,
   prolixidade, repetições, descrições supérfluas, neologismos e
   estrangeirismos; coerência de tempo verbal (Seção 2.1)

## 2. Margens

1. **Formato impresso** — anverso: esquerda e superior 3 cm; direita e
   inferior 2 cm. Verso: direita e superior 3 cm; esquerda e inferior
   2 cm (margens espelhadas) (Seção 2.2)
2. **Formato digital** — esquerda e superior 3 cm; direita e inferior
   2 cm, **igual em todas as páginas** (sem espelhamento) (Seção 2.2)
3. N/A — a diretriz não define se o trabalho deve necessariamente
   adotar layout de página única (`oneside`) ou frente/verso
   (`twoside`) para o formato digital; apenas define que as margens do
   formato digital não se espelham. Verificar qual dos dois formatos o
   template está mirando e se as margens correspondem.

## 3. Tipografia

1. Fonte tamanho **12** para o texto corrente (Seção 2.2)
2. Fonte tamanho **10 ou 11** para: citações de mais de três linhas,
   notas de rodapé, paginação, ficha catalográfica, legendas e fontes
   das ilustrações e das tabelas (Seção 2.2)
3. N/A — a diretriz **não especifica família de fonte** (não menciona
   Arial, Times New Roman, Helvetica nem nenhuma outra em nenhum
   trecho) — escolha livre do Programa/autor
4. N/A — a diretriz **não especifica tamanho de fonte para títulos de
   capítulo/seção/subseção** — apenas exige destaque tipográfico
   (ver seção 5 abaixo)
5. Título do trabalho na capa e na folha de rosto: em destaque
   (**negrito**) e em **letras minúsculas, exceto a primeira letra,
   nomes próprios e/ou científicos** (Seções 3.1.1.1-c, 3.1.2.1.1-b) —
   ou seja, sentence case, não all-caps
6. Subtítulo (se houver) na capa/folha de rosto: precedido de dois
   pontos e também em destaque (**negrito**) (Seções 3.1.1.1-d,
   3.1.2.1.1-c)
7. Título na **folha de avaliação/aprovação**: em letras minúsculas,
   exceto a primeira letra, nomes próprios e/ou científicos — **sem**
   menção a negrito nesta seção especificamente (Seção 3.1.2.1.4-b)

## 4. Espaçamento

1. Texto corrente em espaço **1,5** (Seção 2.2.1)
2. Espaço **simples**, como exceção, para: citações de mais de três
   linhas, notas de rodapé, referências, legendas e fontes das
   ilustrações e das tabelas, ficha catalográfica, e a "natureza"
   (tipo do trabalho, objetivo, instituição, área de concentração) na
   folha de rosto (Seção 2.2.1)
3. Referências, ao final do trabalho, separadas entre si por **um
   espaço simples em branco** (Seção 2.2.1)
4. Na folha de rosto, "natureza" (tipo do trabalho + objetivo + nome
   da instituição + área de concentração) alinhada **a partir do meio
   da parte impressa da página para a margem direita** (Seção 2.2.1)
5. Títulos de seção: começam na margem superior da folha, separados do
   texto que os sucede por espaço de **1,5 cm** (Seção 2.2.1)
6. Títulos de subseção: separados do texto que os precede **ou** que
   os sucede por espaço de **1,5 cm** (Seção 2.2.1)
7. Citação direta de mais de três linhas: recuo de **4 cm** da margem
   esquerda (Seção 2.2, repetido na Seção 4.1)
8. N/A — a diretriz não especifica recuo de primeira linha de
   parágrafo (`\parindent`) nem espaçamento entre parágrafos
   (`\parskip`) além da entrelinha de 1,5 já citada. O toolkit usa
   recuo de 1,3 cm (o do abntex2) e `\parskip` de 0

## 5. Numeração progressiva de seções e destaque tipográfico (NBR 6024)

1. Seções e subseções numeradas com **algarismos arábicos**, em
   sequência lógica (Seção 2.3)
2. Seções primárias (capítulos) iniciam **sempre em folha distinta**
   (Seção 2.3)
3. Destaque tipográfico **hierárquico**, da seção primária à quinária,
   usando maiúscula, negrito, itálico e/ou sublinhado — a diretriz não
   fixa qual combinação, mas exige que a hierarquia seja
   perceptível/crescente entre os níveis (Seção 2.3, NBR 6024)
4. O **mesmo destaque tipográfico usado no texto deve ser repetido no
   Sumário** (Seção 2.3) — ex.: se o capítulo é negrito/maiúsculo no
   texto, a entrada correspondente no Sumário também deve ser
5. Título da seção (primária a quinária) colocado **após o indicativo
   numérico, alinhado à esquerda, separado por um espaço** (Seção 2.3)
6. O texto da seção deve começar em **outra linha** (não na mesma
   linha do título) (Seção 2.3)
7. **Toda seção deve conter texto próprio**, não apenas subseções
   (Seção 2.3)
8. Numeração progressiva limitada até a **seção quinária**
   (`X.Y.Z.W.V`); além disso, usar alíneas (Seção 2.3)
9. Elementos **sem indicativo numérico** — errata, agradecimentos,
   lista de ilustrações, lista de tabelas, lista de abreviaturas e
   siglas, lista de símbolos, resumos, sumário, referências,
   glossário, apêndice(s), anexo(s) e índice(s) — devem ser
   **centralizados e não numerados**, com o **mesmo destaque
   tipográfico das seções primárias** (Seção 2.3) — ⚠️ isto inclui
   RESUMO, ABSTRACT, SUMÁRIO, AGRADECIMENTOS, REFERÊNCIAS e os títulos
   de abertura de APÊNDICE/ANEXO
10. Elementos **sem título e sem indicativo numérico** — dedicatória(s),
    epígrafe(s) e a folha de aprovação — devem também ser apresentados
    em **folhas distintas** (Seção 2.3)

### 5.1 Alíneas (Seção 2.3.1, NBR 6024)

1. Usadas para assuntos sem título próprio dentro de uma mesma seção
2. Texto que antecede as alíneas termina em **dois pontos**
3. Alíneas indicadas **alfabeticamente, em letra minúscula, seguida de
   parêntese** — ex.: `a)`
4. Letra indicativa da alínea com **recuo** em relação à margem
   esquerda
5. Texto da alínea começa por **letra minúscula** e termina em
   **ponto-e-vírgula**, exceto a última, que termina em **ponto final**
6. Texto da alínea termina em **dois pontos** se houver subalínea
7. Segunda linha em diante do texto da alínea começa **sob a primeira
   letra do texto da própria alínea**

### 5.2 Subalíneas (Seção 2.3.2, NBR 6024)

1. Começam por **travessão seguido de espaço**
2. Recuo em relação à alínea
3. Texto começa por letra minúscula, termina em ponto-e-vírgula (última
   subalínea: ponto final)
4. Segunda linha em diante começa sob a primeira letra do texto da
   própria subalínea

## 6. Siglas (Seção 2.4)

1. Na primeira menção no texto: forma completa **seguida** da sigla
   entre parênteses (não o inverso)

## 7. Equações e fórmulas (Seção 2.5)

1. Podem usar entrelinha maior quando na sequência normal do texto
   (para comportar expoentes/índices)
2. Quando destacadas do parágrafo: **centralizadas**
3. Numeradas quando necessário
4. Quando fragmentadas em mais de uma linha por falta de espaço: quebrar
   **antes do sinal de igualdade** ou **depois** dos sinais de adição,
   subtração, multiplicação e divisão

## 8. Ilustrações (Seção 2.6)

Compreende: desenhos, esquemas, fluxogramas, fotografias, gráficos, mapas,
organogramas, plantas, **quadros**, retratos e outros.

1. ⚠️ **Quadro segue as regras de Ilustração (seção 8), não as de
   Tabela (seção 9)** — a diretriz classifica "quadros" explicitamente
   dentro da lista de tipos de ilustração (Seção 2.6), então título
   "Quadro N – ..." vai **acima** (mesma posição de figura/gráfico/
   mapa), igual às demais ilustrações. **Não confundir com o critério
   comum de "quadro é uma tabela com texto em vez de números" —
   aqui a distinção que importa é a de POSICIONAMENTO da legenda:
   quadro = regra de ilustração (acima), não regra de tabela.**

2. Identificação (palavra designativa + número de ordem em algarismos
   arábicos + título) na **parte superior** da ilustração
3. Título breve e claro, dispensando consulta ao texto e à fonte
4. Fonte consultada **abaixo**, na parte inferior — **elemento
   obrigatório mesmo que seja produção do próprio autor** (ex.: se for
   produção própria, indicar "Fonte: O autor (2024)." ou equivalente —
   a diretriz não dá um texto fixo para produção própria, só exige que
   a linha "Fonte:" sempre exista)
5. Formato exato da linha de fonte, conforme os modelos da própria
   diretriz: a palavra **"Fonte"** + dois pontos + **a citação
   autor-data (ou numérica) da obra**, terminada em ponto — ex.:
   `Fonte: Pestana, Ramos e Funaro (2010).` / `Fonte: Cardoso (2006,
   p. 26).` — ou seja, a citação dentro do "Fonte:" segue **as mesmas
   regras de formatação de citação** do restante do trabalho (seção 27
   ou 28, conforme o sistema adotado), não um formato à parte
6. Legenda, notas e outras informações necessárias (se houver) também
   abaixo, junto da fonte
7. Fonte tipográfica das legendas/fontes menor que a do texto
   (tamanho **10 ou 11**) — repete a regra da Seção 2.2/3
8. Referência completa da fonte deve constar em Referências
9. Ilustração inserida **o mais próximo possível** do trecho a que se
   refere

## 9. Tabelas (Seção 2.7, critérios IBGE 1993)

1. Toda tabela deve ter **significado próprio**, dispensando consulta
   ao texto, e estar o mais próximo possível do trecho a que se refere
2. Título precedido da palavra **"Tabela"** (apenas o T maiúsculo, não
   a palavra inteira em caixa alta), número de ordem em algarismos
   arábicos e um **hífen** — ex.: "Tabela 1 - ..."
3. Numeração pode ser consecutiva no documento todo OU por capítulo
   (nesse caso, precedida do número do capítulo e um ponto — ex.:
   "Tabela 4.1")
4. Título/identificação da tabela fica na **parte superior** — ⚠️ nota
   de rigor: a Seção 2.7 não repete a frase explícita "parte
   superior" que a Seção 2.6 usa para ilustrações; essa posição é
   inferida do **Modelo** (exemplo "Tabela 1 – Regime de trabalho..."
   da Seção 2.7, onde o título aparece visualmente acima da tabela e
   "Fonte:" abaixo) e reforçada pelo item b) da própria Seção 2.7,
   que descreve o título como algo que "deve ser precedido pela
   palavra Tabela [...]" sem indicar reposicionamento — confirmar
   contra o Modelo/PDF diretamente se restar dúvida
5. Posição preferencialmente **vertical**; se não houver espaço,
   horizontal com o título voltado para a margem esquerda da folha
6. Tabela que continua na página seguinte: **sem** traço horizontal
   inferior na primeira folha; cabeçalho repetido na folha seguinte;
   indicações **"continua"** (1ª folha), **"continuação"** (folhas do
   meio) e **"conclusão"** (última folha)
7. **Sem traços verticais** delimitando colunas
8. Traços horizontais superior e inferior ao cabeçalho **mais fortes**
   que os demais
9. Fontes consultadas e outras notas **após o traço inferior** da
   tabela, com o mesmo formato "Fonte: <citação autor-data ou
   numérica>." descrito na seção 8 para ilustrações — ex.: `Fonte:
   Cardoso (2006, p. 26).`

## 10. Paginação (Seção 2.2.2)

1. Todas as folhas contadas sequencialmente **a partir da folha de
   rosto**
2. Folhas pré-textuais: contadas, mas **não numeradas** (número não
   aparece impresso)
3. Numeração impressa **a partir da primeira folha da parte textual**
   (Introdução) — inclusive nas páginas de abertura de capítulo
4. Algarismos **arábicos**
5. **Formato digital**: número no **canto superior direito**
6. **Formato impresso**: número no canto superior direito do anverso e
   no canto superior **esquerdo** do verso
7. Mais de um volume: sequência única de numeração do primeiro ao
   último volume
8. Apêndices e anexos: paginação **contínua**, dando seguimento à do
   texto principal

## 11. Estrutura do trabalho e ordem dos elementos (Seção 3.1)

Ordem exata conforme a Figura 1 da diretriz (NBR 14724):

### Parte externa

1. Capa (**obrigatório**)
2. Lombada (opcional, só formato impresso)

### Parte interna — elementos pré-textuais

1. Folha de rosto (**obrigatório**)
2. Ficha catalográfica (**obrigatório** — verso da folha de rosto no
   formato impresso; logo após a folha de rosto no formato digital)
3. Errata (opcional — substituída pela "Versão Corrigida" quando
   esta é adotada; não usar os dois ao mesmo tempo)
4. Folha de avaliação/aprovação (**obrigatório**)
5. Dedicatória(s) (opcional)
6. Agradecimento(s) (opcional)
7. Epígrafe(s) (opcional)
8. Resumo na língua vernácula (**obrigatório**)
9. Resumo em língua estrangeira (**obrigatório**)
10. Lista de ilustrações (opcional)
11. Lista de tabelas (opcional)
12. Lista de abreviaturas e siglas (opcional)
13. Lista de símbolos (opcional)
14. Sumário (**obrigatório**) — **último** elemento pré-textual

### Elementos textuais

1. Introdução
2. Desenvolvimento
3. Conclusão

### Elementos pós-textuais

1. Referências (**obrigatório**)
2. Glossário (opcional)
3. Apêndice(s) (opcional)
4. Anexo(s) (opcional)
5. Índice(s) (opcional)

## 12. Capa (Seção 3.1.1.1)

1. N/A — padrão de encadernação (material, tipo, cor etc.) fica a
   critério da CPG da Unidade (nota de rodapé 3 da diretriz); não é
   uma regra fixa a auditar

Ordem exata das informações:

2. a) nome da instituição (**opcional**)
3. b) nome completo do autor
4. c) título — negrito, minúsculas exceto 1ª letra/nomes próprios
5. d) subtítulo (se houver) — precedido de dois pontos, negrito
6. e) número de volumes (se houver mais de um)
7. f) local (cidade)
8. g) ano de depósito (da entrega)
9. ⚠️ Posicionamento vertical na página: **não** há regra textual
   explícita na diretriz para isso — inferido dos 3 "Modelos" (Seção
   3.1.1.1): instituição (se houver) no topo, nome do autor logo
   abaixo, título centralizado na região média da página (com bastante
   espaço em branco acima e abaixo), local e ano no rodapé da página.
   Confirmar contra o PDF diretamente se restar dúvida — os "Modelos"
   são imagens, não texto, então a extração aqui é por inspeção visual

## 13. Lombada (Seção 3.1.1.2, opcional, só formato impresso)

1. a) nome completo do autor (abreviando prenomes se necessário),
   impresso longitudinalmente, legível do alto para o pé, conforme
   NBR 12225
2. b) título impresso da mesma forma; se necessário, abreviado pelas
   **cinco primeiras palavras significativas** seguidas de reticências
3. c) elementos alfanuméricos de identificação (ex.: "v. 2")

## 14. Folha de rosto — anverso (Seção 3.1.2.1.1)

Ordem exata das informações:

1. a) nome completo do autor
2. b) título — negrito, minúsculas exceto 1ª letra/nomes próprios
3. c) subtítulo (se houver) — precedido de dois pontos, negrito
4. d) indicação da versão (original ou corrigida) — nota: conforme
   Resolução CoPGr n° 6018/2011, Art. 6º, "será permitida a mudança
   do número de páginas da Tese ou Dissertação [na versão corrigida],
   porém, sem a alteração do título" (nota de rodapé 5 da diretriz)
5. e) número de volume (se houver mais de um)
6. f) natureza: tipo do trabalho (dissertação/tese) + objetivo + nome
   da instituição + área de concentração
7. g) nome do orientador e, se houver, coorientador — nota: casos de
   coorientação devem obedecer ao Capítulo IV, Seção III, Artigo 81
   da Resolução n° 7493/2018 (Regimento da Pós-Graduação da USP) (nota
   de rodapé 6 da diretriz)
8. h) local (cidade)
9. i) ano de depósito (da entrega)
10. ⚠️ Posicionamento vertical: idem à seção 12 — inferido dos
    "Modelos" (Seção 3.1.2.1.1): autor no topo, título/subtítulo/
    indicação de versão no centro, bloco "natureza + área +
    orientador" alinhado à direita a partir do meio da página (regra
    textual explícita, ver seção 4) posicionado abaixo do título, e
    local/ano no rodapé

11. N/A — caso de **titulação múltipla** (cotutela com instituição
    estrangeira): a folha de rosto deve ser complementada por título e
    resumo na língua estrangeira e em português (Resolução n° 7493/2018,
    Seção II, Art. 122, §3º), conforme Capítulo II, Seção II, Artigo
    116 do mesmo Regimento — só se aplica se o trabalho for de
    titulação múltipla; não é uma regra geral

## 15. Verso da folha de rosto / Ficha catalográfica (Seção 3.1.2.1.2)

1. Formato impresso: no **verso** da folha de rosto
2. Formato digital: logo **após** a folha de rosto (nota explícita da
   diretriz)
3. Contém: a) declaração de autorização de reprodução (texto e/ou
   licença Creative Commons); b) ficha catalográfica (elaborada pela
   biblioteca da Unidade)
4. Texto padrão de autorização (modelo da diretriz, ajustável): "Autorizo
   a reprodução e divulgação total ou parcial deste trabalho, por
   qualquer meio convencional ou eletrônico, para fins de estudo e
   pesquisa, desde que citada a fonte ou logotipo do Creative Commons."
5. ⚠️ A diretriz diz explicitamente que a ficha catalográfica em si é
   "a ser elaborada pela biblioteca da Unidade" — mas o **Modelo**
   (Seção 3.1.2.1.2) mostra a estrutura esperada, útil para conferir
   um placeholder/rascunho: cabeçalho "Catalogação na publicação
   Biblioteca [Unidade]"; entrada `SOBRENOME, Nome`; referência
   completa do trabalho (título : subtítulo / autor ; orientador,
   Nome. Local: Instituição, ano.); descrição física (ex.: "150 f. :
   il."); natureza (`Dissertação/Tese (Grau em Área) - Programa de
   Pós-Graduação em X, Unidade, Universidade de São Paulo, Local,
   ano`); lista numerada de assuntos/palavras-chave (`1. Assunto. 2.
   Assunto2. [...] I. Orientador, orient. II. Título.`); código
   **CDD** (Classificação Decimal de Dewey) ao final

## 16. Errata (Seção 3.1.2.1.3, opcional)

1. Lista de erros, precedidos por folha/linha onde ocorrem, seguidos
   da correção
2. Inserida logo após a folha de rosto
3. Contém a referência do próprio trabalho, para identificação
4. **Nota da diretriz: este elemento é substituído pela Versão
   Corrigida do trabalho** (não usar os dois simultaneamente)
5. Formato do Modelo (Seção 3.1.2.1.3): título "ERRATA" + referência
   completa do trabalho, seguido de uma tabela de 4 colunas: **Folha
   | Linha | Onde se lê | Leia-se**

## 17. Folha de avaliação ou aprovação (Seção 3.1.2.1.4, obrigatório)

1. a) nome completo do autor
2. b) título — minúsculas exceto 1ª letra/nomes próprios (sem menção
   explícita a negrito nesta seção)
3. c) subtítulo (se houver) — precedido de dois pontos
4. d) natureza (tipo + objetivo + instituição + área)
5. e) data de avaliação/aprovação
6. f) nome, titulação e instituição de cada membro da banca
   examinadora
7. Nota: campos de data/nome/titulação/instituição da banca ficam em
   branco até o momento da defesa
8. Nota: número de examinadores na banca fica a critério da CPG da
   Unidade (a diretriz não fixa um número)
9. Rótulos exatos de campo usados no Modelo (Seção 3.1.2.1.4): "Nome:"
   / "Título:" / "Aprovado em:" / "Banca Examinadora" / e, repetido
   para cada membro: "Prof. Dr." (ou "Profa. Dra.") / "Instituição:" /
   "Julgamento:"

## 18. Dedicatória(s) (Seção 3.1.2.1.5, opcional)

1. **NÃO** colocar o título "DEDICATÓRIA" (nota explícita da diretriz)
2. Folha distinta

## 19. Agradecimento(s) (Seção 3.1.2.1.6, opcional)

1. Título "AGRADECIMENTOS" — sem indicativo numérico, centralizado
   (ver seção 5)
2. Se houve financiamento **CAPES**: incluir obrigatoriamente o texto:
   > "O presente trabalho foi realizado com apoio da Coordenação de
   > Aperfeiçoamento de Pessoal de Nível Superior - Brasil (CAPES) -
   > Código de Financiamento 001."
   (ou a versão em inglês equivalente, citada na diretriz), conforme
   Portaria CAPES n. 206/2018, Art. 3º
3. Se houve financiamento **FAPESP**: incluir a frase "processo n.
   aaaa/nnnnn-d, Fundação de Amparo à Pesquisa do Estado de São Paulo
   (FAPESP)" (ou "grant n. ...")

## 20. Epígrafe(s) (Seção 3.1.2.1.7, opcional)

1. **NÃO** colocar o título "EPÍGRAFE" (nota explícita da diretriz)
2. É uma citação direta — a fonte **deve** constar na lista de
   Referências
3. Pode também haver epígrafes nas folhas de abertura das seções
   primárias

## 21. Resumo na língua portuguesa (Seção 3.1.2.1.8, obrigatório)

1. Parágrafo **único**
2. Entre **150 e 500 palavras**
3. Precedido pela referência completa do próprio documento
4. "Palavras-chave" logo abaixo, precedida de dois pontos, termos
   separados por ponto e finalizados também por ponto
5. Termos preferencialmente do Vocabulário Controlado SIBiX da USP

## 22. Resumo em língua estrangeira / Abstract (Seção 3.1.2.1.9, obrigatório)

1. Mesmas características do resumo em português
2. Obrigatório em português **e** inglês (Regimento Pós-Graduação USP,
   Art. 84) — outro idioma só em casos excepcionais, a critério da CPG

## 23. Listas (Seção 3.1.2.1.10, opcionais)

1. Mesma ordem de aparição no texto
2. Cada item com nome específico + número da folha/página
   correspondente
3. Recomendável lista própria por tipo de ilustração (desenhos,
   fluxogramas, fotografias, gráficos, mapas, organogramas, plantas,
   **quadros**, retratos etc.)
4. Lista de abreviaturas e siglas: relação alfabética + forma por
   extenso
5. Lista de símbolos: mesma ordem do texto, símbolo + significado
6. Nota: recomenda-se montar cada lista a partir de **5 itens** do
   mesmo tipo

## 24. Sumário (Seção 3.1.2.1.11, obrigatório, NBR 6027)

1. Enumeração das divisões/seções/partes do trabalho
2. **Mesma ordem e grafia** em que aparecem no texto
3. Acompanhado do número da folha/página correspondente
4. Mesmo destaque tipográfico usado no texto (ver seção 5) — se o
   capítulo é negrito/maiúsculo/itálico no corpo do texto, a entrada
   correspondente no Sumário repete o mesmo destaque
5. Tamanho de fonte das entradas do Sumário: a diretriz **não** lista
   o Sumário entre as exceções de fonte 10/11 da Seção 2.2 (essa lista
   é: citações >3 linhas, notas de rodapé, paginação, ficha
   catalográfica, legendas e fontes de ilustrações/tabelas) — logo,
   por omissão, o Sumário segue a regra geral de **fonte tamanho 12**
   do texto corrente, na mesma família/tamanho usado nos títulos que
   ele reproduz (não há tamanho reduzido específico para o Sumário)
6. Mais de um volume: cada volume contém o sumário **completo** do
   trabalho
7. Não confundir com Índice (seção 35) nem com as Listas (seção 23)

## 25. Elementos textuais (Seção 3.1.2.2)

1. Introdução: delimitação do assunto, objetivos da pesquisa
2. Desenvolvimento: exposição ordenada e pormenorizada; divisão em
   seções/subseções a critério do Programa/método (nota da diretriz:
   "a apresentação do desenvolvimento fica a critério do Programa de
   Pós-Graduação da Unidade")
3. Conclusão: conteúdo correspondente aos objetivos/hipóteses
   propostos

## 26. Referências (Seção 3.1.2.3.1, obrigatório, NBR 6023)

1. Todos os documentos citados no texto devem constar nas Referências,
   e vice-versa (correspondência total)
2. Ordenação: **alfabética** se sistema autor-data; **ordem de
   citação no texto** se sistema numérico (Seção 7, ver seções 27-28)
3. Sistema alfabético: ordenação **letra por letra** (não palavra por
   palavra) — entrada sistematicamente pelo sobrenome do autor; na
   ausência de autor (pessoa ou entidade), pelo título (Seção 7.1)
4. Sistema numérico: lista de referências segue a **mesma ordem
   numérica crescente** das chamadas no texto (Seção 7.2)
5. Indicar em nota de rodapé a norma utilizada para elaboração das
   referências
6. Ver seções 26.1-26.8 abaixo para o detalhamento por tipo de
   documento (Seções 6.1-6.6, 8 da diretriz) — normalmente delegado ao
   estilo de citação (`abntex2cite`/BibTeX), mas listado aqui para
   validação item a item

### 26.1 Monografias — regra geral (Seção 6.1)

Livros, folhetos, guias, catálogos, folderes, dicionários, trabalhos
acadêmicos.

1. Elementos essenciais: autoria, título, subtítulo (se houver),
   edição (a partir da **2ª edição**), local de publicação, editora,
   ano de publicação
2. Elementos complementares: responsabilidade (tradutor, revisor,
   ilustrador etc.), paginação, série, notas, ISBN
3. Prenome do autor abreviado OU por extenso — mas **padronizado em
   toda a listagem** (não misturar formas na mesma lista de
   referências)

### 26.2 Monografia no todo — por tipo de autoria (Seção 6.1.1)

1. 1 autor: `SOBRENOME, Nome. Título. Local: Editora, ano.`
2. 2 autores: sobrenomes separados por **ponto-e-vírgula** na entrada
   (ex.: `VICECONTI, P.; NEVES, S.`)
3. 3 autores: mesma lógica (ponto-e-vírgula entre os 3)
4. 4+ autores: **todos** os autores OU primeiro autor + **"et al."**
   em itálico (Nota da diretriz: "convém indicar todos"; permite-se
   abreviar) — uniforme em todo o documento
5. Responsabilidade pelo conjunto da obra (editor/organizador/
   coordenador/compilador): sigla entre parênteses após o nome —
   `(org.)`, `(ed.)`, `(coord.)`, `(comp.)`
6. Outros tipos de responsabilidade (tradutor, prefaciador, ilustrador)
   — **opcional**, indicado após o título (ex.: "Tradução: Nome",
   "Prefácio: Nome", "Ilustrações: Nome")
7. Autor entidade (órgão governamental, empresa, associação etc.):
   entrada pelo **nome da entidade** (por extenso ou sigla conhecida),
   **precedido do nome do órgão superior** ou da jurisdição geográfica
   a que pertence
8. Duplicidade de nomes de entidade: acrescentar a **unidade
   geográfica** entre parênteses após o nome (ex.: `BIBLIOTECA
   NACIONAL (Brasil)`)
9. Autoria desconhecida: entrada pela **primeira palavra do título**,
   em maiúsculas, seguida do restante do título
10. Autor com mais de uma obra referenciada: listar cada obra em
    entrada própria, repetindo o nome do autor em cada uma
11. Mais de um volume: indicar `v.` + número após a editora/ano (ex.:
    "2 v." ou "v. 1")
12. Série: nome da série entre parênteses ao final da referência
13. Trabalhos acadêmicos (TCC/dissertação/tese): formato `Ano. Natureza
    (Grau em Área) – Unidade, Instituição, Local, ano.` — ex.:
    "Dissertação (Mestrado em Educação) – Faculdade de Educação,
    Universidade de São Paulo, São Paulo, 2018."

### 26.3 Parte de monografia (Seção 6.1.2)

1. Formato: `AUTOR DA PARTE. Título da parte. In: AUTOR DA OBRA. Título
   da obra. Local: Editora, ano. p. X-Y.`
2. Documentos disponíveis online: acrescentar elementos que ajudem a
   localizar (DOI, "Disponível em:", "Acesso em:")

### 26.4 Trabalho apresentado em evento (Seção 6.1.3.1)

1. Formato: `AUTOR. Título do trabalho. In: NOME DO EVENTO, número.,
   ano, local. Título dos Anais [...] ou Proceedings [...]. Local:
   Editora, ano. p. X-Y.`

### 26.5 Publicações periódicas (Seção 6.2)

1. Artigo de revista: `AUTOR. Título do artigo. Nome da revista,
   Local, v. X, n. Y, p. A-B, mês/ano.` (+ DOI/Disponível em/Acesso em
   se eletrônico)
2. Artigo **ahead of print**: **omitir** volume, número e página (só
   são divulgados quando a edição é concluída) — indicar "Ahead of
   print" no lugar
3. Artigo/matéria de jornal sem autor: entrada pela **primeira palavra
   do título em maiúsculas** — ex.: `A FLOR prometida. Folha de S.
   Paulo, ...`
4. Artigo/matéria de jornal: inclui ano do jornal, número da edição,
   caderno/seção (se houver), página, data completa (dia mês ano)

### 26.6 Patentes (Seção 6.3)

1. Inventor, título, classificação internacional (Int. Cl.), número
   do documento de patente, data de **depósito** e, se houver, de
   **concessão**

### 26.7 Documentos jurídicos (Seção 6.4)

1. Elementos essenciais: jurisdição (ou cabeçalho da entidade, para
   normas), título, numeração, data, dados de publicação
2. Elementos complementares: notas explicativas
3. Constituições e emendas: entre o nome da jurisdição e o título,
   acrescentar a palavra **"Constituição"** seguida do ano de
   promulgação entre parênteses — ex.: `BRASIL. [Constituição
   (1988)]. Constituição da República Federativa do Brasil. ...`
4. Legislação: compreende Constituição, emendas constitucionais, leis
   complementares/ordinárias, medidas provisórias, decretos,
   resoluções do Senado, e normas de entidades públicas/privadas
   (atos normativos, portarias, resoluções, instruções normativas
   etc.)
5. Jurisprudência: súmulas, enunciados, acórdãos, sentenças e demais
   decisões judiciais — indicar o órgão julgador e a fonte de
   publicação (ex.: "Lex: jurisprudência do STJ...")
6. Atos administrativos normativos: mesma lógica de legislação
   (ato normativo, aviso, circular, contrato, decreto, deliberação,
   despacho, edital, estatuto, instrução normativa, ofício, ordem de
   serviço, parecer, portaria, regimento, regulamento, resolução)

### 26.8 Materiais especiais e documentos eletrônicos (Seções 6.5-6.6)

1. Materiais especiais (filmes, gravações de vídeo/som, esculturas,
   maquetes, objetos de museu, jogos, modelos, protótipos): descrever
   com elementos específicos do tipo (ex.: filme — direção, produção,
   intérpretes, roteiro, formato/duração/cor)
2. Documentos cartográficos (mapa, atlas, globo, foto aérea, imagem de
   satélite): incluir escala quando houver (ex.: "Escala 1:600.000")
3. Documentos sonoros (discos, CD, audiolivros): incluir intérprete,
   duração, formato/rotação
4. Partituras: incluir instrumento e número de páginas
5. Bula de medicamento: nome comercial + princípio ativo + fabricante
   \+ ano + "Bula de remédio"
6. Documentos eletrônicos (bases de dados, listas de discussão,
   software, redes sociais, mensagens eletrônicas): incluir versão
   (para software), rede social e usuário/perfil (para posts), e
   **sempre** "Disponível em:" + "Acesso em:" quando aplicável
7. Todo documento consultado online: acrescentar DOI (se houver),
   "Disponível em: <URL>." e "Acesso em: <dia mês. ano>." — mês
   abreviado conforme seção 26.10

### 26.9 Notas gerais de formatação de referências (Seção 8)

1. Indicação de edição: a partir da **2ª edição**, no **idioma da
   publicação** — abreviações variam por idioma (ex.: português "2.
   ed."; inglês "2nd ed."; francês "2ème ed."; alemão "2 aufl.";
   italiano "2a ed.")
2. Local não identificável: usar `[S. l.]` (*sine loco*, abreviado,
   itálico, entre colchetes)
3. Cidade não indicada no documento mas identificável por outra fonte:
   indicar entre colchetes — ex.: `[São Paulo]`
4. Homônimos de cidade: acrescentar a **sigla do estado** — ex.:
   "Viçosa, MG" (para diferenciar de Viçosa, AL / Viçosa, RN)
5. Editora não identificada: usar `[s. n.]` (*sine nomine*, abreviado,
   itálico, entre colchetes)
6. Local **e** editora não identificados: `[S. l.: s. n.]`
7. Data de publicação/distribuição/copyright não identificada: usar
   data aproximada entre colchetes, seguindo a convenção:
   `[1989]` data certa não indicada na publicação /
   `[1969?]` data provável /
   `[1974 ou 1975]` um ano ou outro /
   `[entre 1904 e 1911]` intervalo menor que 20 anos /
   `[ca. 1980]` data aproximada /
   `[197-]` década certa /
   `[19--]` século certo /
   `[18--?]` século provável
8. Meses em publicações periódicas: sempre **abreviados**, conforme
   NBR 6023 — tabela por idioma na diretriz (ex. português: jan., fev.,
   mar., abr., maio, jun., jul., ago., set., out., nov., dez. — "maio"
   não é abreviado)

## 27. Sistema de citação — alfabético (autor-data) (Seção 5.1)

**Este é o "formato de fazer citação" adotado pelo template** (via
`abntex2cite` no modo `[alf]` — ver `thesis-toolkit/latex/packages.tex`). Formato
literal, com exemplos tirados diretamente da diretriz:

1. Um autor, dentro de parênteses: `(Pereira, 2013)` — sobrenome +
   vírgula + ano, sem "e"/"&"
2. Um autor, fora de parênteses (citação narrativa): `Pereira (2013)
   mostrou que [...]` — sobrenome seguido do ano entre parênteses
3. Sobrenome do autor (ou entidade) + data + página (citação direta,
   se houver), entre parênteses — ex.: `(Cardoso, 2006, p. 26)`
4. Sem indicação de autoria: primeira palavra do título + reticências
   \+ data + página
5. Chamadas por sobrenome/instituição/título em letras
   **maiúsculas e minúsculas** (não all-caps) dentro ou fora de
   parênteses
6. Dois autores, dentro de parênteses: `(Ramos; Pestana, 2014)` —
   **ponto-e-vírgula** entre os sobrenomes
7. Dois autores, fora de parênteses: `Ramos e Pestana (2014)` —
   partícula **"e"** entre os sobrenomes
8. Três autores: mesma lógica — ponto-e-vírgula entre parênteses
   (`Oliveira; Ferreira; Mascarenhas, 2013`), vírgula + "e" fora de
   parênteses (`Oliveira, Ferreira e Mascarenhas (2013)`)
9. Quatro ou mais autores: todos os sobrenomes, OU primeiro autor +
   **"et al."** em itálico (ex.: `Sena et al. (2012)` /
   `(Sena et al., 2012)`) — uniforme em todo o documento, tanto no
   texto quanto nas Referências
10. Mesmo autor, mesmo ano: acrescentar letra minúscula após o ano, sem
    espaço (ex.: 2013a, 2013b)
11. Mesmo sobrenome + mesmo ano, autores diferentes: acrescentar
    iniciais dos prenomes
12. Ainda coincidente: usar prenomes completos
13. Autoria desconhecida: primeira palavra do título + [...] + ano
14. Entidades coletivas: citar pela forma exata usada na Referência
15. Vários trabalhos do mesmo autor: ordem cronológica, separados por
    vírgula
16. Vários trabalhos de autores diferentes: ordem alfabética; ponto-e-
    vírgula entre parênteses, vírgula + "e" fora de parênteses

## 28. Sistema de citação — numérico (Seção 5.2)

1. Numeração única e consecutiva, algarismos arábicos, remetendo às
   Referências na mesma ordem do texto
2. Entre parênteses (alinhada ao texto) ou sobrescrita, antes da
   pontuação que fecha a frase
3. Numeração **não** reinicia a cada página
4. **Incompatível com notas de rodapé de qualquer natureza** — se
   houver notas de rodapé no trabalho, não usar o sistema numérico

## 29. Citações — regras gerais (Seção 4)

1. Citação direta ≤ 3 linhas: incorporada ao parágrafo, entre aspas
   duplas (aspas simples para citação dentro de citação)
2. Citação direta: indicação de página é **obrigatória**, se houver
3. Citação direta > 3 linhas: recuo 4 cm da margem esquerda, fonte
   menor (10 ou 11), **sem aspas** (repetido dos seções 3-4)
4. Citação indireta: sem aspas; número de página opcional
5. Citação de citação (apud): sobrenome do autor não consultado + data
   \+ "apud" (itálico) + sobrenome do autor consultado + data + página;
   só usar quando o original não pôde ser recuperado
6. Fontes informais (palestras, comunicações não publicadas): indicar
   no texto ou em nota
7. Citação de website: endereço eletrônico só nas Referências, nunca
   inline no texto
8. Destaques (grifo/negrito/itálico): indicar "(grifo nosso)" entre
   parênteses logo após a data, na citação
9. Supressões: reticências dentro de colchetes "[...]", em qualquer
   posição (início/meio/fim)
10. Tradução do próprio autor: acrescentar "tradução nossa" ou
    "tradução própria" entre parênteses após a citação

## 30. Notas de rodapé (Seção 4.7)

1. Numeração consecutiva, sobrescrita, **por capítulo ou parte** (não
   reinicia a cada folha)
2. Presença de referência em nota de rodapé **não dispensa** sua
   inclusão nas Referências finais
3. Incompatível com o sistema numérico de citação (ver seção 28)

## 31. Expressões latinas (Seção 4.8)

1. Primeira citação de uma obra: referência completa; subsequentes
   podem ser abreviadas
2. "idem", "ibidem", "opus citatum", "passim" só podem ser usadas na
   **mesma página/folha** da citação a que se referem
3. **Sem** destaque tipográfico ao usar expressões latinas
4. Expressões latinas **só em nota de rodapé**, exceto "apud", que
   pode aparecer também no texto
5. Recomendação geral: evitar o uso de expressões latinas quando
   possível

## 32. Apêndice(s) (Seção 3.1.2.3.3, opcional)

1. Identificados por **letras maiúsculas consecutivas** + hífen +
   título — ex.: "APÊNDICE A - Título"
2. Esgotadas as 26 letras: usar letras maiúsculas dobradas
   (excepcionalmente)
3. Paginação **contínua**, seguindo o texto principal

## 33. Anexo(s) (Seção 3.1.2.3.4, opcional)

1. Mesmas regras do Apêndice: letras maiúsculas consecutivas + hífen +
   título; letras dobradas se esgotado o alfabeto; paginação contínua
2. Diferença de conteúdo (não de formatação): anexo é documento **não**
   elaborado pelo autor (comprovação/fundamentação/ilustração); apêndice
   **é** elaborado pelo autor

## 34. Glossário (Seção 3.1.2.3.2, opcional)

1. Lista alfabética de palavras/expressões técnicas de uso restrito ou
   pouco conhecidas, com as respectivas definições

## 35. Índice(s) (Seção 3.1.2.3.5, opcional)

1. Lista de palavras/frases ordenadas alfabética ou sistematicamente
   (classes, numérica, cronológica), remetendo a informações no texto
2. Paginação contínua, seguindo o texto principal
3. Não confundir com Sumário (seção 24) nem com as Listas (seção 23)

---

## Notas finais

- A diretriz **não** especifica: família de fonte, tamanho de fonte de
  títulos de capítulo/seção/subseção, nem alinhamento de "natureza"
  específico além da regra do seção 4. Onde a diretriz é omissa, qualquer
  escolha consistente do template é aceitável — não é uma não-conformidade.
- A diretriz define duas variantes formais — **formato impresso** e
  **formato digital** — com regras diferentes de margem (espelhada vs.
  fixa) e de posição do número de página (verso vs. sempre à direita).
  Confirmar qual das duas o template está seguindo antes de auditar
  margens/paginação.
- Seções 6 e 7 da diretriz (Modelos de Referências / Ordenação das
  Referências) contêm um detalhamento extenso, por tipo de documento, de
  como formatar cada entrada bibliográfica (livro, artigo, patente,
  legislação, mapa, partitura, bula de medicamento, etc.) — não replicado
  item a item neste checklist por ser conteúdo de estilo bibliográfico,
  delegável ao sistema de citação (`abntex2cite`/BibTeX), não de leiaute
  visual do documento.
