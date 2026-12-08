# Atividade 3: Personas, crítica da rodada 1

Marina Quintela Saraiva, Product Owner, pelo pilar de negócio. Rodada 1 de 3.

## Elogios e críticas aos demais

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- Cria a persona de quem usa leitor de tela, que está no critério de lançamento [2]. Eu deixei essa persona de fora, e a versão dele resolve isso melhor.
- O Edvaldo do bico liga o desbancarizado, alvo principal da fraude de documento [9], ao objetivo 1: ele é o cliente que o banco quer incluir e o que mais sofre fraude no cadastro.
- Cada hipótese diz como testá-la e com quantas pessoas. Isso ajuda a planejar o piloto e o seu custo.

**Críticas**

- Do lado do verificador, as personas são o analista e a conformidade, que não decidem a compra. Sem quem decide e paga, não sabemos quem convencer no piloto.
- Os 82% de idosos com tentativa de golpe são do estado de São Paulo, e a persona é nacional. O recorte está escrito, mas o número entra no perfil como traço geral.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- Separa titular, verificador e quem faz o vínculo. Isso mostra que o vínculo assistido na AR tem fila e capacidade, e alguém precisa pagar por isso.
- A dor da Carla, "promessa de privacidade que o mecanismo não cumpre", é um risco de reputação que o negócio precisa evitar ao vender o produto [2].
- O Igor pede para saber o que "válido" garante e o que não garante [2]. Sem isso, o banco não aceita usar a prova na conta pela qual responde [11].

**Críticas**

- O Igor e a Paula são técnicos. A integração é condição para a compra, mas não é o motivo dela, e quem decide e paga não aparece.
- A Sandra da AR não usa a carteira: a carteira não é emissora, e quem confirma e emite é a AR [2]. Como persona, ela traz para o produto o processo do emissor.
- A Carla, que lê as permissões, é minoria, como a própria Helena diz [18]. Como única titular de maturidade alta, ela puxa o desenho para quem menos precisa de ajuda.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- Lê cada persona pelo caminho do fraudador: o PIN que quem ajuda conhece, o celular roubado. A fraude é o que o banco mede [8].
- O Lucas mostra o choque entre o backup e a chave nunca copiada, e trata o desejo como dor, e não como necessidade a atender [2]. Isso aponta uma falha na minha Bia, que pedia "não perder a carteira".
- Traz o peso do celular de entrada nas vendas, o que ajuda a dimensionar o público da Cida.

**Críticas**

- A Bruna junta o banco e a plataforma. Os objetivos 1 e 2 têm leis, medidas e compradores diferentes [2], e uma só persona esconde que a plataforma quer a idade, e não a identidade [17].
- A Bruna é desenvolvedora. Quem decide a adoção e paga fica de fora, como na versão da Helena.

## Defesa e negociação

### Inegociáveis

1. **O que é:** uma persona de verificador para cada objetivo, o banco e a plataforma, separadas, e cada uma com quem decide a adoção e paga.
    - **Por que:** os objetivos 1 e 2 têm medidas diferentes (funil e fraude, de um lado; plataformas integradas, do outro), leis diferentes (Res. CMN 4.753 e ECA Digital) e recebem coisas diferentes (identidade e só a idade) [2][11][15][17]. O produto tem dois lados e o custo de integrar recai sobre quem verifica [12]. No Butão, os bancos foram verificadores desde o início [13]. Que a persona seja quem decide e paga é opinião da minha área.
    - **Importância para o produto:** sem a adesão do verificador, a carteira não tem onde ser usada. É essa persona que guia preço, piloto e a ordem das funcionalidades.
2. **O que é:** nenhuma necessidade de persona contradiz uma decisão "nunca" das atividades 1 e 2, como copiar a chave, comparar o rosto fora do vínculo ou enviar biometria. Um desejo assim entra como dor ou hipótese.
    - **Por que:** o objetivo central inclui o que a equipe já decidiu [1][2]. Opinião da minha área: necessidade de persona vira item de backlog, e um item que contradiz uma decisão fechada reabre a discussão sem motivo novo.
    - **Importância para o produto:** evita retrabalho e evita prometer ao titular e ao verificador o que o produto decidiu não fazer.

### Pontos em disputa

**1. Banco e plataforma: uma ou duas personas**

