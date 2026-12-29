# Atividade 3: Personas, crítica da rodada 1

Registro de Rafael Takahashi Moura, Desenvolvedor Mobile (pilar técnico). Rodada 1 de 3.

Nesta rodada não reabri os links externos dos colegas. Conferi se cada número é usado para o que a fonte, como eles a descrevem, diz. O que não pude conferir está marcado.

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- Separa os verificadores em banco e plataforma, um para cada objetivo. A minha Bruna juntava os dois e por isso ficava vaga nas necessidades de cada um [2].
- Diz o motivo de entrada de cada persona e lembra que o produto tem dois lados. É o que a minha versão não dizia: sem verificador, a carteira não tem onde ser usada [1].
- Dona Cida tem bons dados por recorte (pré-pago, só celular, 60 anos ou mais) e deixa claro que a junção dos recortes é escolha de perfil [4].

**Críticas**

- Nenhuma persona titular diz que aparelho tem nem o que destrava a chave. Para mim, isso muda o fluxo e o piso de segurança: sem biometria Class 3, só o bloqueio de tela libera a chave [7][8].
- Bia precisa de "não perder a carteira ao trocar de celular", mas a persona não mostra que a troca refaz o vínculo e que a chave nunca é copiada [2]. A tensão some, e é nela que o fluxo de recuperação vai ser desenhado.
- Não há persona com leitor de tela, que está no critério de lançamento [2]. A própria versão pede essa decisão à UX Researcher. Três de nós criamos essa persona.

### Caio Brandão (UX Researcher)

**Elogios**

- Separa a idosa do trabalhador com celular de entrada. São dois riscos diferentes: golpe e ajuda de terceiros na primeira; aparelho sem Class 3 e memória cheia no segundo. A minha Cida juntava os dois.
- Traz dados novos e bem usados: a Seade sobre golpe contra idosos e o estudo do Cetic.br sobre aferição de idade em 25 serviços [24][25].
- Cada hipótese diz como testá-la. Isso ajuda a planejar os protótipos técnicos.

**Críticas**

- A H6 (celular de entrada sem biometria forte) pede confirmação ao time técnico. A resposta: o CDD diz o que acontece sem Class 3 [8], mas não achamos dado público de quantos aparelhos de entrada a têm. Só um protótipo com aparelhos reais responde.
- Rafa conectado não traz roubo nem troca de aparelho. É a persona de quem mais espera "sincronizar", e não fala da chave presa ao hardware [2].
- Seis personas, quatro delas titulares, é muito para uma oficina curta. Rafa e uma persona de alta maturidade com abertura de conta cabem numa só.

### Helena Vasconcelos (Arquiteta)

**Elogios**

- Lúcia divide o celular com a família, e Helena tira daí a consequência técnica: "só eu destravo a chave" deixa de valer. É o meu primeiro inegociável, com outras palavras.
- Sandra da AR cobre o vínculo assistido e o ataque por vídeo injetado, que nenhuma outra versão põe na voz de quem opera [19][28].
- Igor quer saber o que "válido" garante e o que não garante [2]. É a pergunta certa para o verificador.

**Críticas**

- Beto "usa banco pelo celular, como 75% das transações bancárias" aplica um dado de transações a uma pessoa com deficiência. Pela descrição da própria fonte, ela não fala dessas pessoas [34].
- Carla lê permissões e recusa opcionais, e a própria versão diz que ela é minoria [21]. Como persona de alta maturidade, mostra menos o público real do que um titular que aceita tudo.
- Igor e Paula são técnicos. Quem decide a compra no banco e na plataforma não aparece, e a pesquisa prévia mostra esse decisor pelo funil e pela conformidade [3].

## Defesa e negociação

### Inegociáveis

1. **O que é:** cada persona titular diz que aparelho tem e o que destrava a chave nele (biometria Class 3, Face ID ou só o bloqueio de tela).
   **Por que:** só a biometria Class 3 libera chaves do Keystore. Sem ela, quem libera é o bloqueio de tela [7][8]. O aparelho de entrada é 40% das vendas [6].
   **Importância para o produto:** o piso de segurança e o fluxo de desbloqueio mudam por aparelho. Sem isso na persona, o time desenha só para o celular de ponta.
