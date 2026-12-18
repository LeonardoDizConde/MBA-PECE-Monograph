# Feito

- o organizador deve sugerir uma junção entre as falas, fazer ele passar 1 a 1 com sugestões. -ok
- colocar métricas excel, pensar no cálculo por atividade vs por agente (fazer a conta por maior tempo) -ok
- remover MBA, USP, PECE -ok

# A fazer

Itens da revisão do orientador (PDF 2026-11-17-183333-rev) e notas próprias, por capítulo. Cada item tem 6 possibilidades de correção; escolher uma ou combinar.

## Cap. 1 – Introdução (`Introduction.tex`)

- [ ] **Objetivo (l. 55-58)**: o orientador reescreveu a frase: "Os agentes assumem o lugar dos membros ativos da oficina, permitindo a execução por pessoas que não têm na equipe todas as visões e conhecimentos que o produto pede".
  1. Usar a frase dele como está, só corrigindo "tem" para "têm", no lugar das duas frases atuais.
  2. Juntar a frase dele com a anterior: "O objetivo principal deste trabalho é propor um método para conduzir o Lean Inception com o apoio de LLMs, em que os agentes assumem o lugar dos membros ativos da oficina, permitindo…".
  3. Usar a frase dele e trocar "pessoas" por "facilitadores" ou "quem conduz a oficina", para ligar ao papel do facilitador definido no cap. 4.
  4. Usar a frase dele e mudar "não têm na equipe" para "não contam com uma equipe que reúna", deixando claro que falta a equipe, e não uma pessoa (casa com a nova justificativa).
  5. Usar a frase dele e emendar na seguinte: "…que o produto pede, cabendo a um humano revisar tudo o que os agentes produzem".
  6. Usar a frase dele e trocar "visões e conhecimentos" por "visões de negócio, de usuário e técnica", os três pilares que o método usa na preparação.

- [ ] **Objetivo (l. 69-71)**: a comparação com o sistema da Anthropic parece distante.
  1. Tirar "Ele e o sistema da Anthropic~\cite{anthropic2025}" e deixar só Leão et al.: "Esse trabalho difere deste em modelo e em escopo, e por isso serve de alerta, e não de evidência, sobre o que ocorrerá aqui."
  2. Tirar a frase toda sobre "diferem em modelo e em escopo" e manter só que Leão et al. apontaram inconsistências, o que justifica a revisão humana.
  3. Trocar a Anthropic por uma fonte sobre alucinação ou limitações de LLMs, já citada na 2.2.3 Limitações, que sustenta o "alerta" melhor do que um sistema de pesquisa.
  4. Mover a menção à Anthropic para a 2.2 (onde o sistema multiagente já é descrito) e deixar a Introdução só com o trabalho relacionado.
  5. Reescrever o parágrafo como expectativa do trabalho: "Não se espera uma concepção perfeita, pois o único trabalho relacionado (Leão et al.) já apontou inconsistências…", sem comparar escopos.
  6. Manter a ideia de que os resultados de outros trabalhos não se transferem, mas sem nomear sistemas: "Trabalhos com outros modelos e escopos servem de alerta, e não de evidência…".

- [ ] **1.2 (l. 76)**: título no singular.
  1. `\section{Justificativa}`.
  2. Conferir se o sumário e algum `\ref` dependem do título antigo.
  3. Se a seção tiver mais de um argumento depois da reescrita, cuidar para que todos fiquem no mesmo fio, para justificar o singular.
  4. Conferir se outros títulos do cap. 1 estão no plural sem necessidade (ex.: "Objetivos").
  5. Conferir o modelo da PECE para ver se ele usa "Justificativa" como título padrão, e seguir igual.
  6. Adicionar um `\label{sec:justificativa}` aproveitando a mudança, para poder remeter a ela no cap. 4.

