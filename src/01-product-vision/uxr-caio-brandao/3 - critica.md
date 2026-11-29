# Atividade 1: Visão de produto, crítica rodada 2 (Caio Brandão Lemos, UX Researcher)

Rodada `2` de no máximo `3`. Leio as versões remontadas da rodada 1 pela lente de quem vai usar: quem é a pessoa, o que ela entende do que está fazendo e quem fica de fora. Versões lidas: a seção `## Versão remontada` de `po-marina-quintela/2 - critica-1.md`, `arq-helena-vasconcelos/2 - critica-1.md` e `dev-rafael-takahashi/2 - critica-1.md`. A minha versão atual é a seção `## Versão remontada` de `uxr-caio-brandao/2 - critica-1.md`, o registro da rodada anterior (o prompt da etapa aponta para este próprio arquivo, que ainda não existia). Não alterei nenhuma das versões lidas.

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Respondeu à crítica que fiz na rodada 1: "custa caro e gera abandono no cadastro" passou a ser hipótese, com a busca sem resultado registrada. É o que eu espero de uma afirmação sobre o comportamento do usuário no funil: sem dado, é hipótese.
- Usou o dado da Cetic.br como dor do titular e manteve a adesão como hipótese. Agora o dado tem a fonte primária, que eu li nesta rodada: 32% dos usuários de internet tiveram tentativas de golpe com seus dados pessoais em 2025, e 20% foram vítimas efetivas [1].
- Pôs a fraude no vínculo inicial entre as métricas. Do lado do usuário, é também o ponto em que o titular volta quando perde o celular, porque a recuperação exige refazer o vínculo [24].

**Críticas**

- **"Em um único passo do cliente" continua no "que" e na frase, sem resposta à crítica da rodada 1.** Pela descrição do produto, a carteira mostra o que é obrigatório e o que é opcional, e a pessoa decide se compartilha e se envia os opcionais [24]. Essa decisão é um passo que precisa ser lido. Prometer ao banco um passo único empurra o desenho para o "aceitar tudo" [6] [7], e mesmo em carteiras os usuários já compartilham mais do que o necessário [14]. Opinião da minha área, com o apoio dessas fontes.
- **"Confirma a identidade uma única vez" não é o que o titular vai viver.** A renovação e a recuperação, como após perder o aparelho, exigem refazer o vínculo inicial [24], e perder o celular é um dos medos do titular que a pesquisa prévia registra [23]. O Rafael apontou o mesmo na rodada 1, e a frase não mudou. Para o titular, o "uma única vez" vira uma surpresa no pior momento, quando ele já perdeu o celular.
- **A ligação entre o dado de golpe e a adesão é mais fraca do que a anotação sugere.** A fonte primária mostra que os canais mais citados são aplicativos de mensagens (84%) e ligações telefônicas (79%) [1], ou seja, engenharia social, que a carteira não impede sozinha. Além disso, a pesquisa é um painel online com 2.500 usuários de internet de 16 anos ou mais [1]: quem não está na internet, ou quase não está, não entra nela. O dado mostra a dor de quem já está online, e não de todo o público.
- **O "Para" deixa de fora o verificador leigo.** Bancos e plataformas grandes cabem no caminho inicial dela, mas o pequeno comércio também verifica, e ele teme não saber se a prova é válida [23] e precisa ver o resultado na hora [12]. Não peço que entre na frase dela. Aponto que, se a visão fala com o verificador, o que ele precisa ver na tela também é parte da mensagem.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- Conferi a frase do RFC 9901 que ela trouxe na rodada 1. Está na seção 10.1: o comportamento de vinculação "may not align with what users naturally anticipate or are guided to expect from user-interface interactions, potentially causing them to make decisions they might not otherwise make" [22]. O complemento, que ela não citou, é o mais forte para a minha área: o usuário pode tomar decisões que não tomaria se entendesse. É um argumento técnico a favor de testar a compreensão da tela de pedido.
- O "cujo" com a leitura do QR da CIN continua sendo o fato mais concreto de excesso de dados entre as quatro versões [13].
- Continua sem prometer desvinculação na frase, e separa nas notas o que dá para prometer do que não dá [22]. Do lado do usuário, não prometer o que ele vai entender como mais do que é.