- **Ponto:** o verificador do banco e o da plataforma ficam separados ou juntos.
- **Minha resposta:** separados, o Gerente do funil e a plataforma do ECA Digital.
- **Por que coloquei:** o banco precisa da identidade e responde pela conta [11]; a plataforma precisa só da idade e não pode guardar identidade [16][17].
- **Importância para o produto:** são dois clientes, com dois motivos de compra e duas medidas de sucesso [2].
- **Resposta dos demais:** Caio e Helena separam. Rafael junta na Bruna e já admite que pode ser preciso separar.
- **Minha posição:** não cedo. Toca o inegociável 1.
- **Proposta que eu assinaria:** duas personas de verificador. As necessidades técnicas que o Rafael pôs na Bruna (padrão aberto, o que "válido" garante, ambiente de teste) entram nas duas.

**2. Quem é a persona do verificador**

- **Ponto:** quem decide e paga ou quem integra e opera.
- **Minha resposta:** quem decide a adoção e paga: o gerente de onboarding e a gerente de produto da plataforma.
- **Por que coloquei:** quem compra mede conversão e fraude e responde ao regulador [3][11]. A integração é condição, e não o motivo da compra.
- **Importância para o produto:** sem saber quem decide, não sabemos a quem vender nem que número mostrar no piloto.
- **Resposta dos demais:** Caio usa o analista e a conformidade. Helena usa o engenheiro e a responsável técnica. Rafael usa a desenvolvedora.
- **Minha posição:** cedo em parte. Mantenho quem decide e paga e trago as necessidades técnicas para dentro da persona. Fica de fora a persona própria do engenheiro de integração.
- **Proposta que eu assinaria:** uma persona por verificador, com quem decide. As perguntas do time técnico entram em "O que eu ouço" e em "Necessidades". Se a Helena e o Rafael precisarem do engenheiro para as funcionalidades técnicas, ele entra como papel secundário dessa persona.

**3. Persona com leitor de tela**

- **Ponto:** quem usa leitor de tela tem persona própria.
- **Minha resposta:** não tinha. Deixei a decisão para a UX Researcher.
- **Por que coloquei:** métodos de pesquisa e acessibilidade estão fora da minha área.
- **Importância para o produto:** está no critério de lançamento [2] e na obrigação legal [22].
- **Resposta dos demais:** Caio (Lia do leitor de tela), Helena (Beto) e Rafael (Jorge) criaram a persona.
- **Minha posição:** cedo. Os três concordam, e a área é do Caio.
- **Proposta que eu assinaria:** a persona do Caio, Lia do leitor de tela, com a dor do Rafael e da Helena sobre a prova de vida que barra quem não enxerga [2].

**4. Baixa maturidade: uma ou duas personas**

- **Ponto:** a idosa e o trabalhador com celular de entrada ficam juntos ou separados.
- **Minha resposta:** uma só, a Dona Cida, com 60 anos ou mais, classe DE e pré-pago.
- **Por que coloquei:** é o critério de lançamento com o CRAS [2].
- **Importância para o produto:** se ela não completa o compartilhamento sozinha, o produto não sai.
- **Resposta dos demais:** Caio separa a idosa e o trabalhador. Helena e Rafael usam uma persona adulta de classe DE.
- **Minha posição:** cedo. A minha combinação de 60 anos, fundamental e classe DE juntava recortes separados [4], e o trabalhador desbancarizado é o alvo principal da fraude de documento [9], ligado ao objetivo 1.
- **Proposta que eu assinaria:** duas personas: a idosa, para o golpe e a dependência de ajuda, e o trabalhador com celular de entrada, para o aparelho, os dados móveis e a abertura de conta.

**5. Titular de maturidade alta**

- **Ponto:** quem é a primeira adotante.
- **Minha resposta:** a Bia do Pix, que aceita tudo nas telas e abre conta e prova idade pelo celular.
- **Por que coloquei:** a maioria aceita tudo [18], e quem adota primeiro leva o banco a ver volume.
- **Importância para o produto:** sem titulares, o verificador não integra.
- **Resposta dos demais:** Caio (Rafa, jovem da prova de idade), Helena (Carla, que lê permissões) e Rafael (Lucas, com roubo e troca de aparelho).
- **Minha posição:** cedo em parte. Mantenho a Bia e trago a troca e o roubo de aparelho do Rafael e a prova de idade do Caio. Fica de fora a leitora de permissões como persona principal.
- **Proposta que eu assinaria:** a Bia, que aceita tudo, usa os dois casos e teme perder o celular. A Carla fica como hipótese de minoria.