- [ ] **1.2 (l. 78-93)**: a justificativa dá a entender que um agente cobre uma pessoa que faltou, mas o método troca todos os membros por agentes.
  1. Mudar o argumento para "falta a equipe completa": o Lean Inception pede cerca de 12 pessoas com visões de negócio, usuário e técnica (Seção 2.1), e muitas equipes não conseguem reunir isso.
  2. Dar exemplos de quem não tem essa equipe: uma startup no início, uma equipe pequena de TI, uma pessoa sozinha com uma ideia, um time interno sem área de produto.
  3. Ampliar o exemplo do blockchain: a equipe não tem quem entenda de blockchain, de regulação nem de UX, e por isso o método simula a equipe toda, e não só a pessoa que falta.
  4. Tirar o caso "a pessoa existe, mas está ocupada", que é o que leva à leitura de trocar 1 por 1, e mandar o modelo híbrido (pessoas + agentes) para Trabalhos Futuros, onde ele já está.
  5. Justificar pelo custo e pelo tempo: uma semana com 12 pessoas é cara; o método permite uma primeira concepção com uma pessoa e agentes, antes de reunir a equipe.
  6. Ajustar o parágrafo de Leão et al. (l. 87-93): o avanço não é só cobrir todas as atividades, mas substituir a equipe toda por vários perfis que se criticam, em vez de um único designer de UI/UX.

## Cap. 2 – Revisão Bibliográfica (`LiteratureReview.tex`)