**Críticas**

- **"Sem controlar quem os guarda ou cruza" põe no problema algo que o produto só resolve em parte.** As notas dela dizem que a desvinculação entre emissor e verificador não é alcançável com SD-JWT e mdoc [22]. Quem lê a visão entende que a carteira resolve o cruzamento. Pela mesma seção do RFC que ela cita, é justamente essa diferença entre o que o usuário espera e o que acontece que leva a decisões que ele não tomaria [22]. Sugestão da minha área: falar de "quem guarda" e deixar o "cruza" para as notas, ou qualificar.
- **"Depois de um desbloqueio biométrico" exclui quem não tem leitor.** Conferi a fonte que o Rafael trouxe: no Android 16, um aparelho com bloqueio de tela seguro apenas "SHOULD include a biometric sensor" [21], ou seja, o sensor não é obrigatório. O Rafael ajustou a versão dele para admitir o bloqueio de tela. A dela ainda condiciona o benefício à biometria, e quem fica de fora é quem tem o celular mais simples.
- **O "Para" continua sem dizer quem fica de fora, e há dado novo.** Na pesquisa da Cetic.br, golpes por sites ou aplicativos falsos foram mais citados por quem acessa a internet só pelo celular (80%) do que por quem usa celular e computador (68%), e o relatório liga isso a "condições de conectividade restritas" que "podem dificultar práticas de verificação de segurança" [1]. O titular com menos recursos é o mais exposto, inclusive a um app falso de carteira. "As pessoas no Brasil" não o nomeia.
- **A categoria e a diferença-chave continuam em vocabulário do time.** "Credenciais verificáveis" e "presunção de veracidade" não foram ajustados, e a crítica da rodada 1 não foi respondida. Mesmo com participantes que eram funcionários do NIST, rótulos de carteira confundiram, e a recomendação foi padronizar a terminologia [15]. O termo é preciso para a arquitetura, mas a visão é a mensagem para os clientes. Opinião da minha área, com essa fonte de apoio.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- Admitiu o bloqueio de tela quando o aparelho não tem biometria, com fonte que eu conferi [21]. É a mudança mais inclusiva desta rodada entre as versões dos demais, e eu a trago para a minha.
- A anotação sobre engenharia social se confirma na fonte primária: aplicativos de mensagens (84%) e ligações (79%) são os canais mais citados de golpe com dados pessoais [1]. A crítica que ele fez à minha versão estava certa.
- Corrigiu na lacuna o "a cada acesso" sobre o gov.br, que eu tinha apontado na rodada 1.

**Críticas**

- **A frase final ainda diz que a validação facial "envia o rosto pela rede a cada verificação".** A lacuna foi corrigida para "a cada cadastro ou validação", mas a frase não. A fonte dele descreve a validação facial do gov.br como o meio de mudar o nível da conta, de forma definitiva [10]. Lacuna e frase dizem coisas diferentes.
- **"Entrega foto do documento e selfie a cada serviço" continua no "cujo" como fato.** As fontes mostram que esse fluxo existe e é atacado na abertura de conta [17] [18], e não com que frequência o cidadão passa por ele. É a mesma hipótese que eu tenho na minha versão, e eu a marco como tal.
- **A frase continua sem a tela de pedido.** Mostrar o que o serviço quer coletar, separando o obrigatório do opcional, está no centro da descrição do produto [24]. Para quem usa, essa tela é o que ele vê do produto. A crítica da rodada 1 não foi respondida.
- **Um ponto que soma à anotação dele:** sites e aplicativos falsos são o terceiro canal de golpe mais citado (71%) e chegam a 80% entre quem só usa o celular [1]. Uma carteira que guarda a identidade é um alvo natural de app falso. É risco para as próximas atividades, nas duas áreas.

## Resposta às críticas recebidas

**Da Marina (PO)**

