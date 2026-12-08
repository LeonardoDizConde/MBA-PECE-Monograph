# Atividade 3: Descrição de personas — crítica, rodada 1

Registro de Caio Brandão Lemos, UX Researcher (pilar: necessidades dos usuários). Rodada 1 de 3.

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Cada persona diz o motivo dela para entrar no produto. Isso mostra que a carteira só funciona se titular e verificador aderirem juntos.
- Dona Cida é tratada como critério de lançamento e já traz o vínculo assistido e a capacitação do Butão [2][16]. É a leitura certa de quem fica de fora.
- Lia do checkout precisa de "outro método para quem não tem a carteira". Do lado do usuário, isso evita que a plataforma exclua quem não consegue usar o app.

**Críticas**

- Falta uma persona de quem usa leitor de tela, que está no critério de lançamento [2][18]. A própria Marina deixou a decisão comigo: decido que precisa (ver inegociável I1).
- Bia do Pix "aceita tudo" [13], mas nenhuma persona testa o efeito disso no produto: falta a necessidade de entender o que entregou, que é a medida do objetivo 3 [2].
- O nome "Lia do checkout" colide com a minha "Lia do leitor de tela". Sugiro trocar um dos dois na versão final, sem custo para ninguém.

### Helena Vasconcelos Prado (Arquiteta)

**Elogios**

- Lúcia traz o celular dividido com a família e mostra que "só o titular destrava a chave" pode falhar na vida real. É a pergunta "o que a pessoa acha que acabou de fazer?" no lado técnico.
- Beto liga a proteção contra vídeo injetado ao risco de barrar quem é legítimo [2][20]. É o elo entre segurança e inclusão que eu queria ver.
- Sandra da AR lembra que o vínculo assistido tem uma pessoa do outro lado, e que ela também precisa de um procedimento claro.

**Críticas**

- Carla "lê as permissões e recusa o opcional", e a própria Helena diz que ela é minoria [13]. Desenhar pela exceção esconde o problema real: a maioria aceita tudo, e o padrão decide.
- Nenhuma persona tem 60 anos ou mais, faixa com 14 dos 29 milhões de não usuários da internet e 82% de tentativas de golpe entre idosos paulistas [4][8]. Lúcia não tem idade definida.
- Beto "usa banco pelo celular, como 75% das transações bancárias" [8 da Helena]: a fonte fala da parte das transações feitas no celular, e não de quem usa leitor de tela. A fonte não diz o que a frase afirma (opinião da minha área sobre o uso do dado).

### Rafael Takahashi Moura (Desenvolvedor)

**Elogios**

- Jorge junta idade, baixa visão e tremor com dados do Censo: deficiência acima de 10% a partir dos 55 anos e 2,7 milhões com dificuldade de manusear objetos [6]. Conferi a fonte, e ela diz isso. É mais sustentado do que a minha Lia.
- A hipótese de que quem ajuda Cida conhece o PIN mostra que "o titular confirmou" pode ser outra pessoa. Isso precisa entrar na pesquisa e na modelagem de ameaças.
- Lucas espera a carteira de volta pelo backup, o que choca com a chave nunca copiada [2]. É uma dor real de recuperação que pede texto e fluxo claros.

**Críticas**

- Bruna junta banco e plataforma, que pedem coisas opostas: a identidade, pela Res. CMN 4.753, e só a idade, sem identidade, pelo ECA Digital [11][15]. O próprio Rafael aponta o risco.
- Cida tem por volta de 50 anos, e a dor do golpe contra idosos fica só implícita em Jorge [8].
- Lucas não traz comportamento diante da tela de consentimento. Sem isso, a persona de alta maturidade não ajuda a desenhar o que ela entrega sem perceber [13].

## Defesa e negociação

### Inegociáveis

- **I1. Uma persona própria de quem usa leitor de tela.**
    - **Por que:** completar o compartilhamento sozinho com leitor de tela é critério de lançamento [2], e a LBI obriga apps acessíveis [18]. São 7,9 milhões de brasileiros com dificuldade de enxergar [6].
    - **Importância para o produto:** sem essa persona, a captura do rosto, a prova de vida e a tela de consentimento são desenhadas para quem enxerga, e o lançamento falha no próprio critério.