2. **O que é:** a persona de baixa maturidade mostra que quem ajuda, ou quem divide o celular, pode conhecer o bloqueio que protege a chave.
   **Por que:** o produto promete que o titular confirma no próprio aparelho [1][2]. Se outra pessoa conhece o PIN, "o titular confirmou" pode ser outra pessoa confirmando. Opinião da minha área, já que o comportamento é hipótese.
   **Importância para o produto:** sem isso, a modelagem de ameaças esquece o ataque mais provável no público do critério de lançamento.
3. **O que é:** a persona de alta maturidade mostra o roubo ou a troca de aparelho e a expectativa de "voltar pelo backup", em choque com a chave que nunca é copiada.
   **Por que:** a equipe decidiu que a chave nunca vai para a nuvem e que a recuperação refaz o vínculo [2]. Passkey sincronizada e chave presa ao aparelho são coisas diferentes [30]. Cerca de 917 mil celulares foram roubados ou furtados em 2024 [9].
   **Importância para o produto:** é a dor que mais vai gerar reclamação e pressão para afrouxar o piso de segurança. Tem de entrar já na persona.

### Pontos em disputa

**P1. Uma ou duas personas de baixa maturidade**

- **Ponto:** juntar idosa e trabalhador com celular de entrada numa persona (eu e Helena) ou separar (Caio; Marina só tem a idosa).
- **Minha resposta:** uma persona, Cida, com cerca de 50 anos e celular de entrada.
- **Por que coloquei:** o aparelho de entrada é o mesmo nos dois casos, e menos personas deixam a oficina curta.
- **Importância para o produto:** é a persona do critério de lançamento [2].
- **Resposta dos demais:** Caio separa Dona Socorro (60+, golpe) e Edvaldo (celular de entrada, sem Class 3). Marina tem Dona Cida (60+). Helena tem Lúcia (adulta, celular de entrada).
- **Minha posição:** cedo em parte. Aceito separar, porque golpe e tremor de um lado e aparelho fraco do outro pedem testes diferentes. O que não cedo: as duas mantêm o aparelho e o PIN conhecido por terceiros (inegociáveis 1 e 2).
- **Proposta que eu assinaria:** duas personas. Dona Cida (60+, golpe, tremor, a neta conhece o PIN) e Edvaldo (celular de entrada sem Class 3, memória cheia, padrão simples no bloqueio).

**P2. Persona com deficiência**

- **Ponto:** quem é a persona com deficiência e se ela existe (Marina não criou).
- **Minha resposta:** Jorge, 60 anos, baixa visão e talvez tremor.
- **Por que coloquei:** a deficiência cresce com a idade [10], e a atividade 2 cita leitor de tela e tremor [2].
- **Importância para o produto:** o liveness pode barrar quem é legítimo, e o vínculo assistido precisa de quem o use [2][19].
- **Resposta dos demais:** Caio (Lia) e Helena (Beto) criam uma pessoa cega adulta, de maturidade alta com tecnologia assistiva. Marina deixa a decisão com a UX Researcher.
- **Minha posição:** cedo. A pessoa cega com leitor de tela testa o pior caso da captura do rosto. A idade e o tremor passam para Dona Cida (P1). Nome é preferência.
- **Proposta que eu assinaria:** Beto do leitor de tela, cego, adulto, Android intermediário. Ele prefere a digital, e na captura do rosto o vínculo assistido é o caminho. Uso "Beto" para não repetir "Lia" com a persona da plataforma.

**P3. Que tensão o titular de alta maturidade carrega**