- **"Não responde quem paga."** Rejeito para a frase. Quem paga é modelo de receita, fora da minha área. A visão é a mensagem para quem vai usar, e a descrição centra a carteira na pessoa [24]. O verificador segue nas anotações e vai para as personas.
- **"Cidadão sem recorte não indica por qual característica o caminho inicial começa."** Aceito em parte. A atividade pede isso, e a minha versão deixava implícito. A característica pela qual eu começaria é a tela de pedido com a prova do necessário: ver antes o que sai e entregar só o pedido. Registro nas anotações, como opinião da minha área, onde essa característica aparece mais para o titular. O caso de uso de entrada é decisão do negócio.
- **"A frase final tira o gov.br e a CIN."** Aceito. A frase final agora nomeia a CIN digital como a alternativa que o titular já tem.
- **"A alternativa de foto e selfie tem fonte que ajuda."** Aceito em parte. A fonte mostra que o fluxo existe e é atacado na abertura de conta [17], e a do Rafael mostra o ataque ao gov.br [18]. Isso passa a ser fato na lacuna. Que o titular repita esse fluxo a cada serviço e o veja como a alternativa continua hipótese, para o teste que eu proponho.
- **"Citar a Cetic.br, e não a notícia."** Aceito. Li o resumo executivo da própria Cetic.br [1]. Os números se confirmam, com uma divergência que registro na seção de fontes: o relatório diz que "32% dos usuários vivenciaram tentativas" e "20% foram vítimas efetivas" como proporções paralelas, e a notícia lê os 20% como parte dos 32% [2]. Sigo a fonte primária.

**Da Helena (Arquiteta)**

- **"A biometria não prova nada ao verificador."** Aceito. Corrigi a lacuna "que": a biometria destrava a carteira no aparelho, e o que vai ao serviço é o dado ou a prova.
- **"A diferença-chave não separa das carteiras equivalentes."** Aceito que a tela de pedido não é exclusiva: a EUDI promete o mesmo, e eu já registrava isso na lacuna "que" [3]. Mantenho a tela na diferença-chave porque o "diferentemente do" da minha versão é a alternativa que o titular brasileiro usa hoje, a CIN digital, e contra ela a diferença vale [13]. A âncora ICP-Brasil já estava na lacuna e continua lá, porque é o que dá confiança ao verificador. Registro como hipótese que uma tela testada com quem tem pouco letramento seria uma diferença real, porque as carteiras atuais ainda confundem e levam a compartilhar demais [14] [15].
- **"Registrar a premissa da ponte ICP-Brasil."** Aceito. Está nas anotações.

**Do Rafael (Desenvolvedor)**

- **"Misturar papéis da biometria" e "admitir o bloqueio de tela".** Aceito os dois. Conferi que o Android não obriga o sensor [21]. Para mim, isso é inclusão: o caminho sem biometria é o de quem tem o celular mais simples.
- **"A alternativa de foto e selfie tem fonte."** Mesma resposta dada à Marina.
- **"O dado de golpe tem ligação fraca com o que o produto resolve."** Aceito. Na fonte primária, os canais principais são mensagens e ligações [1], e a carteira não impede que a pessoa seja convencida a liberar os dados. Tirei da frase final a ideia de que o produto protege de golpes. O dado de golpe fica no "cujo" como contexto, e a engenharia social entra como risco nas anotações. No lugar, a frase passou a falar de "quem guarda os dados", que tem dado novo: a biometria é o dado sensível que as empresas brasileiras mais guardam [1].

## Posição sobre a minha versão

**Defendo a minha versão.**

O cliente final, o problema e o benefício são os mesmos: o titular, incluindo quem tem pouco letramento, celular simples ou deficiência, que entrega mais dados do que precisa sem entender o que aceitou, e uma carteira que mostra o pedido e entrega só o necessário. As críticas aceitas corrigem termos e fontes, e não o escopo. Nenhuma crítica trouxe evidência de que o titular não seja quem precisa entender a mensagem. O dado novo da Cetic.br reforça a minha escolha de nomear quem fica de fora: quem só usa celular é mais citado como alvo de sites e apps falsos [1].

**O que mudou da versão atual para a versão remontada, e por quê:**