- [ ] **2.2 (l. 297-299)**: o orientador perguntou "Você leu esse texto?" sobre SCHLUNTZ; ZHANG (2024), chave `anthropic2024` ("Building effective agents").
  - Conferido em 2026-12-03: a fonte sustenta a frase. Na seção "What are agents?": "Workflows are systems where LLMs and tools are orchestrated through predefined code paths." / "Agents, on the other hand, are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks." Autores "Erik S. and Barry Zhang", publicado em 19 dez. 2024 (bate com o `ref.bib`). O post não fala de vários agentes combinados (o mais perto é o padrão orquestrador-trabalhadores), então a frase seguinte ("Vários agentes podem ser combinados…") precisa de outra fonte (anthropic2025 ou du2023). O post avisa que o cenário de ferramentas mudou desde dez. 2024.
  1. Ler o post (https://www.anthropic.com/research/building-effective-agents) e conferir se a distinção entre agente e fluxo de trabalho está lá como o texto diz.
  2. Aproximar a frase da definição do post: nos fluxos de trabalho, LLMs e ferramentas seguem caminhos de código predefinidos; nos agentes, a LLM dirige o próprio processo e o uso de ferramentas.
  3. Incluir uma citação direta curta (traduzida, com a página ou a seção), para mostrar que a fonte foi lida.
  4. Acrescentar o que mais o post traz e se liga ao método, como os padrões de fluxo (orquestrador-trabalhadores, avaliador-otimizador), que se parecem com o ciclo crítica-revisão.
  5. Se a fonte não sustentar bem a afirmação, trocar por um artigo acadêmico sobre agentes com LLM (ex.: um survey de agentes) e deixar o post como complemento.
  6. Conferir a referência no `ref.bib`: autores, título, data, URL e data de acesso, e se o padrão é o mesmo das outras fontes da web.

## Cap. 3 – Trabalhos Relacionados (`RelatedWork.tex`)

- [ ] **Tirar os títulos 3.1 e 3.2 (l. 8 e 53)**: ficaram burocráticos.
  1. Apagar os dois `\section` e deixar o capítulo como texto corrido.
  2. Apagar os títulos e usar frases de transição no começo de cada bloco ("O processo proposto por Leão et al. …", "Em relação a este trabalho, …").
  3. Juntar o capítulo 3 à revisão bibliográfica, como uma última seção da 2 ("Trabalho relacionado"), já que é um estudo só.
  4. Manter o capítulo, mas reduzir o texto: o estudo cabe em três ou quatro parágrafos sem títulos.
  5. Trocar os títulos por parágrafos com tópico em negrito (`\paragraph{}`), se ainda quiser algum marco visual.
  6. Conferir se há `\ref` para essas seções em outros capítulos e trocar por `\ref{cap:trabalhos-relacionados}`.

- [ ] **Leão et al. (l. 10)**: citar com o nome dos autores.
  1. Trocar "Os autores propõem…" por "\citeonline{leao2024} propõem…".
  2. Citar no começo do capítulo e, depois, usar "os autores" só quando já estiver claro de quem se fala.
  3. Usar a forma "Leão et al. (2024)" também no texto que hoje está no título da seção, que vai sair.
  4. Conferir se `\citeonline` gera "Leão et al. (2024)" no padrão ABNT do template.
  5. Padronizar em todo o trabalho: sempre `\citeonline{leao2024}` quando o nome fizer parte da frase.
  6. Conferir no `ref.bib` se o nome está com acento certo (Leão) e se gera "et al." com três autores ou mais.

- [ ] **Padrões Context Manager, Template, Persona (l. 18-24)**: não está claro o que são.
  1. Explicar, na primeira vez, que são padrões de prompt, ou seja, soluções reutilizáveis para escrever prompts, e citar a fonte de onde Leão et al. os tiraram. Conferir no artigo; deve ser o catálogo de White et al. (2023).
  2. Descrever cada padrão em uma frase: Context Manager restringe o contexto, Template define o formato da saída, Persona faz o modelo assumir um papel.
  3. Pôr uma tabela curta: padrão, o que faz, onde Leão et al. o usam, onde o método o usa.
  4. Explicar também Reflexion e Chain of Thought (l. 27-29), que aparecem sem definição.
  5. Levar a definição de padrão de prompt para a revisão bibliográfica (2.2) e no cap. 3 só remeter a ela.
  6. Tirar os nomes dos padrões e descrever só o que cada atividade faz. É a opção mais simples, mas perde a ligação com os perfis e com a estrutura dos prompts do método.

- [ ] **3.2 (l. 53-66)**: tirar a seção e dizer direto no texto a diferença entre este trabalho e o de Leão et al.
  1. Fechar o capítulo com um parágrafo, depois das limitações (l. 46-50), que compare os dois: uma atividade x toda a agenda; um perfil x vários perfis que se criticam; ChatGPT 3.5 x Claude; similaridade de cosseno x comparação com o esperado pelo livro.
  2. Usar uma tabela comparativa (Leão et al. x este trabalho) no lugar do texto da 3.2.
  3. Escrever a diferença como continuação da sugestão dos autores: "Os autores sugerem aplicar a abordagem a outras atividades; este trabalho faz isso e, além disso, …".
  4. Juntar o que foi aproveitado (Persona, Context Manager, Template, revisão humana) na mesma frase da diferença, sem lista numerada.
  5. Tirar a parte "o que aproveita" do cap. 3 e deixar só na 4.1 (l. 41-45), que já diz o mesmo; no cap. 3 fica só a diferença.
  6. Inverter: deixar a diferença na 4.1 e, no cap. 3, uma única frase que remete a ela.

## Cap. 4 – Método Proposto (`Methodology.tex`)

- [ ] **4.1 (l. 10)**: "escopo… é de uma equipe".
  1. "O escopo deste trabalho é uma equipe que não tem todas as visões, aptidões e conhecimentos para conceber um produto."
  2. "Este trabalho se aplica a uma equipe que não tem…".
  3. "O método se destina a uma equipe que não reúne…".
  4. "O escopo é o de uma equipe que…", seguindo a anotação ao pé da letra.
  5. Alinhar com a nova justificativa: "O escopo deste trabalho é uma equipe que não consegue reunir todas as visões que o Lean Inception pede…".
  6. Procurar outros "equipes" no plural no cap. 4 e padronizar no singular.

- [ ] **4.2 (l. 50-55)**: "não fazem sentido" ficou forte.
  1. "O kick-off e o showcase foram retirados."
  2. "O kick-off e o showcase foram retirados, porque…" e manter a explicação só aqui, tirando a da 4.1 (l. 17-18).
  3. Manter a explicação só na 4.1 e, na 4.2, só remeter: "Como visto na Seção 4.1, o kick-off e o showcase foram retirados".
  4. "O kick-off e o showcase não se aplicam a uma oficina sem pessoas e foram retirados."
  5. "O kick-off e o showcase ficam fora do método", com a explicação em nota de rodapé.
  6. Dizer o que ocupa o lugar deles: "foram retirados; o produto é apresentado à LLM na preparação, e os resultados ficam nos documentos de cada atividade".

- [ ] **4.3.1 (l. 95-98)**: "regra do livro".
  1. Trocar por "regra do Lean Inception" e dizer qual é: "a regra de decisão da atividade, quando houver, como a votação ou as regras do sequenciador de funcionalidades".
  2. Listar, em nota de rodapé, as atividades que têm regra e qual é cada uma.
  3. Remeter às seções da 2.1 que descrevem as regras (ex.: 2.1.3.9 Sequenciador).
  4. Pôr as regras em uma tabela (atividade x regra de decisão) no cap. 4 ou no cap. 5.
  5. Usar a mesma redação do prompt do organizador (`07-organizer-agent.md`, l. 15), para o texto e o prompt baterem.
  6. Explicar o que o organizador faz quando não há regra: marca o conflito e deixa a escolha para o facilitador.

- [ ] **4.3.2 (l. 113)**: "pontos legais" é ambíguo. O sentido é jurídico (normas, obrigações), como no prompt de preparação.
  1. "pontos jurídicos e artigos sobre o tema".
  2. "normas, leis e artigos sobre o tema".
  3. "aspectos regulatórios e artigos sobre o tema".
  4. "a legislação aplicável (como a LGPD) e artigos sobre o tema", com um exemplo concreto.
  5. "obrigações legais e regulatórias e artigos sobre o tema".
  6. Fazer a mesma troca no `00-team-preparation.md` (l. 185 e onde mais aparecer), para o prompt e o texto baterem.

- [ ] **4.3.2, passo 6 (l. 132-134)**: "em um documento". O orientador pergunta se é um arquivo .md e se há template.
  1. "registra cada membro em um arquivo Markdown (.md)".
  2. Dizer que o formato vem do prompt de preparação (`00-team-preparation.md`, "Formato da saída"), que funciona como template.
  3. Listar os campos do perfil: cargo, pilar, senioridade, experiência com empresas e projetos, especialidades e contexto de decisão.
  4. Remeter ao repositório (`src/.agents/`), com link em nota de rodapé, para os perfis gerados.
  5. Pôr um perfil como exemplo no apêndice (ex.: `src/.agents/po-marina-quintela.md`), que também pode ser o único .md do Apêndice A.
  6. Explicar por que é um arquivo: o mesmo perfil é anexado ao prompt de cada atividade, e assim cada agente se mantém no seu contexto.

- [ ] **4.3.3.1 (l. 156-170)**: a escala de avaliação não está no BPMN. O orientador sugeriu juntar o conteúdo da 4.3.3.1 ao texto da 4.3.3, antes da frase "As subseções seguintes descrevem a escala usada nas revisões e cada etapa".
  1. Apagar `\subsubsection{Escala de avaliação pela visão do agente}` e levar o parágrafo para logo depois de "Cada atividade da agenda segue o ciclo de nove etapas da Figura…", antes da frase das subseções.
  2. Trocar a frase por "As subseções seguintes descrevem cada etapa", porque a escala deixa de ser subseção.
  3. Pôr o parágrafo da escala antes da figura, para que o leitor conheça a escala antes de ver o BPMN.
  4. Mostrar os três níveis da escala (segue, segue parcialmente, não segue) em uma tabela com a consequência de cada um (segue, ajuste, nova geração).
  5. Mover `\label{sec:escala-visao}` para a `\subsection{Execução de cada atividade}` e conferir os `\ref{sec:escala-visao}` em outros capítulos (ex.: cap. 6).
  6. Conferir a numeração: as etapas passam a ser 4.3.3.1 a 4.3.3.9, iguais às etapas 01 a 09 do BPMN. Se quiser, citar o número da seção no rótulo de cada etapa da figura.

- [ ] **4.3.3.10, Etapa 09 (l. 245)**: "o Lean Inception está concluído", e não "a concepção".
  1. "Se não, o Lean Inception está concluído."
  2. "Se não, a última atividade foi feita e o Lean Inception está concluído."
  3. "Se não, o Lean Inception está concluído, e o resultado da última atividade (o canvas MVP) é o resultado final."
  4. Procurar outros "concepção" no sentido da oficina inteira e padronizar como "Lean Inception".
  5. Manter "concepção" só quando o sentido for o do produto (ex.: "a concepção de uma carteira virtual").
  6. Trocar também o rótulo do evento final no BPMN, se ele disser "concepção concluída".

- [ ] **Modelo forte nas primeiras tarefas** (nota própria): comentar por que se usa um modelo forte no começo, que é onde nasce a ideia inicial. Até agora tudo rodou no Opus 5.5, esforço médio (`prompt-cost.xlsx`).
  1. Na 4.2 Premissas: as primeiras atividades (preparação, visão do produto) definem a base das seguintes, e um erro ali se propaga; por isso recomenda-se o modelo mais capaz disponível.
  2. Na 5.2 Limites da Execução: registrar qual modelo e qual esforço foram usados em cada atividade e por quê.
  3. Pôr como recomendação no método: modelo forte nas atividades que criam a base (preparação, visão, é/não é) e, se quiser poupar, um modelo menor nas que só organizam (organizador, sequenciador).
  4. Ligar com a medida "propagação das falhas" do cap. 6: uma falha na visão do produto aparece nas atividades seguintes, o que reforça o uso do modelo forte no começo.
  5. Mostrar o custo dessa escolha com os dados do Excel (custo e tempo da preparação e da visão x demais atividades).
  6. Levar para Trabalhos Futuros: comparar a execução com modelo forte no começo x o mesmo modelo em tudo x um modelo menor em tudo.

## Cap. 5 – Aplicação do Método (`MethodApplication.tex`)

- [ ] **5.3 (l. 50-52)**: os dois já foram desconsiderados antes; basta reafirmar, sem repetir o porquê.
  1. "O kick-off e o showcase não têm prompt, porque foram retirados do método (Seção 4.2)."
  2. "Não há prompt para o kick-off nem para o showcase, retirados na Seção 4.2."
  3. Tirar a frase, já que a lista das atividades com prompt já mostra quais são.
  4. Pôr a frase em nota de rodapé.
  5. Dizer "um prompt para cada uma das nove atividades da agenda, sem o kick-off e o showcase" na frase anterior (l. 43-44) e apagar a última.
  6. Remeter à figura ou tabela da agenda do Lean Inception, marcando as atividades retiradas.

- [ ] **5.4 – relatar a execução do método** (orientador + nota própria "o que ocorreu, como ocorreu, o que fiz"): o que aconteceu em cada fase, quais foram os resultados, com referência ao repositório.
  1. Criar uma seção nova "Execução" antes das considerações, com uma subseção por atividade: preparação da equipe, visão do produto, é/não é/faz/não faz etc.
  2. Para cada atividade, contar o que ocorreu: rodadas de crítica, ajustes e novas gerações, a escala dada a cada agente (segue, segue parcialmente, não segue) e o que o facilitador corrigiu.
  3. Uma tabela-resumo por atividade: versões, ajustes, novas gerações, tokens, custo e tempo (sequencial e paralelo), com os dados do `prompt-cost.xlsx`.
  4. Relatar as decisões e os imprevistos do facilitador (o que você fez): conflitos que o organizador não resolveu, mudanças de prompt, onde precisou intervir.
  5. Remeter ao repositório em nota de rodapé, com o link de cada pasta (`src/00-preparation/`, `src/01-product-vision/`, `src/02-is-is-not-does-does-not/`).
  6. Separar bem: o cap. 5 diz o que aconteceu, sem juízo; o cap. 6 diz se ficou bom e por quê. Evitar repetir a mesma informação nos dois.

## Cap. 6 – Análise de Resultados (`Results.tex`)

- 6.1 Forma de Avaliação: "Muito bom!" (sem ajuste)

- [ ] **6 – análise do que resultou** (nota própria): completar a análise de todas as atividades.
  1. Fazer, para cada atividade, o mesmo da visão do produto: tabela obtido x esperado x divergência x causa provável, e a separação entre o que não atingiu, atingiu e superou.
  2. Preencher as medidas da Tabela de medidas por atividade: visão do agente antes e depois da crítica, similaridade entre os agentes, propagação das falhas, rodadas e ajustes.
  3. Criar uma seção de análise transversal: padrões que se repetem entre as atividades (ex.: textos que crescem ao juntar versões, organizador que confere só parte do documento).
  4. Analisar a propagação: rastrear uma falha (ex.: o bloqueio de tela na visão) e ver em que atividades seguintes ela aparece.
  5. Analisar o custo e o tempo: quanto custou cada atividade e onde a crítica mais gastou, e comparar com uma semana de oficina com pessoas.
  6. Fechar o capítulo respondendo à pergunta do trabalho: em que as LLMs ajudaram, onde falharam e o que isso diz sobre o método. Isso alimenta as Conclusões do cap. 7.

## Cap. 7 – Considerações Finais (`FinalConsiderations.tex`)

- [ ] **Experiências com o trabalho e o que ajuda no dia a dia** (nota própria): o capítulo ainda tem Conclusões e Contribuições como "[Texto.]".
  1. Na Conclusão, um parágrafo sobre a experiência de aplicar o método: o que foi mais fácil e mais difícil para o facilitador, onde a revisão humana mais pesou.
  2. Em Contribuições, o que o trabalho deixa de prático: os prompts reutilizáveis, o fluxo do método e a forma de avaliar, e como eles ajudam no dia a dia de quem concebe produtos.
  3. Lições aprendidas: o que você faria diferente (ex.: limites de rodadas, perfis, escolha do modelo, tamanho dos documentos).
  4. Uso no trabalho real: em que situações você já usa (ou usaria) partes do método, como gerar perfis para criticar uma ideia ou o ciclo crítica-revisão.
  5. Separar com cuidado o que é resultado do estudo (cap. 6) do que é percepção pessoal, escrevendo como relato do autor, já que há um único avaliador.
  6. Ligar as experiências aos Trabalhos Futuros que já estão escritos (modelo híbrido, outros domínios, agente único x agentes independentes).

## Apêndices e anexos – remover tudo e levar para o repositório

- [ ] **Apêndices**: o Apêndice A ficou com quase 60 páginas. Ideia do orientador: remover todos os apêndices, pôr no meio do texto o link da base do repositório e fazer um bom `README.md`.
  - Feito (2026-12-03): passos 1 e 2. Apêndices e anexos comentados no `main.tex`; link da base do repositório no texto da 5.3; nota de rodapé do cap. 6 retirada (agora remete à 5.3). Falta o README (passos 4 e 5) e o passo 6.
  1. **Remover do `main.tex`**: apagar os blocos `apendicesenv` (Apêndice A, `Appendix.tex`) e `anexosenv` (o Anexo ainda é o modelo "[TÍTULO DO ANEXO A]"). Se o componente `arquivo-md` ficar sem uso, tirar também o `\input` dele, mas manter o `\repositoriobase`, se for útil para os links.
  2. **Link no texto, onde o repositório aparece pela primeira vez**: na 5.3 Estrutura dos Prompts (l. 36-37), trocar "estão reproduzidos no Apêndice~\ref{ap:prompts}" por "estão disponíveis no repositório do trabalho\footnote{\url{https://github.com/LeonardoDizConde/MBA-PECE-Monograph}}". Outra opção é pôr o link já no Método de Pesquisa (cap. 1), com uma frase dizendo que prompts, perfis e saídas estão lá.
  3. **Links de pasta onde cada coisa é citada**: perfis dos agentes (`src/.agents/`) no passo 6 da 4.3.2; prompts do fluxo (`prompt-templates/method-flow/`) na 4.3.3; prompts das atividades (`prompt-templates/lean-inception/`) na 5.3; saídas de cada atividade (`src/01-…`, `src/02-…`) na 5.4 e no cap. 6, como já se faz na visão do produto. Usar `\repositoriobase` para não repetir a URL.
  4. **Criar o `README.md` na raiz**, que hoje não existe: o que é o trabalho (título, autor, curso, orientador); o que é o método, em poucas linhas, com o BPMN (`thesis/assets/images/lean-inception-execucao.png`); o mapa das pastas (`prompt-templates/`, `src/`, `src/.agents/`, `thesis/`, `thesis-toolkit/`); como reproduzir uma atividade (que prompt usar, que campos `{{…}}` trocar, em que ordem rodar as etapas 01 a 09); onde está cada resultado; e como gerar o PDF (`make`).
  5. **READMEs por pasta**, para o leitor que chega pelo link de uma pasta: completar o `prompt-templates/README.md` com a tabela prompt x etapa do método x atividade, e criar um `src/README.md` com a tabela atividade x pasta x documento final (ex.: `product-vision.md`), os agentes e o significado dos arquivos `0A`, `0B`, `1 - individual`, `2 - critica` etc.
  6. **Garantir que o link continue válido**: o `\repositoriobase` aponta para `blob/main`, então fazer o merge de `chapter/metodology` na `main` antes da entrega; conferir que o repositório está público; e pensar em criar uma tag ou release (ex.: `v1.0-entrega`), ou um DOI no Zenodo, e citar essa versão fixa, para que o texto corresponda ao que o leitor encontra. Atualizar também o sumário e os comentários do `main.tex` que citam os apêndices.

## Colocar um resumo do o que foi produzido em cada ATIVIDADE que eu rodei e executado
 - uma sessão por atv


## comentar do tempo aumentar dos organizadores



OBS: NÃO EXAGERAR OU ENCHER LINGUIÇA, ATÉ 10 PÁGINAS!!! dISCUSSÃO COM ATÉ 3 PÁGINAS