- **I2. Uma persona titular de baixa maturidade digital, com 60 anos ou mais e celular de entrada.**
    - **Por que:** é o público do teste no CRAS do critério de lançamento [2]. Entre os idosos, 80% dos usuários acessam só pelo celular, e 12% dos idosos paulistas já tiveram conta ou empréstimo aberto no nome deles [5][8].
    - **Importância para o produto:** a promessa de segurança contra golpe vale mais para quem mais sofre golpe. Se ela não usar sozinha, o produto não sai.
- **I3. O comportamento diante do consentimento segue a evidência, e não o usuário ideal.**
    - **Por que:** a maioria aceita tudo nas telas de consentimento, e o padrão escolhido decide [13]. O que não tem fonte fica como hipótese, com o teste que a confirmaria (princípio do meu perfil).
    - **Importância para o produto:** o objetivo 3 mede opcionais recusados e quem responde certo a "o que você acabou de compartilhar?" [2]. Persona que "lê tudo e recusa" faz o time acreditar que a tela basta.

### Pontos em disputa

**P1. Persona de quem usa leitor de tela**

- **Ponto:** ter ou não uma persona própria com deficiência visual.
- **Minha resposta:** sim, Lia do leitor de tela.
- **Por que coloquei:** a captura do rosto e a tela de consentimento falham primeiro para quem não vê a tela. Sem persona, ninguém defende esse caso na hora de priorizar.
- **Importância para o produto:** é critério de lançamento e obrigação legal [2][18].
- **Resposta dos demais:** Helena (Beto) e Rafael (Jorge) têm. Marina não tem e deixou a decisão comigo.
- **Minha posição:** não cedo (I1).
- **Proposta que eu assinaria:** uma persona com deficiência visual e leitor de tela, com os dados do Censo que Rafael trouxe [6] e a dor da prova de vida que Helena trouxe [2][20].

**P2. Quantas personas de baixa maturidade**

- **Ponto:** idosa e trabalhador com celular de entrada em uma persona ou em duas.
- **Minha resposta:** duas (Dona Socorro e Edvaldo do bico).
- **Por que coloquei:** a idosa traz o golpe e a desconfiança; o trabalhador traz o aparelho fraco, o pré-pago e o Wi-Fi emprestado [4][8].
- **Importância para o produto:** são as duas barreiras de quem fica de fora: confiança e aparelho.
- **Resposta dos demais:** nas versões individuais, Marina junta idade, classe DE e pré-pago em Dona Cida; Helena tem só Lúcia, sem idade; Rafael tem Cida, de uns 50 anos. Na crítica, os três aceitam separar: Marina e Helena cedem para duas personas, e Rafael cede em parte.
- **Minha posição:** mantenho as duas e desfaço a concessão anterior. Juntar deixava de fora o trabalhador informal em idade ativa, que precisa de conta para receber, e isso contraria o princípio de incluir quem tem menos recursos. Com os três colegas aceitando separar, o ponto se fecha.
- **Proposta que eu assinaria:** duas personas de baixa maturidade. Dona Socorro: 60 anos ou mais (I2), medo de golpe e ajuda de parente que conhece o PIN (Rafael, Helena). Edvaldo do bico: idade ativa, celular de entrada sem biometria forte que destrava pelo bloqueio de tela, pré-pago, trabalho informal e conta para receber [2][4]. A combinação de recortes fica marcada como hipótese, como Marina já fez.

**P3. Perfil do titular de alta maturidade**