1. **"Para":** acrescentei que o celular simples pode nem ter leitor biométrico [21], pela crítica do Rafael e da Helena, conferida.
2. **"cujo":** troquei a notícia pela fonte primária da Cetic.br [1] e acrescentei que a biometria é o dado sensível mais guardado pelas empresas [1], o que sustenta o "sem saber quem guarda". O golpe ficou como contexto, com os canais principais [1], pela crítica do Rafael.
3. **"que":** a biometria passou a destravar a carteira, e não a provar, pela crítica da Helena e do Rafael. Entrou o bloqueio de tela para quem não tem leitor [21].
4. **"diferentemente do":** a captura de documento e selfie passou a ter fonte de que o fluxo existe e é atacado [17] [18], e só a frequência e a percepção do titular continuam hipótese, pela crítica da Marina e do Rafael.
5. **"O nosso produto":** troquei "pela cadeia ICP-Brasil" por "pela assinatura do emissor até a AC Raiz da ICP-Brasil", que é o que a descrição diz [24].
6. **Frase final:** nomeia a CIN digital, pela crítica da Marina. Tirei "fica exposto a golpes", pela crítica do Rafael, e pus "sem saber quem os guarda".
7. **Anotações:** entraram a característica do caminho inicial, a premissa da ponte ICP-Brasil, o risco de engenharia social e de app falso, a recuperação após perder o celular e a ressalva sobre a amostra online da Cetic.br.

## Versão remontada

### Lacunas

| Lacuna | O que responder | Preenchimento |
|---|---|---|
| Para | Quem é o cliente final | O cidadão brasileiro que precisa provar quem é ou provar um dado seu (como a idade) para usar serviços, incluindo quem tem pouco letramento digital, celular simples, que pode nem ter leitor biométrico, ou deficiência [8] [9] [21] |
| cujo | O problema que precisa ser resolvido | Precisa entregar mais dados do que o serviço exige, sem entender o que está aceitando nem saber quem guarda esses dados. Até no documento digital oficial, a leitura do QR da CIN mostra CPF e data de nascimento [13]. Do outro lado, a biometria é o dado sensível que as empresas brasileiras mais guardam, em 31% delas [1]. As telas de consentimento quase nunca ajudam: só 11,8% atendem a requisitos mínimos, a maioria das pessoas aceita tudo [6] [7], e até em carteiras digitais os usuários tendem a compartilhar mais do que o necessário [14]. Tudo isso acontece num contexto de golpe: em 2025, 32% dos usuários de internet de 16 anos ou mais tiveram tentativas de golpe com seus dados pessoais, e 20% foram vítimas, sobretudo por mensagens e ligações [1] |
| O | O nome do produto | Carteira virtual biométrica (a descrição do produto não traz nome comercial) |
| é um | A categoria do produto | Carteira de identidade digital no celular, sob controle do titular |
| que | O benefício-chave, a razão para adquirir o produto | Mostra o que cada serviço pede, separado em obrigatório e opcional, deixa a pessoa escolher o que enviar e entregar só o dado ou a prova necessária (por exemplo, "maior de 18"). A carteira é destravada no próprio aparelho pela biometria ou, quando o celular não tem leitor, pelo bloqueio de tela, e a biometria nunca sai dele [21] [24]. Na Europa e no Butão, as carteiras equivalentes prometem o mesmo: o usuário escolhe o que compartilha e o serviço recebe só o necessário [3] [4] [5] |
| diferentemente do | A alternativa da concorrência | Mostrar mais do documento do que o necessário para provar um único dado, como na CIN digital, cuja leitura do QR exibe CPF e data de nascimento e cuja conferência completa exibe os dados do documento [11] [13], ou validar o rosto para subir o nível da conta gov.br [10]. Também enviar foto do documento e selfie no cadastro, fluxo que existe e é atacado na abertura de conta [17] [18]. Que o titular repita esse fluxo a cada serviço e o veja como a alternativa é hipótese |
| O nosso produto | A diferença-chave | Mostra, antes de compartilhar, o que vai sair e o que é opcional, envia o dado ou só a prova, sem foto, biometria nem dados além do pedido, e o verificador confia na prova pela assinatura do emissor até a AC Raiz da ICP-Brasil [24] |

### Frase da visão

#### Frase reunida (colagem das lacunas)