- **Ponto:** Lucas (troca e roubo), Bia (adoção e abertura de conta), Rafa (prova de idade) ou Carla (privacidade).
- **Minha resposta:** Lucas, com roubo, troca de aparelho e a expectativa do backup.
- **Por que coloquei:** é onde a decisão de nunca copiar a chave encontra o usuário [2][30].
- **Importância para o produto:** define o fluxo de recuperação e o texto que explica por que o vínculo é refeito.
- **Resposta dos demais:** Marina (Bia) foca na adoção. Caio (Rafa) foca na prova de idade de quem é jovem. Helena (Carla) foca na privacidade e no rastreio.
- **Minha posição:** cedo em parte. Uma só persona, que absorve a abertura de conta de Bia, a prova de idade de Rafa e o histórico de Carla. Não cedo a troca e o roubo (inegociável 3).
- **Proposta que eu assinaria:** Lucas do app de banco, com a abertura de conta, a prova de idade em plataformas, o hábito de aceitar tudo e a expectativa de backup em choque com a chave presa ao aparelho.

**P4. Personas dos verificadores**

- **Ponto:** uma persona técnica que junta banco e plataforma (eu) ou duas personas, de negócio (Marina, Caio) ou técnicas (Helena).
- **Minha resposta:** Bruna, desenvolvedora de backend num banco ou numa plataforma.
- **Por que coloquei:** é quem integra a prova e pergunta o que "válido" garante [2].
- **Importância para o produto:** sem integração por padrão aberto, o verificador não adota [15].
- **Resposta dos demais:** três versões separam banco e plataforma. Marina e Caio põem quem decide a compra; Helena, quem integra.
- **Minha posição:** cedo. Quem decide a compra é assunto da PO, e o banco e a plataforma têm necessidades diferentes. Peço só que as necessidades técnicas fiquem nas duas personas.
- **Proposta que eu assinaria:** Gerente do funil (banco) e Lia do checkout (plataforma), com os nomes de Marina. As duas trazem "integrar uma vez por padrão aberto" e "o que o 'válido' garante".

**P5. Sandra da AR**

- **Ponto:** incluir quem opera o vínculo inicial (só Helena).
- **Minha resposta:** não criei.
- **Por que coloquei:** olhei só titulares e verificadores, os dois clientes da visão [1].
- **Importância para o produto:** o vínculo é onde a câmera virtual e o vídeo injetado atacam, e onde a atestação da chave é conferida [2][19][29].
- **Resposta dos demais:** Helena cria Sandra. Marina, Caio e eu não.
- **Minha posição:** cedo em parte. Ela entra como persona secundária, porque o vínculo assistido é decisão da atividade 2 [2]. Decidir se o escopo cabe fica com a PO, já que a AR não está nos objetivos.
- **Proposta que eu assinaria:** Sandra da AR como persona secundária, com a atestação e o vídeo injetado nas necessidades.

### Pontos de acordo

- As personas cobrem os dois lados: titulares e verificadores [1].
- Os titulares variam por maturidade digital e por aparelho, e não só por papel [3][4].
- Ficam fora: o fraudador (não é usuário), o adolescente e o verificador presencial, que depende de uma função "ainda não" [2].
- Quem ajuda pode ver dados ou conhecer o bloqueio. Aparece nas quatro versões: o PIN, a senha entregue, o celular emprestado ou dividido.
- O vínculo assistido na AR é a rota de quem o liveness barra [2].
- O verificador quer integrar uma vez, por padrão aberto, e não guardar documento e selfie [2][15].

## Posição e convergência

- **Cedo:** separar a idosa do trabalhador com celular de entrada, a pessoa cega no lugar do Jorge, os dois verificadores de negócio no lugar da Bruna, Sandra como secundária.
- **Não cedo:** o aparelho e o que destrava a chave em cada titular; o PIN conhecido por quem ajuda; o roubo e a troca de aparelho contra a chave nunca copiada.
- **O que mudou:** de quatro para sete personas (quatro titulares, dois verificadores e uma secundária). Cida virou Dona Cida e Edvaldo, Jorge virou Beto, Bruna virou Gerente do funil e Lia do checkout, e Sandra entrou. Lucas absorveu a prova de idade e o hábito de aceitar tudo.

## Versão remontada