- **Ponto:** quem é e como age o titular que domina a tecnologia.
- **Minha resposta:** Rafa conectado, de 18 a 29 anos, que quer provar a idade sem mandar o RG e aceita tudo para acabar logo [9][13].
- **Por que coloquei:** é o público das plataformas obrigadas pelo ECA Digital, e o comportamento de aceitar tudo tem fonte.
- **Importância para o produto:** é quem vai testar primeiro a prova de idade e quem mais entrega dados sem perceber.
- **Resposta dos demais:** Marina (Bia do Pix, primeira adotante no banco), Helena (Carla, que lê e recusa opcionais), Rafael (Lucas, preocupado com roubo e recuperação).
- **Minha posição:** cedo em idade, nome e caso principal, que são preferência. Não cedo no comportamento de aceitar tudo (I3).
- **Proposta que eu assinaria:** uma persona que usa os dois casos (abrir conta e provar a idade), aceita tudo na tela de consentimento [13], teme golpe e sofre ao trocar de aparelho [2]. A desconfiança de Carla entra como pensamento, e não como comportamento.

**P4. Verificadores: separados ou juntos, e quem decide**

- **Ponto:** uma persona para banco e plataforma ou uma para cada; persona de quem decide ou de quem integra.
- **Minha resposta:** duas, banco e plataforma, pelo papel de quem decide no processo (analista de onboarding e responsável pela conformidade).
- **Por que coloquei:** banco quer identidade e plataforma quer só a idade [11][15]. Do lado do usuário, essa diferença muda o que a tela de consentimento mostra.
- **Importância para o produto:** cada caso de uso tem um pedido de dados e um risco de excesso diferentes.
- **Resposta dos demais:** Marina e Helena separam. Rafael junta em Bruna. Marina escolhe o gestor que decide; Helena e Rafael, o engenheiro que integra.
- **Minha posição:** cedo no papel (quem decide a compra é da área de Marina; o que o integrador precisa é da área de Helena e Rafael). Mantenho a separação, que já é maioria.
- **Proposta que eu assinaria:** duas personas, Gerente do funil (Marina) e responsável pela prova de idade na plataforma, com as necessidades técnicas de Helena e Rafael: padrão aberto, revogação sem consultar o emissor e o que "válido" garante e não garante [2][12].

**P5. Sandra da AR**

- **Ponto:** o agente de registro da AR entra como persona.
- **Minha resposta:** não criei.
- **Por que coloquei:** o vínculo assistido aparece como necessidade dos titulares que travam [2]. A AR não está nos objetivos, e a atividade pede só personas ligadas aos objetivos.
- **Importância para o produto:** a rota assistida é a rede de segurança de Dona Socorro e Lia. Se ela falhar, elas ficam de fora.
- **Resposta dos demais:** Helena cria Sandra. Marina e Rafael não.
- **Minha posição:** cedo em parte. Aceito que a experiência da AR importa para os meus públicos, mas não a ponho no conjunto de personas desta rodada.
- **Proposta que eu assinaria:** Sandra fica como persona secundária, fora do conjunto principal, se o facilitador confirmar que o atendimento da AR faz parte do produto. Até lá, as necessidades dela entram nas dúvidas.

### Pontos de acordo

- Variar os titulares por maturidade digital e aparelho, e não só por papel.
- Separar o lado do titular e o lado de quem verifica, com os dois primeiros casos: banco e prova de idade.
- Vínculo assistido na AR como saída para quem a captura barra.
- Fora do conjunto: verificador leigo presencial ("ainda não" na atividade 2) e adolescente.
- O golpe é dor de todos os titulares [14][17].
- Aparência, rotina e falas sem fonte ficam como hipótese.

## Posição e convergência

Não cedo em três pontos: persona própria de quem usa leitor de tela (I1), persona idosa de baixa maturidade com celular de entrada (I2) e consentimento descrito como a evidência mostra, com aceite de tudo (I3). Cedo em nomes, idades e papel dos verificadores. Mantenho duas personas de baixa maturidade, que os três colegas já aceitam. Mudanças da versão atual para a remontada: Dona Socorro ganha a ajuda de quem conhece o PIN; Edvaldo fica, com o aparelho sem biometria forte que destrava pelo bloqueio de tela; Rafa passa a usar os dois casos e a sofrer na troca de aparelho; Lia ganha a dor da proteção contra vídeo injetado e perde a escolaridade sem fonte; os verificadores trocam de nome e ganham as necessidades técnicas.