Para o cidadão brasileiro que precisa provar quem é ou provar um dado seu para usar serviços, incluindo quem tem pouco letramento digital, celular simples ou deficiência, cujo problema é entregar mais dados do que o serviço exige, sem entender o que aceita nem saber quem guarda esses dados. A Carteira virtual biométrica é uma carteira de identidade digital no celular, sob controle do titular, que mostra o que cada serviço pede, separa o obrigatório do opcional e deixa a pessoa entregar só o dado ou a prova necessária, destravada no próprio aparelho pela biometria ou pelo bloqueio de tela, diferentemente de mostrar mais do documento do que o necessário, como na CIN digital, de validar o rosto na conta gov.br ou de enviar foto do documento e selfie no cadastro. O nosso produto mostra antes o que vai sair e o que é opcional, envia o dado ou só a prova, sem foto, biometria nem dados além do pedido, e o verificador confia na prova pela assinatura do emissor até a AC Raiz da ICP-Brasil.

#### Frase final (reescrita)

Para o cidadão brasileiro, inclusive quem tem pouco letramento digital, celular simples ou alguma deficiência, que hoje entrega mais dados do que os serviços pedem sem entender o que aceitou nem saber quem os guarda, a Carteira virtual biométrica é uma carteira de identidade digital no celular que mostra o que cada serviço pede, separa o obrigatório do opcional e deixa a pessoa entregar só o dado ou a prova necessária, destravada no próprio aparelho. Diferentemente de mostrar um documento digital, como a CIN, para provar um único dado, ela entrega ao serviço apenas o que foi pedido, sem que foto ou biometria saiam do celular.

### Anotações para a discussão