### Persona: Dona Cida do pré-pago

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Dona Cida do pré-pago. Senhora de 60 e poucos anos, de óculos para perto, com um Android de entrada numa capinha de carteira. Recebe o benefício pelo banco e chama a neta quando o app "pede coisa nova" (hipótese) |
| Perfil | 60 anos ou mais: 80% dos usuários dessa faixa só acessam pelo celular [4]. Classe DE, com pré-pago, como 69% da classe [4]. Habilidade digital limitada, que acompanha escolaridade e aparelho [4]. A deficiência passa de 10% a partir dos 55 anos; pode ter tremor, como 2,7 milhões com dificuldade de manusear objetos [10] |
| Comportamento | Desconfia de link e de ligação: 82% dos idosos paulistas já tiveram tentativa de golpe [24]. A neta faz os cadastros e conhece o PIN (hipótese). Usa PIN curto ou padrão simples (hipótese). Aceita o que a tela pede [21] |
| Necessidades | Saber, em palavras simples, o que sai e para quem [2]. Certeza de que o pedido é verdadeiro [2]. Botões grandes e tempo para tocar, por causa do tremor [11]. Vínculo assistido na AR quando a captura falha [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Notícia de conta aberta em nome de idoso: 12% dos idosos paulistas sofreram abertura de conta ou empréstimo fraudulento [24]. Mensagens de golpe [20] |
| O que eu ouço | "Não passa os seus dados para ninguém." "Deixa que eu faço pra você" (hipótese) |
| O que eu penso | "É praticamente impossível se proteger", como 68% dos idosos paulistas [24]. "Se eu apertar errado, perco o meu dinheiro" (hipótese) |
| O que eu falo | "Isso é do banco ou é golpe?" "Faz para mim?" (hipótese) |
| Dores | Golpe e conta aberta no próprio nome [24]. Depender de quem conhece o bloqueio que protege a chave (hipótese). Não entender o que autorizou [21] |
| Ganhos | Fazer sozinha, critério de lançamento [2]. Aprender com apoio presencial, como na capacitação do Butão [23]. Entregar só o necessário [1] |

### Persona: Edvaldo do celular de entrada

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Edvaldo do celular de entrada. Homem de uns 40 anos, faz entregas e bicos, com um Android barato de tela trincada e memória sempre cheia (hipótese) |
| Perfil | Classe DE, em que 87% só acessam a internet pelo celular [5]. Aparelho da faixa abaixo de R$ 1.200, 40% das vendas em 2025 [6]. Pode não ter biometria Class 3; aí só o bloqueio de tela libera a chave [7][8]. Pré-pago [4]. Trabalho informal (hipótese) |
| Comportamento | Apaga apps para liberar espaço (hipótese). Recebe e paga por Pix (hipótese). Usa padrão simples no bloqueio (hipótese). Aceita o que o cadastro pede [21] |
| Necessidades | Abrir conta sem ir à agência [17]. App leve, que rode com memória cheia e dados fracos (hipótese). Destravar a carteira com o bloqueio que já usa [8]. Não ter o nome usado em fraude [13] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Aviso de "armazenamento cheio" (hipótese). Cadastros com foto do documento e selfie, alvo de fraude com foto sobreposta [13] |
| O que eu ouço | "Baixa esse app, que abre conta na hora" (hipótese). Amigos com conta aberta no nome: os desbancarizados são o alvo principal da fraude de documento [13] |
| O que eu penso | "Meu celular não aguenta mais um app." "Se pedir muita coisa, eu desisto" (hipótese) |
| O que eu falo | "A câmera não foca." "Por que precisa disso tudo?" (hipótese) |
| Dores | App que trava no aparelho barato (hipótese). Golpe com dados pessoais: 32% tiveram tentativa e 20% foram vítimas [12]. Cadastro que reprova sem explicar (hipótese) |
| Ganhos | Fazer sozinho, no celular simples [2]. Reusar a mesma prova em outro banco [1]. Conta aberta no mesmo dia (hipótese) |

### Persona: Beto do leitor de tela

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Beto do leitor de tela. Adulto de uns 35 anos, cego, com Android intermediário, leitor de tela e fone de um lado só. Navega por gestos, com a voz em alta velocidade (hipótese) |
| Perfil | Um dos 7,9 milhões de brasileiros com dificuldade de enxergar [10]. Maturidade alta com tecnologia assistiva e pouca tolerância a tela inacessível (hipótese). Amparado pela LBI e pela WCAG [11] |
| Comportamento | Desiste de app com botão sem rótulo (hipótese). Prefere a digital ao rosto para desbloquear (hipótese). Evita app que muda o layout a cada versão (hipótese) |
| Necessidades | Tela lida em ordem e botões com nome [11]. Ouvir, antes de confirmar, quem pede, o que sai e o que é opcional [2]. Captura do rosto guiada por voz ou vínculo assistido na AR [2]. Desbloqueio que não dependa de ver a tela [7] |

| Área | Conteúdo |
|---|---|
| O que eu vejo (percebo) | Botões que o leitor chama só de "botão". Selfie que pede "centralize o rosto" (hipótese) |
| O que eu ouço | Siglas lidas sem sentido. "Para sua segurança, vá a uma agência" (hipótese) |
| O que eu penso | "A câmera não me acha, e o app vai achar que eu sou fraude" (hipótese) |
| O que eu falo | "Se não funciona com leitor de tela, não funciona para mim" (hipótese) |
| Dores | Liveness feito para quem enxerga: a proteção contra injeção é necessária [19], mas tem de ser testada com esse público [2]. Depender de terceiro numa etapa de segurança (hipótese). Tela com tempo curto (hipótese) |
| Ganhos | Fazer sozinho, critério de lançamento [2]. Destravar pela digital sem olhar para a tela [7] |

### Persona: Lucas do app de banco

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lucas do app de banco. Cerca de 27 anos, analista num escritório de capital, com celular de ponta com digital ou rosto sempre na mão. Troca de aparelho a cada dois ou três anos (hipótese) |
| Perfil | Maturidade digital alta, com vários apps de banco (hipótese). Aparelho com Class 3 ou Face ID, que libera a chave no hardware [7][22]. Preço médio dos celulares de R$ 2.557 em 2025 [6]. Cerca de 917 mil celulares roubados ou furtados em 2024 [9] |
| Comportamento | Abre e compara contas pelo app (hipótese). Passa por prova de idade, que hoje pede sobretudo documento com foto [25]. Aceita tudo na tela de consentimento [21]. Faz backup de tudo e espera a carteira de volta no aparelho novo (hipótese) |
| Necessidades | Abrir conta e provar a idade em poucos toques (hipótese). Recuperar a carteira depressa depois de roubo ou troca, sabendo que isso refaz o vínculo [2]. Saber o que cada serviço recebeu, no histórico do aparelho [2]. Que o ladrão não use a carteira [7] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Notícias de roubo de celular [9]. Selfie e foto de documento em quase todo cadastro [13][25] |
| O que eu ouço | "Faz backup que você não perde nada" (hipótese). Colegas falando de deepfake que engana a validação facial [14] |
| O que eu penso | "Se roubarem o celular, levam a minha identidade junto?" "Por que tenho de refazer tudo no aparelho novo?" (hipótese) |
| O que eu falo | "Não dá para sincronizar como a passkey?" [30] "Manda o link que eu resolvo pelo app" (hipótese) |
| Dores | Refazer o vínculo na troca de aparelho e na recuperação [2]. Estelionatos de 426.799 em 2018 para 2.166.552 em 2024 [9]. Mandar documento e selfie a cada serviço [25] |
| Ganhos | Abrir conta ou provar a idade com um toque e a biometria. Chave que não serve a quem roubou o aparelho [7][22]. Menos dados espalhados pelas empresas [1] |

### Persona: Gerente do funil

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Gerente do funil. Gerente de onboarding digital de um banco de varejo, entre o painel de conversão, a prevenção à fraude e os prazos de conformidade, com o time técnico de integração ao lado (hipótese) |
| Perfil | Banco grande, maduro mas preso a legado e a conformidade. Domina KYC e conhece pouco de credenciais verificáveis [3]. O banco responde pela verificação de identidade da Res. CMN 4.753 [17]. Decide a compra (hipótese) |
| Comportamento | Mede tudo pelo funil, com conversão e fraude [3]. Compra de fornecedor a captura de documento e selfie (hipótese). Pede documentação e ambiente de teste antes do piloto (hipótese) |
| Necessidades | Menos fraude cadastral: 60% das tentativas miram bancos [31]. Prova que sirva à Res. CMN 4.753 sem guardar documento e selfie [2][17]. Integrar uma vez, por padrão aberto [15][16]. Saber o que "válido" garante e o que não garante [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Foto sobreposta [13] e deepfake contra a selfie [14]. Bancos do Butão abrindo conta remota com a carteira [33] |
| O que eu ouço | O jurídico: "quem responde se a conta for fraudulenta?" [17]. "Cada carteira nova é uma integração nova" [15] |
| O que eu penso | "Quantos clientes já têm essa carteira?" (hipótese). "Uma prova válida diz que quem está do outro lado é o dono?" [2] |
| O que eu falo | "O Banco Central aceita isso como verificação?" [17] "Tem SDK e ambiente de teste?" (hipótese) |
| Dores | Custo de integrar cada carteira e cada emissor [15]. Responsabilidade regulatória [3][17]. Guardar biometria, dado sensível [1] |
| Ganhos | Menos fraude e mais conversão [3]. Menos dado sensível guardado [2]. Estar entre os primeiros, como os bancos do Butão [33] |

### Persona: Lia do checkout

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lia do checkout. Gerente de produto de uma plataforma online de jogos, conteúdo ou comércio, entre o prazo do ECA Digital e a meta de conversão (hipótese) |
| Perfil | Plataforma grande, de maturidade alta. Conhece a obrigação e pouco de ZKP [3]. Sem autodeclaração de idade, sob multa de até 10% do faturamento [18]. Só precisa saber se o usuário é maior de idade [1][27] |
| Comportamento | Escolhe o método de menor atrito que cumpra a lei [3]. Hoje, 11 de 25 serviços terceirizam a aferição e 21 não aferem no cadastro [25]. Acompanha as orientações preliminares da ANPD [26] |
| Necessidades | Receber só o "maior de 18", sem identidade e sem rastreio [26][27]. Integrar uma vez, por padrão aberto [15][16]. Resultado claro de válido ou inválido [2]. Outro método para quem não tem a carteira (hipótese) |

| Área | Conteúdo |
|---|---|
| O que eu vejo | A lei em vigor, com multa [18]. O modelo europeu de prova de idade sem expor a identidade [27] |
| O que eu ouço | O jurídico pede uma checagem "confiável" [26]. O time de crescimento teme perder usuários [3] |
| O que eu penso | "Quantos usuários têm a carteira?" (hipótese). "Se eu guardar a selfie, viro alvo da ANPD" [26] |
| O que eu falo | "Quanto custa por verificação?" "Funciona no app e na web?" (hipótese) |
| Dores | Multa e perda de usuários [3][18]. Regra ainda preliminar [26]. Manter vários métodos (hipótese) |
| Ganhos | Cumprir a lei com menos atrito [3]. Mostrar ao regulador que coleta menos dados [26] |

### Persona: Sandra da AR (secundária)

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Sandra da AR. Agente de registro de uma Autoridade de Registro da ICP-Brasil, no balcão e por videoconferência (hipótese) |
| Perfil | Faz o vínculo inicial com coleta biométrica para o PSBio, pelas regras do ITI [28]. Recebe quem foi barrado na checagem automática [2] |
| Comportamento | Segue o procedimento à risca, porque é auditada (hipótese). Desconfia de imagem em vídeo (hipótese) [19] |
| Necessidades | Procedimento claro para o vínculo assistido, inclusive de quem usa leitor de tela ou tem tremor [2]. Saber que a chave está no hardware do aparelho, pela atestação conferida no vínculo [29]. Proteção contra câmera virtual e vídeo injetado [19] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Fraude de documento e deepfake no cadastro [13][14] |
| O que eu ouço | "Vim aqui porque o app não me reconheceu" (hipótese) |
| O que eu penso | "Se eu aprovar um fraudador, a AR responde na auditoria" (hipótese) |
| O que eu falo | "Preciso conferir o documento original e coletar a biometria" [28] |
| Dores | Fila de barrados (hipótese). Vídeo injetado no canal de captura [19]. Celular que não passa na atestação e precisa de outro caminho (hipótese) |
| Ganhos | Vínculo feito uma vez, sem refazer a cada uso [1]. Trilha de auditoria do que conferiu (hipótese) |

### Hipóteses

- Idade, ocupação, renda, cidade, aparência e falas sem número de fonte são imaginadas. Precisam de revisão com pesquisa com usuários.
- Dona Cida e Edvaldo usam PIN curto ou padrão simples. Se for verdade, o bloqueio de tela é o elo mais fraco no celular sem Class 3. Medir num protótipo, com aparelhos de entrada, quantos têm Class 3 e que força de bloqueio as pessoas usam.
- A neta de Dona Cida conhece o PIN. "O titular confirmou" pode ser outra pessoa; precisa entrar na modelagem de ameaças e ser checado no teste do CRAS.
- O app cabe e roda num aparelho de entrada com memória cheia e dados fracos. Ainda não medimos o tamanho do app nem o tempo de assinatura no hardware desses aparelhos.
- Beto prefere a digital e não consegue enquadrar o rosto. Testar com cinco usuários de leitor de tela, como já decidido [2].
- Lucas espera a carteira de volta pelo backup. Isso choca com a chave nunca copiada [2]; a recuperação precisa de texto e fluxo testados.
- Gerente do funil decide a compra e pede ambiente de teste; Lia do checkout precisa de outro método para quem não tem a carteira. Confirmar em entrevistas com bancos e plataformas.
- Sandra atende por vídeo e vê fila de barrados. Se a AR fica no escopo é decisão da PO.
- Ficam fora: o fraudador, que aparece nas dores (PIN conhecido, celular roubado, vídeo injetado); o adolescente; e o verificador presencial, que depende da apresentação sem internet, "ainda não" [2].
- A dependência do celular varia conforme a fonte: 86% da classe DE na TIC 2024 [4] e 87% na TIC 2025 [5]. Uso os números como indicação, e não como valor exato.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Os dois clientes, titular que confirma no aparelho, menos dado sensível guardado | Críticas, inegociável 2, P5, várias personas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Critério de lançamento, vínculo assistido, chave nunca copiada, significado de "válido", objetivos | Todo o registro |
| 3 | Pesquisa prévia, seção 3 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Banco valoriza fraude e conversão; plataforma, atrito e conformidade; titular teme golpe e perder o celular | Crítica a Helena, acordo, verificadores |
| 4 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia (números da versão de Marina, não reabertos) | Habilidade digital acompanha escolaridade e aparelho; 80% dos 60+ e 86% da DE só pelo celular; 69% da DE no pré-pago | Dona Cida, Edvaldo, hipóteses |
| 5 | [Mobile Time, TIC Domicílios 2025](https://www.mobiletime.com.br/noticias/09/12/2025/tic-domicilios-2025/) | 2025 | Pesquisa nova (rodada anterior) | 87% da classe DE só pelo celular | Edvaldo, hipóteses |
| 6 | [Canaltech, preço médio dos celulares (IDC e Omdia)](https://canaltech.com.br/smartphone/preco-medio-dos-celulares-subiu-88-em-um-ano-no-brasil-aponta-idc/) | 2025 | Pesquisa nova (rodada anterior) | Preço médio de R$ 2.557; abaixo de R$ 1.200 com 40% das vendas | Inegociável 1, Edvaldo, Lucas |
| 7 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Só a biometria Class 3 libera chaves do Keystore | Críticas, inegociável 1, Edvaldo, Beto, Lucas |
| 8 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Sem biometria forte, o bloqueio de tela libera a chave | Críticas, inegociável 1, Edvaldo |
| 9 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Pesquisa nova (rodada anterior) | Cerca de 917 mil celulares roubados ou furtados em 2024; alta dos estelionatos | Inegociável 3, Lucas |
| 10 | [Agência Brasil, 14,4 milhões de pessoas com deficiência (Censo 2022)](https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2025-05/brasil-tem-144-milhoes-de-pessoas-com-deficiencia) | 2025 | Pesquisa nova (rodada anterior) | 7,9 milhões com dificuldade de enxergar; 2,7 milhões de manusear objetos; mais de 10% a partir dos 55 anos | P2, Dona Cida, Beto |
| 11 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps | Dona Cida, Beto |
| 12 | [Cetic.br, Privacidade e Proteção de Dados Pessoais 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais; 20% foram vítimas | Edvaldo |
| 13 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Fraude de documento na abertura de conta, com foto sobreposta; desbancarizados como alvo principal | Edvaldo, Lucas, Gerente do funil, Sandra |
| 14 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Lucas, Gerente do funil, Sandra |
| 15 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | P4, acordo, verificadores |
| 16 | [OpenID Foundation, HAIP 1.0 Final](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | Verificadores |
| 17 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Edvaldo, Gerente do funil |
| 18 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Autodeclaração não basta; multa de até 10% do faturamento | Lia do checkout |
| 19 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Elogio a Helena, P2, P5, Beto, Sandra |
| 20 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público | Dona Cida |
| 21 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Crítica a Helena, Dona Cida, Edvaldo, Lucas |
| 22 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves | Lucas |
| 23 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | Capacitação dos cidadãos para adotar a carteira | Dona Cida |
| 24 | [TI Inside, Seade: 82% dos idosos sofreram tentativas de golpes virtuais](https://tiinside.com.br/12/03/2026/em-sao-paulo-82-dos-idosos-sofreram-tentativas-de-golpes-virtuais/) | 2026 | Pesquisa nova (versão de Caio, não reaberta) | Estado de SP: 82% dos idosos com tentativa; 12% com conta ou empréstimo fraudulento; 68% acham impossível se proteger | Elogio a Caio, Dona Cida |
| 25 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Pesquisa nova (versão de Caio, não reaberta) | Documento com foto é o método mais usado; 21 de 25 não aferem no cadastro; 11 de 25 terceirizam | Elogio a Caio, Lucas, Lia do checkout |
| 26 | [ANPD, Mecanismos confiáveis de aferição de idade: orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização e rastreio vedado; documento preliminar | Lia do checkout |
| 27 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Lia do checkout |
| 28 | [ITI, Res. 114](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) e [IN 05/2021](https://www.gov.br/iti/pt-br/assuntos/legislacao/instrucoes-normativas/IN052021_DOC_05.02__05.03_e_05.05_assinada.pdf) | 2015-2021 | Pesquisa prévia | PSBio, coleta biométrica e emissão por videoconferência | Elogio a Helena, Sandra |
| 29 | [Android Developers, key attestation](https://developer.android.com/privacy-and-security/security-key-attestation) | 2026 | Atividade 2 | Atestação da chave conferida em servidor de confiança | P5, Sandra |
| 30 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Pesquisa prévia | Distingue passkey sincronizada de chave presa ao aparelho | Inegociável 3, P3, Lucas |
| 31 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Atividade 1 | 60% das tentativas contra bancos e financeiras | Gerente do funil |
| 32 | Pesquisa prévia, seção 4 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Lista de padrões e normas que sustenta as fontes 7, 19, 22 e 30 | Conferência das fontes |
| 33 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Três bancos do Butão abriram contas remotamente com a carteira | Gerente do funil |
| 34 | [Teletime, Pesquisa Febraban de Tecnologia Bancária 2025](https://teletime.com.br/11/06/2025/tres-em-cada-quatro-operacoes-bancarias-sao-feitas-com-celular/) | 2025 | Pesquisa nova (versão de Helena, não reaberta) | 75% das transações bancárias de 2024 pelo celular; dado de transações, e não de pessoas | Crítica a Helena |