**6. Persona da AR**

- **Ponto:** a agente de registro da AR é persona.
- **Minha resposta:** não é persona.
- **Por que coloquei:** a carteira não é emissora; quem confirma e emite é a AR [2]. Ela é parceira, e não usuária.
- **Importância para o produto:** o vínculo assistido tem custo e capacidade, e alguém paga por eles (hipótese).
- **Resposta dos demais:** só a Helena criou a Sandra da AR.
- **Minha posição:** cedo em parte. A AR entra como parceira nas anotações, com as necessidades de procedimento e de capacidade. Fica de fora como persona da carteira.
- **Proposta que eu assinaria:** a AR fica registrada como parceira de operação, fora do conjunto de usuários, com as necessidades da Sandra levadas ao vínculo assistido. Se o facilitador preferir persona, assino desde que marcada como parceira, e não usuária.

**7. Troca de aparelho**

- **Ponto:** a carteira "volta" no aparelho novo ou o vínculo é refeito.
- **Minha resposta:** a Bia precisava de "não perder a carteira ao trocar de celular".
- **Por que coloquei:** perder a carteira é a dor de quem troca de aparelho.
- **Importância para o produto:** recuperação está em 3 no ranking de trade-offs [2].
- **Resposta dos demais:** Rafael põe o desejo de backup como dor, porque a chave nunca é copiada [2].
- **Minha posição:** cedo. O texto do Rafael respeita o inegociável 2, e o meu não.
- **Proposta que eu assinaria:** "recuperar a carteira refazendo o vínculo" como necessidade e "querer a carteira de volta pelo backup" como fala e hipótese.

### Pontos de acordo

- A titular de baixa maturidade em celular de entrada, do critério do CRAS, está em todas as versões [2].
- O vínculo assistido na AR é a saída de quem a checagem barra [2].
- A maioria aceita tudo nas telas de consentimento [18].
- O golpe é dor real do titular [7][19].
- O custo de integrar carteira por carteira recai sobre quem verifica [12], e o banco responde pela conta [11].
- Quem ajuda o titular pode conhecer o bloqueio da tela: hipótese para a modelagem de ameaças, que fica com a Helena e o Rafael.
- Ficam de fora o verificador presencial, porque a apresentação sem internet é "ainda não" [2], e o adolescente, que a prova protege e que não é titular nos primeiros casos.

## Posição e convergência

- Não cedo: verificador do banco e da plataforma separados, cada um com quem decide e paga (inegociável 1).
- Cedo: persona com leitor de tela, a do Caio; baixa maturidade em duas personas; a troca de aparelho sem backup da chave.
- Cedo em parte: as necessidades técnicas entram nas personas de verificador; a Bia ganha roubo, troca de aparelho e prova de idade; a AR entra como parceira, e não como persona.
- Da versão atual para a remontada: entram a Lia do leitor de tela e o Edvaldo do bico, a Dona Cida fica só idosa, a persona da plataforma vira Nina do checkout para não repetir o nome Lia, e a AR vai para as anotações.

## Versão remontada

São seis personas, dos dois lados do produto. Do lado dos titulares, elas variam por maturidade digital e por aparelho. Do lado dos verificadores, entram os dois primeiros casos dos objetivos: o banco e a plataforma obrigada pelo ECA Digital [2]. O produto só funciona se os dois lados aderirem, e por isso cada persona traz o motivo dela para entrar.

### Persona: Bia do Pix