- **Característica do caminho inicial (opinião da minha área):** a característica pela qual eu começaria é a tela de pedido com a prova do necessário. Para o titular, ela aparece mais quando o serviço precisa de um único dado e hoje recebe o documento, como provar a idade com a CIN, que mostra CPF e data de nascimento [13]. Na abertura de conta, o banco precisa dos dados em si, e a diferença para o titular fica menor. A escolha do caso de uso de entrada é do negócio.
- **Hipótese:** o titular repete a captura de documento e selfie a cada serviço e vê isso como a alternativa. O fluxo existe e é atacado [17] [18], mas a frequência e a percepção não têm dado. Teste rápido: perguntar a cinco titulares, recrutados via CRAS e comércio de bairro, como provaram a identidade no último cadastro por celular.
- **Hipótese:** o titular vai entender a diferença entre "enviar o dado" e "enviar só a prova". Teste rápido: mostrar a tela de pedido e perguntar "o que você acabou de compartilhar?". O estudo de usabilidade do NIST achou compreensão alta, mas autodeclarada, com 12 funcionários do NIST, e ainda com confusão de termos [15]. O RFC 9901 alerta que a vinculação pode não corresponder ao que o usuário espera da interface e levá-lo a decisões que não tomaria [22]. Por isso a frase não promete anonimato.
- **Hipótese (a pedido da PO):** o titular adere se a carteira o livrar de repetir cadastro e de "dar dados demais". Entra no mesmo teste de cinco pessoas, perguntando o que as faria instalar a carteira.
- **Hipótese:** uma tela de pedido testada com quem tem pouco letramento pode ser uma diferença real em relação às carteiras equivalentes, que ainda confundem e levam a compartilhar demais [14] [15]. Ressalva: li só o resumo do estudo [14].
- **Risco de desenho:** a carteira não garante divulgação mínima. Um assistente reduz, mas não elimina o erro [14]. A tela de pedido precisa de padrões que levem à escolha mais privada, e não ao "aceitar tudo" [7].
- **Risco: engenharia social e app falso.** Os golpes com dados pessoais chegam sobretudo por mensagens e ligações, e sites e aplicativos falsos são citados por 80% de quem só usa o celular [1]. A carteira não impede que a pessoa seja convencida a liberar os dados, e um app falso de carteira é um alvo provável. Fica para as próximas atividades.
- **Quem fica de fora:** se o celular não tiver leitor biométrico, o bloqueio de tela é o caminho de quem tem o aparelho mais simples [21]. Ele precisa ser testado com esse público, e não só desenhado.
- **Perder o celular:** a recuperação exige refazer o vínculo inicial [24], e perder o celular é um medo do titular [23]. A jornada de recuperação precisa ser pensada para quem não tem outro aparelho nem acesso fácil a uma Autoridade de Registro (hipótese, sem dado).
- **Premissa:** "o verificador confia pela assinatura do emissor até a AC Raiz" depende de uma ponte entre o certificado X.509 da ICP-Brasil e a credencial verificável, que ainda não existe [23]. A viabilidade é da Arquiteta. O efeito para o usuário: se a ponte mudar o que o verificador recebe, a tela de pedido precisa mostrar isso.
- **Ressalva sobre a evidência de golpe:** a pesquisa da Cetic.br é um painel online com 2.500 usuários de internet [1]. Quem quase não usa a internet tende a ficar de fora dela, e é justamente o público que eu puxo para a visão.
- **O verificador também é usuário:** o pequeno comerciante precisa ver na hora que a prova é válida [12] [23], e o banco concentra a fraude [16] [17]. Isso fica para as personas, sem mudar o cliente final da frase.
- **Adoção:** no Butão, muitos cidadãos ainda não conheciam o app, e o governo criou programas de conscientização para os mais velhos o baixarem e aprenderem a usá-lo [20]. Tecnologia sozinha não traz adoção.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [Cetic.br, Privacidade e Proteção de Dados Pessoais 2025, resumo executivo](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 (campo em dez. 2025) | Pesquisa nova | 32% dos usuários tiveram tentativas de golpe com dados pessoais e 20% foram vítimas efetivas; canais: mensagens 84%, ligações 79%, sites ou apps falsos 71% (80% entre quem só usa celular, 68% entre quem usa os dois); "condições de conectividade restritas podem dificultar práticas de verificação de segurança"; biometria é o dado sensível mais guardado pelas empresas (31%); painel online com 2.500 usuários de 16 anos ou mais | Elogios e críticas a Marina, Helena e Rafael; resposta; posição; versão remontada: "cujo", anotações |
| 2 | [Canaltech, pesquisa Cetic.br "Privacidade e Proteção de Dados Pessoais"](https://canaltech.com.br/seguranca/45-milhoes-de-brasileiros-ja-sofreram-tentativas-de-golpes-digitais-veja-os-mais-comuns/) | 2026 | Pesquisa nova (rodada 1) | Mesmos números, com os 20% lidos como parte dos 32% | Resposta (divergência) |
| 3 | [Comissão Europeia, European Digital Identity](https://commission.europa.eu/topics/digital-economy-and-society/european-digital-identity_en) | 2026 | Pesquisa nova (rodada 1) | A EUDI promete que o usuário compartilha só o necessário | Resposta; versão remontada: "que" |
| 4 | [ToIP, Case Study Bhutan NDI](https://trustoverip.org/wp-content/uploads/Case-Study-Bhutan-NDI-National-Digital-Identity-ToIP-Digital-Trust-Ecosystems-V1.0-2024-05-21.ext_.pdf) | 2024 | Pesquisa prévia | Identidade digital nacional autossoberana com credenciais verificáveis | Versão remontada: "que" |
| 5 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Versão remontada: "que" |
| 6 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | Só 11,8% das interfaces de consentimento atendem a requisitos mínimos | Crítica a Marina; versão remontada: "cujo" |
| 7 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo; "bright patterns" levam a escolhas mais privadas | Crítica a Marina; versão remontada: "cujo", anotações |
| 8 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | As habilidades digitais acompanham a escolaridade e o aparelho | Versão remontada: "Para" |
| 9 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Obrigação de acessibilidade em apps de empresas com sede no país | Versão remontada: "Para" |
| 10 | [Serpro, recorde de usuários ouro gov.br](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) e [Folha PE](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | Validação facial para mudar o nível da conta gov.br | Crítica a Rafael; versão remontada: "diferentemente do" |
| 11 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | A CIN digital como solução próxima | Versão remontada: "diferentemente do" |
| 12 | [Biometric Update, Project Lifesaver e UR Codes](https://www.biometricupdate.com/202608/project-lifesaver-adopts-facetecs-ur-codes-to-speed-returns-of-at-risk-people) | 2026 | Pesquisa prévia | O verificador leigo precisa de um resultado visível na hora | Crítica a Marina; versão remontada: anotações |
| 13 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Pesquisa nova (rodada 1) | A leitura parcial exibe CPF e data de nascimento; a completa exige internet e conta gov.br e exibe os dados da CIN | Elogio a Helena; resposta; versão remontada: "cujo", "diferentemente do", anotações |
| 14 | [Zingg et al., Credential Disclosure in (EU) Digital Identity Wallets (arXiv 2606.06354)](https://arxiv.org/abs/2606.06354v1) | 2026 | Pesquisa nova (rodada 1) | Usuários compartilham demais em carteiras; um assistente reduz, sem eliminar, os erros. Li só o resumo | Crítica a Marina; resposta; versão remontada: "cujo", anotações |
| 15 | [NIST NCCoE, mDL Usability Assessment Findings](https://pages.nist.gov/nccoe-mdl-project-static-website/use-case-1/usability-results.html) | 2025 | Pesquisa nova (rodada 1) | 12 funcionários do NIST; compreensão autodeclarada; termos confundiram; recomendação de padronizar terminologia | Crítica a Helena; resposta; versão remontada: anotações |
| 16 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Pesquisa nova (rodada 1) | Bancos e instituições financeiras concentram cerca de 60% das tentativas | Versão remontada: anotações |
| 17 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Pesquisa nova (rodada 1) | Fraude de documento concentrada na abertura de conta | Crítica a Rafael; resposta; versão remontada: "diferentemente do", anotações |
| 18 | [Canaltech, Fraudes com imagens no gov.br mostram por que biometria sozinha não basta](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Pesquisa nova (rodada 1) | Deepfake com uma ou duas fotos contra a validação facial | Crítica a Rafael; resposta; versão remontada: "diferentemente do", anotações |
| 19 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integração trava a adoção do lado do verificador; texto de fornecedor | Não usada nesta rodada como argumento; mantida por continuidade com a rodada 1 |
| 20 | [Biometric Update, Bhutan aims to upskill its citizens](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | Programas de conscientização para os mais velhos baixarem e usarem o app | Versão remontada: anotações |
| 21 | [Android 16 Compatibility Definition Document](https://source.android.com/docs/compatibility/16/android-16-cdd), seção 7.3.10 | 2025 (atualizado em 02/12/2025) | Pesquisa nova (fonte do Rafael, conferida nesta rodada) | "If device implementations include a secure lock screen, they: SHOULD include a biometric sensor" (não obrigatório) | Elogio a Rafael; crítica a Helena; resposta; versão remontada: "Para", "que", anotações |
| 22 | [IETF RFC 9901, SD-JWT](https://www.rfc-editor.org/rfc/rfc9901.html), seção 10.1 | 2025 | Pesquisa prévia (link); seção conferida nesta rodada | Emissor e verificador que cooperam reconhecem a mesma credencial; o comportamento "may not align with what users naturally anticipate [...], potentially causing them to make decisions they might not otherwise make"; a emissão em lote não resolve a desvinculação entre emissor e verificador | Elogio e crítica a Helena; versão remontada: anotações |
| 23 | [Pesquisa prévia da equipe](../../00-preparation/pesquisa-previa.md), seção 1 (divergência 1) e seção 3 | 2026 | Pesquisa prévia | A ponte entre X.509 e credenciais verificáveis ainda não existe; o titular teme golpe, perder o celular e "dar dados demais"; o pequeno comércio teme não saber se a prova é válida | Críticas a Marina; versão remontada: anotações |
| 24 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | A carteira mostra o obrigatório e o opcional e a pessoa decide; a biometria destrava e não circula; validação pela assinatura do emissor até a AC Raiz; recuperação exige refazer o vínculo | Elogio e críticas a Marina; crítica a Rafael; resposta; versão remontada: "que", "O nosso produto", anotações |

**Divergência registrada:** o resumo executivo da Cetic.br diz que "32% dos usuários vivenciaram tentativas de golpes usando seus dados pessoais, enquanto 20% foram vítimas efetivas" [1], o que se lê como duas proporções do total de usuários. A notícia do Canaltech [2], usada na rodada 1, e a minha versão anterior liam os 20% como parte dos 32%. Sigo a fonte primária.

**Fontes não usadas:** não reabri nesta rodada as fontes da Marina sobre o ECA Digital nem a MP 2.200-2 citada pela Helena, e por isso não as comento.