## Versão remontada

Versão de Caio Brandão Lemos, UX Researcher (pilar: necessidades dos usuários). `[n]` é o número da fonte; `(Hn)` marca hipótese.

O titular varia por maturidade digital e aparelho: baixa maturidade em duas faces (a idosa, que traz o golpe e a desconfiança, e o trabalhador informal com celular de entrada, que traz o aparelho e o pré-pago), deficiência visual com leitor de tela e alta maturidade. Do lado de quem verifica, uma persona para cada primeiro caso de uso: o banco e a plataforma com prova de idade [2].

### Persona: Dona Socorro do pré-pago

Titular de baixa maturidade digital, 60 anos ou mais, celular de entrada.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Dona Socorro do pré-pago. Senhora de 60 e poucos anos, de óculos para perto, com um Android de entrada numa capinha de carteira e a memória sempre cheia. Recebe o benefício pelo banco e chama o neto quando o app "pede coisa nova" (H1) |
| Perfil | 60 anos ou mais: só 59% dessa faixa usa internet, e 80% de quem usa vai só pelo celular [4][5]; plano pré-pago, como 69% das classes DE [4]; ensino fundamental e classe DE, combinação de recortes separados (H2); a deficiência passa de 10% a partir dos 55 anos [6] |
| Comportamento | Desconfia de mensagem e ligação: 82% dos idosos paulistas já receberam tentativa de golpe [8]; pede ajuda a parente, que passa a conhecer o PIN do celular (H1); usa o Wi-Fi de casa ou de vizinho, como 37% das classes DE [4]; faz o que a tela "manda" sem ler tudo [13] |
| Necessidades | Saber, em palavras simples, o que vai sair do celular e para quem [2]; ter certeza de que o pedido é verdadeiro, e não golpe [2][17]; app leve, que destrave pelo bloqueio de tela quando o aparelho não tem biometria forte [2]; ir a um lugar físico quando travar (vínculo assistido na AR) [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Notícia de golpe com conta aberta no nome de idoso: 12% dos idosos paulistas já sofreram abertura de conta ou empréstimo fraudulento [8]; telas cheias de botões e avisos (H3); aviso de "armazenamento cheio" (H4) |
| O que eu ouço | "Não passa os seus dados para ninguém"; "o banco nunca liga pedindo senha" (H5); o neto dizendo "deixa que eu faço" (H1) |
| O que eu penso | "É praticamente impossível se proteger de golpe on-line", como 68% dos idosos paulistas [8]; "se eu apertar errado, perco o meu dinheiro" (H5) |
| O que eu falo | "Meu neto é que mexe nisso" (H1); "isso é do banco mesmo?" (H5); "meu celular não tem espaço" (H4) |
| Dores | Golpe e conta aberta no próprio nome [8]; ficar barrada pela biometria e depender de alguém (H6); não entender o que autorizou [13]; o pacote de dados que acaba [4] |
| Ganhos | Fazer sozinha, que é critério de lançamento [2]; uma resposta clara de "pode" ou "não pode compartilhar" (H5); aprender com apoio presencial, como na capacitação do Butão [16] |

### Persona: Edvaldo do bico

Titular de baixa a média maturidade digital, idade ativa, classes D e E, trabalho informal, celular de entrada.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Edvaldo do bico. Homem de uns 40 anos, faz entregas e consertos, Android barato com a tela trincada, sem biometria forte e com a memória sempre cheia (H4)(H7) |
| Perfil | Classes D e E: 86% acessam a internet só pelo celular [4][5]; ensino fundamental: 81% só pelo celular [4]; plano pré-pago, como 69% das classes DE [4]; trabalho informal (H7) |
| Comportamento | Usa o Wi-Fi de casa ou de vizinho, como 37% das classes DE [4]; recebe e paga por Pix (H7); apaga apps para liberar espaço (H7); empresta o celular a quem mora com ele, que passa a conhecer o PIN (H7); aceita o que o cadastro pedir para conseguir a conta [13] |
| Necessidades | Abrir conta digital para receber pagamentos, sem ir à agência (H7); app leve, que destrave pelo bloqueio de tela quando o aparelho não tem biometria forte [2]; não ter o nome usado em fraude [10] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Cadastros que pedem foto do documento e selfie e falham com câmera ruim (H8); conhecidos com conta aberta no nome deles: os desbancarizados são o alvo principal da fraude de documento [10] |
| O que eu ouço | "Baixa esse app que é mais fácil"; "o banco tal abre conta na hora" (H7) |
| O que eu penso | "Se pedir muita coisa, eu desisto" (H14); "meu celular não aguenta mais um app" (H4) |
| O que eu falo | "Não consigo tirar a selfie, a câmera não foca" (H8); "por que precisa disso tudo?" (H14) |
| Dores | Celular sem espaço e sem biometria forte (H4); sem dados móveis na hora de validar [4]; cadastro que reprova sem explicar (H8) |
| Ganhos | Conta aberta no mesmo dia, sem ir à agência (H7); reusar a mesma prova em outro banco sem refazer tudo [1] |

### Persona: Lia do leitor de tela

Titular com deficiência visual, maturidade digital média a alta com a sua tecnologia assistiva.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lia do leitor de tela. Mulher de uns 30 anos, cega, ouve o celular em alta velocidade com fone de um lado só e navega por gestos (H9) |
| Perfil | Parte dos 7,9 milhões de brasileiros com dificuldade de enxergar [6]; usa TalkBack ou VoiceOver (H9); amparada pela LBI e pela WCAG [18] |
| Comportamento | Testa o app antes de precisar dele (H9); desiste de app sem rótulo nos botões (H10); prefere a digital ao rosto para desbloquear (H11) |
| Necessidades | Toda a tela lida na ordem certa pelo leitor [18]; ouvir o que vai compartilhar, com quem e o que é opcional [2]; captura do rosto guiada por voz no vínculo inicial, ou vínculo assistido na AR [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo (percebo) | Botões que o leitor anuncia só como "botão" (H10); câmera de selfie sem guia de voz (H11) |
| O que eu ouço | "Você precisa de ajuda de alguém para essa etapa" (H11); a lei diz que o app tem de ser acessível [18] |
| O que eu penso | "Vou ter de entregar o meu celular a um estranho para validar?" (H11); "acessibilidade sempre vem depois" (H10) |
| O que eu falo | "Não consigo enquadrar o rosto se não sei onde está a câmera" (H11); "me diz o que está na tela" (H9) |
| Dores | A proteção contra vídeo injetado barrar quem é legítimo, se não for testada com o seu público [2][20]; depender de terceiro numa etapa de segurança, o que expõe os dados (H11); atualização que quebra a acessibilidade (H10) |
| Ganhos | Fazer o vínculo e o compartilhamento sozinha, critério de lançamento [2]; ouvir, antes de confirmar, o que sai e o que é opcional [2] |

### Persona: Rafa conectado, que não quer mandar o RG

Titular de alta maturidade digital, 18 a 29 anos, usuário de banco digital e de plataformas com idade mínima.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Rafa conectado. Pessoa de uns 22 anos, celular intermediário com biometria, contas em mais de um banco e vários apps de redes, jogos e apostas (H12) |
| Perfil | 16 a 24 anos: 95% usam internet e 47% só pelo celular [4]; ensino médio completo ou superior em curso (H12) |
| Comportamento | Aceita tudo na tela de consentimento para acabar logo [13]; abre conta pelo app e passa por prova de idade nas plataformas [9][15]; cai em golpe de oferta e de compra: os jovens de 16 a 29 anos são 27% das vítimas [7]; espera que a carteira volte pelo backup ao trocar de aparelho (H13) |
| Necessidades | Provar que tem mais de 18 sem mandar documento e selfie, hoje o método mais usado [9]; abrir conta sem deixar selfie em cada banco [1]; saber o que cada serviço recebeu [2]; entender por que precisa refazer o vínculo no aparelho novo [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Plataformas pedindo documento com foto e selfie, o método mais usado em 25 serviços analisados [9]; notícias de golpe com dados pessoais: 32% tiveram tentativa e 20% foram vítimas [14] |
| O que eu ouço | "Agora toda plataforma vai pedir documento", por causa do ECA Digital [15]; "faz backup que você não perde nada" (H13) |
| O que eu penso | "Por que um site de jogo precisa do meu CPF?" (H14); "quem mais fica sabendo que eu usei isso?" (H14); "se for chato, eu desisto" (H15) |
| O que eu falo | "Só aceita e vai" [13]; "quero só mostrar que sou maior de idade" (H14) |
| Dores | Mandar foto do documento para dezenas de empresas [9]; refazer o vínculo na troca de aparelho [2]; fluxo lento, que trava no meio (H15) |
| Ganhos | Prova de idade em um toque, que serve em qualquer plataforma [2]; controle do que cada serviço recebe, no histórico do aparelho [2] |

### Persona: Gerente do funil

Verificador do primeiro caso: banco de varejo ou fintech que abre conta pelo celular.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Gerente do funil. Profissional de uns 35 anos que responde pelo onboarding digital, entre o painel de conversão, a prevenção à fraude e o time que integra os fornecedores (H16) |
| Perfil | Domina KYC (conheça o seu cliente) e regulação, e conhece pouco de credencial verificável [3]; o banco responde pela verificação de identidade da Res. CMN 4.753 [11] |
| Comportamento | Mede conversão e fraude a cada mudança no cadastro [3]; compra a captura de documento e selfie de fornecedor (H17); pede o máximo de dados para se proteger [1] |
| Necessidades | Prova de identidade assinada que sirva à Res. CMN 4.753 [2][11]; menos fraude, que se concentra nos bancos, com 60% das tentativas [19]; integrar uma vez, por padrão aberto, e não carteira por carteira [12]; saber o que "válido" garante e o que não garante [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Fraude com foto sobreposta na abertura de conta [10]; cliente que desiste no meio do cadastro (H16) |
| O que eu ouço | "A responsabilidade continua sendo do banco" [2][11]; "cada carteira nova é uma integração nova" [12] |
| O que eu penso | "Se eu receber menos dados, perco o controle da fraude?" (H18); "quantos clientes já têm essa carteira?" (H19) |
| O que eu falo | "Qual a garantia de que é a pessoa?" [3]; "quanto isso melhora a conversão?" [3] |
| Dores | Responsabilidade regulatória [3][11]; custo de integrar muitas carteiras [12]; guardar selfie e documento, dado sensível [1] |
| Ganhos | Abrir conta sem agência, como os bancos do Butão [3]; menos fraude e mais conversão [2]; guardar menos dado sensível [2] |

### Persona: Paula da plataforma

Verificador do segundo caso: plataforma online obrigada pelo ECA Digital a aferir a idade.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Paula da plataforma. Profissional de produto ou de conformidade de uma plataforma de jogos, redes ou apostas, de uns 30 a 40 anos, com o prazo do ECA Digital no calendário (H20) |
| Perfil | Conhece a obrigação e pouco de prova de conhecimento zero [3]; hoje usa autodeclaração, documento ou fornecedor: 11 de 25 serviços terceirizam a aferição [9] |
| Comportamento | Afere a idade depois do cadastro, só em certos recursos: 21 de 25 serviços não aferem no cadastro [9]; escolhe o método de menor atrito que cumpra a lei [3]; acompanha as orientações preliminares da ANPD [21] |
| Necessidades | Receber só "maior de 18", sem a identidade [2][21]; integração única, por padrões abertos [2][12]; resultado claro de válido ou inválido [2]; outro método para quem não tem a carteira (H21) |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Multa de até 10% do faturamento e fim da autodeclaração [15]; medo de perder usuários com um fluxo difícil [3] |
| O que eu ouço | "A ANPD quer minimização e veda o rastreio" [21]; "o concorrente usa selfie e estimativa de idade" [9] |
| O que eu penso | "Quantos usuários têm a carteira?" (H19); "se eu guardar documento, viro alvo de vazamento" [1] |
| O que eu falo | "Precisamos cumprir sem perder usuário" [3]; "isso vale como prova para o regulador?" [21] |
| Dores | Multa e perda de usuários [3][15]; norma ainda preliminar [21]; guardar documento de milhões de pessoas [1] |
| Ganhos | Conformidade com baixo atrito [3]; não guardar identidade e reduzir o risco de vazamento [2] |

### Hipóteses

Cada hipótese diz que evidência a sustentaria e como obtê-la rápido.

- **H1.** Idosos pedem ajuda a parente, que passa a conhecer o PIN. Se for verdade, "o titular confirmou" pode ser outra pessoa. Testar: cinco entrevistas contextuais via CRAS.
- **H2.** A persona idosa tem ensino fundamental e é da classe DE. Os dados vêm de recortes separados; confirmar no cruzamento dos microdados da TIC Domicílios.
- **H3.** Idosos precisam de letra grande e poucos passos. Testar com cinco idosos em celular de entrada.
- **H4.** O celular de entrada tem pouca memória e pode não ter biometria forte. Confirmar com o time técnico e com a base de aparelhos do piloto.
- **H5.** Idosos querem uma resposta de "pode ou não pode" e conhecem as frases de alerta dos bancos. Testar nas entrevistas de H1.
- **H6.** A biometria barra idosos com mais frequência. Testar em protótipo com celulares de entrada.
- **H7.** O trabalhador informal em idade ativa precisa de conta digital para receber por Pix, apaga apps para liberar espaço e empresta o celular a quem mora com ele, que passa a conhecer o PIN. Testar em entrevistas com microempreendedores e trabalhadores informais.
- **H8.** A captura de selfie falha em câmera ruim e o cadastro reprova sem explicar. Testar com cinco aparelhos de entrada.
- **H9.** A pessoa cega usa TalkBack ou VoiceOver e testa o app antes. Confirmar com uma associação de pessoas com deficiência visual.
- **H10.** Botões sem rótulo e quebras de acessibilidade após atualização. Testar: auditoria WCAG e teste com leitor de tela.
- **H11.** A captura do rosto é difícil sem enxergar a tela, e a pessoa prefere a digital. Testar com cinco usuários de leitor de tela.
- **H12.** O jovem tem celular intermediário com biometria e usa banco, redes, jogos e apostas. Confirmar com dados de uso por faixa etária.
- **H13.** O jovem espera recuperar a carteira pelo backup. Testar com a pergunta "o que acontece se você trocar de celular?".
- **H14.** O usuário estranha o pedido de dados demais e se pergunta quem fica sabendo do uso. Testar com "por que você acha que pediram isso?".
- **H15.** O jovem abandona fluxo lento. Medir o abandono em protótipo.
- **H16.** O gerente de onboarding fica entre produto, fraude e integração e acompanha o funil. Confirmar em entrevistas com bancos.
- **H17.** O banco compra a captura de documento e selfie de fornecedor. Confirmar em entrevistas com bancos.
- **H18.** O banco teme perder o controle da fraude ao receber menos dados. Confirmar em entrevistas com bancos.
- **H19.** Banco e plataforma só integram se muitos usuários tiverem a carteira. Confirmar com a PO e em entrevistas.
- **H20.** Quem decide a aferição na plataforma é produto ou conformidade. Confirmar em entrevistas com plataformas.
- **H21.** A plataforma precisa manter outro método para quem não tem a carteira. Confirmar em entrevistas com plataformas.

**Dúvidas para a discussão**

- O agente de registro da AR, que atende o vínculo assistido, não entrou no conjunto. Entra como persona secundária se a equipe confirmar que esse atendimento faz parte do produto.
- Ficaram de fora o verificador leigo presencial ("ainda não" na atividade 2) e o adolescente, que é protegido pela prova de idade e não é titular nos primeiros casos [2].
- A adoção no Butão precisou de capacitação [16]. Para Dona Socorro e Edvaldo, a carteira pode precisar de apoio presencial, como CRAS ou agência, e não só de um app bom.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Empresas pedem dados demais e guardam documento e selfie | Rafa, Gerente, Paula |
| 2 | Atividade 2 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Casos de uso, critério de lançamento, vínculo assistido, bloqueio de tela, chave nunca copiada, objetivo 3 | Críticas, inegociáveis, todas as personas |
| 3 | Pesquisa prévia, seções 2 e 3 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Perfis de banco, plataforma e cidadão; bancos do Butão abrem conta sem agência | Gerente, Paula |
| 4 | [Cetic.br, TIC Domicílios 2024, principais resultados](https://cetic.br/media/analises/tic_domicilios_2024_principais_resultados.pdf) | 2024 | Pesquisa nova (rodada anterior) | 59% dos idosos usam internet; 14 dos 29 milhões de não usuários são idosos; 69% da DE no pré-pago; 37% da DE só no Wi-Fi; 47% de 16 a 24 anos só no celular | Crítica a Helena, Dona Socorro, Rafa |
| 5 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia (lida agora) | Só celular: 80% dos usuários de 60 anos ou mais e 86% das classes DE; só 1% da DE conclui impostos e taxas inteiramente online | I2, Dona Socorro |
| 6 | [Agência Brasil, Brasil tem 14,4 milhões de pessoas com deficiência](https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2025-05/brasil-tem-144-milhoes-de-pessoas-com-deficiencia) | 2025 | Pesquisa nova (conferida agora) | Censo 2022: 7,9 milhões com dificuldade de enxergar, 2,7 milhões de manusear objetos; deficiência acima de 10% a partir dos 55 anos | Elogio a Rafael, I1, Dona Socorro, Lia |
| 7 | [Senado Notícias, DataSenado: golpes virtuais e idade](https://www12.senado.leg.br/noticias/infomaterias/2025/04/golpes-virtuais-aumentam-e-nao-fazem-distincao-de-idade) | 2025 | Pesquisa nova (rodada anterior) | Jovens de 16 a 29 anos são 27% das vítimas de golpe digital | Rafa |
| 8 | [TI Inside, Seade: 82% dos idosos sofreram tentativas de golpes virtuais](https://tiinside.com.br/12/03/2026/em-sao-paulo-82-dos-idosos-sofreram-tentativas-de-golpes-virtuais/) | 2026 | Pesquisa nova (rodada anterior) | SP: 82% dos idosos com tentativa; 12% com conta ou empréstimo fraudulento; 68% acham impossível se proteger | Críticas a Helena e Rafael, I2, Dona Socorro |
| 9 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Pesquisa nova (rodada anterior) | Documento com foto é o método mais usado; 21 de 25 não aferem no cadastro; 11 de 25 terceirizam | P3, Rafa, Paula |
| 10 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Foto sobreposta na abertura de conta | Gerente |
| 11 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Crítica a Rafael, P4, Gerente |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | P4, Gerente, Paula |
| 13 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) e [Graßl et al.](https://arxiv.org/pdf/2509.18210) | 2021-2022 | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento; o padrão decide | Críticas, I3, P3, Dona Socorro, Rafa |
| 14 | [Cetic.br, Privacidade e Proteção de Dados Pessoais 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais e 20% foram vítimas | Pontos de acordo, Rafa |
| 15 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Fim da autodeclaração; multa de até 10% do faturamento | Crítica a Rafael, P4, Rafa, Paula |
| 16 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | A adoção precisou de capacitação dos cidadãos | Elogio a Marina, Dona Socorro, Dúvidas |
| 17 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Pontos de acordo, Dona Socorro |
| 18 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | Crítica a Marina, I1, P1, Lia |
| 19 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Atividade 1 | 60% das tentativas de fraude em bancos e financeiras | Gerente |
| 20 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Elogio a Helena, P1, Lia |
| 21 | [ANPD, Mecanismos confiáveis de aferição de idade: orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização e rastreio vedado; documento ainda preliminar | Paula |