Titular de maturidade digital alta. É a primeira adotante provável e quem leva o banco a ver volume.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Bia do Pix. Cerca de 30 anos, com um celular intermediário sempre na mão. Resolve banco, compras e governo pelo app, no ônibus ou no intervalo do trabalho (hipótese) |
| Perfil | De 25 a 34 anos, com ensino médio ou superior (hipótese). Usa a internet pelo celular e pelo computador, como 40% dos usuários [4]. Conhece a conta gov.br e a validação facial [21]. Tem conta em mais de um banco (hipótese) |
| Comportamento | Faz transações pelo celular, por onde passam 78% das transações bancárias [6]. Aceita tudo nas telas de consentimento [18]. Já recebeu tentativa de golpe com dados pessoais, como 32% dos usuários [7]. Passa por prova de idade em plataformas que não aceitam mais autodeclaração [15] |
| Necessidades | Abrir conta em minutos, sem fotografar o documento de novo (hipótese). Provar a idade sem mostrar o documento [17]. Entregar só o que o serviço precisa [1]. Recuperar a carteira refazendo o vínculo ao trocar ou perder o celular [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Todo app pede foto do documento e selfie [1]. Notícias de golpe e de deepfake contra a validação facial [10][19] |
| O que eu ouço | Amigos que tiveram conta aberta no nome deles (hipótese). "Faz backup que você não perde nada" (hipótese) |
| O que eu penso | "Quantas empresas já têm a foto do meu rosto?", já que a biometria é o dado sensível mais guardado pelas empresas [7]. "Se roubarem o celular, levam a minha identidade?" (hipótese) |
| O que eu falo | "Aceita logo, senão não abre." "Não dá para levar a carteira pelo backup?" (hipótese) |
| Dores | Repetir o cadastro em cada app (hipótese). Medo de golpe [7]. Refazer o vínculo ao trocar de aparelho [2] |
| Ganhos | Abrir conta em poucos passos (hipótese). Receber só o "maior de 18" na plataforma [17]. Ver o histórico do que compartilhou [2] |

### Persona: Dona Cida, aposentada

Titular de maturidade digital baixa, com 60 anos ou mais. Faz parte do critério de lançamento: se ela não completa o compartilhamento sozinha, o produto não sai [2].

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Dona Cida. Senhora de mais de 60 anos, de óculos para perto, que recebe o benefício pelo banco e pede ajuda à neta para usar app novo (hipótese) |
| Perfil | 60 anos ou mais, faixa em que 78,1% têm celular [5]. Usa a internet só pelo celular, como 80% dos usuários dessa faixa [4]. Ensino fundamental (hipótese) |
| Comportamento | Usa mensagens e Pix, como 84% dos brasileiros [4]. Começa o serviço pela internet e termina no balcão (hipótese). Desconfia de link e de app novo por medo de golpe [19]. Pede ajuda a parentes, que podem ficar sabendo do bloqueio da tela (hipótese) |
| Necessidades | Fazer o vínculo inicial com ajuda presencial, na AR [2]. Telas com poucas palavras e linguagem simples [2]. Saber se o pedido é verdadeiro ou golpe [2][19]. Aprender o primeiro uso com apoio [20] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Telas cheias de termos que não entende (hipótese). Avisos de golpe na TV e no WhatsApp [19] |
| O que eu ouço | "Não passe seus dados para ninguém" (hipótese). A neta dizendo "deixa que eu faço" (hipótese) |
| O que eu penso | "Se eu apertar errado, perco o meu dinheiro." "Isso é do banco ou é golpe?" (hipótese) |
| O que eu falo | "Moça, faz para mim?" "Isso é do banco mesmo?" (hipótese) |
| Dores | Golpe com dados pessoais [7]. Ter de entregar a senha a outra pessoa (hipótese). Não entender o que autorizou [18] |
| Ganhos | Fazer sozinha, sem depender de ninguém [2]. Acessar o banco sem ir à agência (hipótese). Aprender com apoio, como no programa do Butão [20] |

### Persona: Edvaldo do bico

Titular de maturidade digital baixa a média, classe DE, com celular de entrada. Faz parte do critério de lançamento [2] e é o cliente que o banco quer incluir e o que mais sofre fraude no cadastro [9].

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Edvaldo do bico. Homem de uns 40 anos, faz entregas e consertos, com um Android barato de tela trincada e memória cheia (hipótese) |
| Perfil | Classe DE, em que 86% usam a internet só pelo celular [4]. Plano pré-pago, como 69% das classes DE [4]. Trabalho informal (hipótese). O celular pode não ter biometria forte, e então vale o bloqueio de tela [2] |
| Comportamento | Recebe e paga por Pix [4]. Termina no balcão o que começa online: nas classes DE, só 1% faz impostos e taxas inteiramente pela internet [4]. Apaga apps para liberar espaço (hipótese). Aceita o que o cadastro pedir para ter a conta [18] |
| Necessidades | Abrir conta para receber pagamentos sem ir à agência (hipótese). App leve, que funcione com pouco pacote de dados [4]. Destravar a carteira pelo bloqueio de tela que já usa [2]. Não ter o nome usado em fraude [9] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Cadastros que pedem foto do documento e selfie e falham com câmera ruim (hipótese). Conhecidos com conta aberta no nome deles [9] |
| O que eu ouço | "O banco tal abre conta na hora" (hipótese). "Baixa esse app que é mais fácil" (hipótese) |
| O que eu penso | "Se pedir muita coisa, eu desisto." "Meu celular não aguenta mais um app" (hipótese) |
| O que eu falo | "A câmera não foca." "Por que precisa disso tudo?" (hipótese) |
| Dores | O pacote de dados que acaba [4]. Apps que não rodam em celular simples (hipótese). Cadastro que reprova sem explicar (hipótese) |
| Ganhos | Conta aberta no mesmo dia, sem agência, como nos bancos do Butão [13]. Reusar a mesma prova em outro banco [1] |

### Persona: Lia do leitor de tela

Titular cega, de maturidade média a alta com a sua tecnologia assistiva. Faz parte do critério de lançamento [2].

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lia do leitor de tela. Mulher de uns 30 anos, cega, que ouve o celular em alta velocidade com fone de um lado só (hipótese) |
| Perfil | Usa o leitor de tela do Android ou do iPhone (hipótese). Amparada pela LBI e pela WCAG, que obrigam a acessibilidade em apps [22]. Escolaridade média ou superior (hipótese) |
| Comportamento | Navega por gestos e voz (hipótese). Desiste de app com botão sem rótulo (hipótese). Usa o banco pelo celular, como 78% das transações [6]. Prefere a digital ao rosto para desbloquear (hipótese) |
| Necessidades | Toda a tela lida na ordem certa pelo leitor [22]. Ouvir, antes de confirmar, quem pede, o que sai e o que é opcional [2]. Vínculo inicial com proteção contra vídeo injetado testada com quem usa leitor de tela, ou vínculo assistido na AR [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo (percebo) | Botões que o leitor anuncia só como "botão" (hipótese). Captura de selfie sem guia de voz (hipótese) |
| O que eu ouço | "Para sua segurança, vá até uma agência" (hipótese). A lei diz que o app tem de ser acessível [22] |
| O que eu penso | "Vou ter de entregar o celular a um estranho para validar?" (hipótese) |
| O que eu falo | "Não consigo enquadrar o rosto se não sei onde está a câmera" (hipótese) |
| Dores | Prova de vida feita para quem enxerga, que barra quem é legítimo [2]. Depender de outra pessoa numa etapa de segurança (hipótese) |
| Ganhos | Fazer sozinha o vínculo e o compartilhamento [2]. Usar o mesmo banco e as mesmas plataformas que todo mundo (hipótese) |

### Persona: Gerente do funil

Verificador do primeiro objetivo: o banco. Decide a adoção e paga a integração. Sem ele, a carteira não tem onde ser usada.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Gerente do funil. Gerente de onboarding digital (o cadastro de cliente novo) de um banco de varejo, entre o painel de conversão, a prevenção à fraude e os prazos de conformidade (hipótese) |
| Perfil | Banco grande e maduro, mas preso a legado e a conformidade [3]. Domina KYC (Conheça seu Cliente) e regulação e conhece pouco de credenciais verificáveis [3]. O banco responde pela verificação de identidade da Res. CMN 4.753 [11]. Decide a compra e paga por verificação (hipótese) |
| Comportamento | Mede tudo pelo funil, com conversão e abandono em cada etapa [3]. Trata a cibersegurança como prioridade, como 100% dos bancos pesquisados [6]. Só adota o que o regulador aceita ou o que outros bancos já usam (hipótese). Leva cada fornecedor novo ao time técnico e ao jurídico (hipótese) |
| Necessidades | Reduzir a fraude cadastral, já que 60% das tentativas miram bancos [8]. Uma prova que sirva à Res. 4.753 sem guardar documento e selfie [2][11]. Integrar uma vez, por padrão aberto [12]. Saber o que o "válido" garante e o que não garante [2]. Uma métrica de ganho sobre o fluxo atual [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Foto sobreposta e deepfake contra a selfie [9][10]. Bancos de 13 países europeus testando a abertura de conta com carteira [14] |
| O que eu ouço | O jurídico: "quem responde se a conta for fraudulenta?" [11]. O time técnico: "qual padrão seguem e onde está o ambiente de teste?" (hipótese) |
| O que eu penso | "Quantos clientes já têm essa carteira?" "Se eu receber menos dados, perco o controle da fraude?" (hipótese) |
| O que eu falo | "O Banco Central aceita isso como verificação?" [11]. "Mostre a queda da fraude no piloto" (hipótese) |
| Dores | O custo de integrar várias carteiras e emissores [12]. A responsabilidade regulatória pela abertura [11]. Guardar biometria, que é dado sensível [1] |
| Ganhos | Menos fraude e menor custo de onboarding [3]. Mais conversão [3]. Estar entre os primeiros, como os bancos do Butão [13] |

### Persona: Nina do checkout

Verificador do segundo objetivo: a plataforma obrigada a aferir a idade. Precisa da idade, e não da identidade.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Nina do checkout. Gerente de produto de uma plataforma online de comércio, jogos ou conteúdo, entre o prazo do ECA Digital e a meta de conversão (hipótese) |
| Perfil | Plataforma média ou grande, de maturidade alta [3]. Conhece a obrigação e pouco de ZKP (prova de conhecimento zero) e de credenciais [3]. Sujeita ao ECA Digital, que não aceita autodeclaração [15]. Só precisa saber se o usuário é maior de idade [1][17] |
| Comportamento | Procura a solução de menor atrito que cumpra a lei [3]. Acompanha as orientações da ANPD, ainda preliminares [16]. Tende a contratar um serviço pronto (hipótese). Mede o efeito da checagem na conversão (hipótese) |
| Necessidades | Uma prova de idade que a ANPD considere confiável [16]. Não guardar documento nem rosto [16]. Integrar uma vez, sem integrar carteira por carteira [12]. Saber o que o "válido" garante [2]. Outro método para quem não tem a carteira (hipótese) |

| Área | Conteúdo |
|---|---|
| O que eu vejo | A lei em vigor, com multa de até 10% do faturamento [15]. O modelo europeu de prova de idade que não expõe a identidade [17] |
| O que eu ouço | O jurídico pede uma checagem "confiável" [16]. O time de crescimento teme perder usuários [3] |
| O que eu penso | "Se poucos usuários tiverem a carteira, mantenho outro método" (hipótese). "Se eu guardar a selfie, viro alvo da ANPD" [16] |
| O que eu falo | "Quanto custa por verificação?" "Funciona no app e na web?" (hipótese) |
| Dores | Multa e perda de usuários [3][15]. A regra ainda preliminar [16]. O custo de manter vários métodos (hipótese) |
| Ganhos | Cumprir a lei com menos atrito [3]. Receber só o "maior de 18" [17]. Mostrar ao regulador que coleta menos dados [16] |

### Anotações para a discussão

- **Quem paga continua aberto.** Os verificadores pagam pela integração, e os titulares não pagam. O modelo de cobrança precisa ser validado com bancos e plataformas.
- **O produto tem dois lados.** A Gerente do funil e a Nina perguntam quantos titulares têm a carteira, e a Bia só adota se houver onde usar. O piloto precisa juntar os dois lados.
- **A AR é parceira, e não persona.** A agente de registro opera o vínculo inicial e o vínculo assistido [2][23]. Precisa de procedimento claro e de capacidade para a fila de quem a checagem barra. Quem paga o vínculo assistido é pergunta aberta (hipótese).
- **Ficaram fora** o verificador presencial, porque a apresentação sem internet é "ainda não" [2], e o adolescente, que a prova protege e que não é titular nos primeiros casos.

### Hipóteses

- A aparência, a rotina e as falas de todas as personas são imaginadas. Precisam ser revistas com pesquisa com usuários.
- A Bia abre conta por vantagem, teme o roubo do celular e espera a carteira de volta pelo backup. O backup da chave não será atendido [2]; a dor precisa de texto e fluxo claros.
- A Dona Cida e o Edvaldo pedem ajuda a quem pode conhecer o bloqueio da tela. Se for verdade, "o titular confirmou" pode ser outra pessoa; isso vai para a modelagem de ameaças.
- O Edvaldo trabalha na informalidade, tem celular sem biometria forte e precisa de conta para receber.
- A Lia usa leitor de tela, prefere a digital e desiste de botão sem rótulo.
- A Gerente do funil decide a compra, paga por verificação e só adota o que o regulador aceita.
- A Nina contrata um serviço pronto, mede a conversão e mantém outro método para quem não tem a carteira.
- Nas personas de verificador, o medo de que um app a mais derrube a conversão é suposição: não há dado público sobre a adesão a uma carteira que ainda não existe.
- Os dados de acesso à internet são da TIC Domicílios 2024 [4]. Helena e Rafael citam a edição 2025, com números maiores, e Rafael aponta divergência no recorte. Proponho unificar a fonte na próxima rodada.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Empresas pedem mais dados do que precisam; o titular escolhe; a plataforma recebe só a prova de idade | Inegociável 2, Bia, Edvaldo, Gerente do funil, Nina |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Objetivos, critério do CRAS, vínculo assistido na AR, chave nunca copiada, recuperação refaz o vínculo, significado de "válido", AR como emissora | Críticas, inegociáveis, pontos 1 a 7, todas as personas |
| 3 | Pesquisa prévia, seções 2 e 3 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Perfis do banco e da plataforma: conhecimento, o que valorizam e temem | Ponto 2, Gerente do funil, Nina |
| 4 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Acesso só pelo celular (86% nas classes DE, 80% aos 60 anos ou mais); 69% das DE no pré-pago; 1% das DE faz impostos inteiramente online; 84% usaram Pix | Ponto 4, Bia, Dona Cida, Edvaldo |
| 5 | [Mobile Time, IBGE: 167,5 milhões de brasileiros possuem celular](https://www.mobiletime.com.br/noticias/24/07/2025/brasileiros-celular-ibge/) | 2025 | Atividade 3, versão individual | 78,1% de quem tem 60 anos ou mais tem celular | Dona Cida |
| 6 | [Deloitte, Pesquisa Febraban de Tecnologia Bancária 2026](https://www.deloitte.com/br/pt/about/press-room/pesquisa-febraban-2026-volume-1.html) | 2026 | Atividade 3, versão individual | 78% das transações de 2025 pelo celular; cibersegurança relevante para 100% dos bancos | Bia, Lia, Gerente do funil |
| 7 | [Cetic.br, Privacidade e Proteção de Dados Pessoais 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais; biometria é o dado sensível mais guardado | Pontos de acordo, Bia, Dona Cida |
| 8 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Atividade 1 | 60% das tentativas contra bancos e financeiras | Crítica ao Rafael, Gerente do funil |
| 9 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Desbancarizados são o alvo principal; foto sobreposta na abertura de conta | Elogio ao Caio, ponto 4, Edvaldo, Gerente do funil |
| 10 | [Canaltech, Fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Bia, Gerente do funil |
| 11 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Elogio à Helena, inegociável 1, pontos 1 e 2, Gerente do funil |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira e emissor recai sobre quem verifica. Texto de fornecedor | Inegociável 1, pontos de acordo, Gerente do funil, Nina |
| 13 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Três bancos do Butão abriram contas remotamente com a carteira | Inegociável 1, Edvaldo, Gerente do funil |
| 14 | [Gov. Luxemburgo, piloto POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | 13 Estados-membros testaram a abertura de conta com carteira | Gerente do funil |
| 15 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Autodeclaração não basta; multa de até 10% do faturamento | Inegociável 1, Bia, Nina |
| 16 | [ANPD, Mecanismos confiáveis de aferição de idade: orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização e rastreio vedado; documento preliminar | Ponto 1, Nina |
| 17 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Crítica ao Rafael, inegociável 1, ponto 1, Bia, Nina |
| 18 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Crítica à Helena, ponto 5, pontos de acordo, Bia, Dona Cida, Edvaldo |
| 19 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Pontos de acordo, Bia, Dona Cida |
| 20 | [Biometric Update, capacitação de cidadãos no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | Capacitação para público de maturidade baixa a média | Dona Cida |
| 21 | [Serpro, recorde de usuários ouro no gov.br](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) | 2025 | Pesquisa prévia | O público já conhece a conta gov.br e a validação facial | Bia |
| 22 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | Ponto 3, Lia |
| 23 | [ITI, Resolução 114](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) | 2015 | Pesquisa prévia | Base do vínculo inicial biométrico na ICP-Brasil (PSBio) | Anotações (AR) |
