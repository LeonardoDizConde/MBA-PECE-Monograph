# Atividade 1: Visão de produto, crítica rodada 1 (Caio Brandão Lemos, UX Researcher)

Leio as três versões pela lente de quem vai usar: quem é a pessoa, o que ela entende do que está fazendo e quem fica de fora. Não alterei nenhuma das versões lidas.

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Separa com clareza quem usa de quem paga. É uma distinção que eu também faço: em cada interação há mais de um usuário, e o verificador é um deles. A lição de que a carteira não decola se cada banco precisar integrar uma por uma está na fonte que ela cita [18], embora seja texto de um fornecedor que vende a solução para esse problema.
- Os números de fraude conferem. A Serasa diz que bancos e financeiras concentram 60% das tentativas mapeadas até setembro de 2025 [15] e que a fraude de documento aparece "majoritariamente, na fase de abertura de conta" [16]. Só um ajuste: o corpo da matéria traz 10.886.982 tentativas, e não 10,8 milhões, que é o número do título [15].
- Marca como hipótese o motivo de adesão do titular ("livrar de repetir cadastro e de dar dados demais") e diz que validar isso é da área do UX Researcher. Concordo, e o teste está nas anotações da minha versão remontada.
- A diferença-chave "o verificador recebe menos dado, e não mais" é o mesmo princípio que eu defendo do lado do titular.

**Críticas**

- **O cliente final da frase é o verificador, e a atividade pede a mensagem para os clientes.** Se a frase de visão fala só com bancos e plataformas, o titular some da referência central do produto, e é ele quem precisa entender o que está entregando. A própria fonte da Serasa que ela usa mostra o efeito para quem usa: o diretor da Serasa diz que os desbancarizados são as "vítimas principais dos criminosos" na fraude de documento [16]. É uma declaração, e não um dado medido, mas aponta que o problema maior está com o titular mais vulnerável, que a frase dela não nomeia.
- **"Gera abandono no cadastro" e "custa caro" não têm fonte.** As fontes [4] e [5] dela falam de tentativas de fraude, e não de abandono nem de custo. Do lado do usuário, abandono é algo que se mede no funil, e sem esse dado a afirmação é hipótese.
- **"Em um único passo do cliente" é uma promessa de usabilidade sem teste.** Na fintech, vi o "um passo" virar três telas quando entrava o consentimento. E a tela de pedido, que mostra o obrigatório e o opcional, é justamente o passo que o titular precisa ler. Um passo rápido demais tende ao "aceitar tudo" [5] [6]. Opinião da minha área, com o apoio das fontes sobre consentimento.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- O "cujo" traz o melhor dado das quatro versões sobre excesso de dados. Conferi a página do gov.br: na leitura parcial do QR da CIN, o verificador vê CPF e data de nascimento e não confirma a validade, e a leitura completa exige internet e conta gov.br e "exibe os dados da CIN para comparação" [12]. É exatamente o "provar a idade mostrando tudo" que o titular vive hoje.
- A alternativa da concorrência é concreta e conhecida do público: o documento digital que mostra tudo. É mais forte que a minha hipótese de "foto e selfie", que não tinha fonte.
- Ela não promete desvinculação nem ZKP na frase, porque a criptografia ainda não garante isso (pesquisa prévia, seção 1). Do lado do usuário, é a decisão certa: não se deve prometer ao titular uma privacidade que ele vai entender como maior do que é.

**Críticas**

- **"Carteira de identidade digital de credenciais verificáveis" é a categoria do time, e não a do titular.** A visão deve ser uma mensagem clara para os clientes. Nenhuma das pessoas que entrevistei em CRAS e comércio de bairro usaria "credencial verificável" para descrever o que tem no celular. Mesmo com participantes que eram funcionários do NIST, rótulos de carteira como "Issuing authority" e "administrative number" confundiram, e a recomendação foi padronizar a terminologia [14]. O termo pode ficar na arquitetura, e não na frase.
- **O "Para" não diz quem fica de fora.** "As pessoas no Brasil" esconde quem tem celular simples, pouca escolaridade ou deficiência. As habilidades digitais acompanham a escolaridade e o aparelho [7], e o desbloqueio biométrico da frase depende de um aparelho que nem todo mundo tem.
- **"Que não dão valor jurídico no Brasil"**, sobre as carteiras estrangeiras, não tem fonte na tabela. É fora da minha área e não contesto o mérito, mas aponto que está sem fonte.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- O "Para" inclui "usando o celular que tem, inclusive um aparelho simples". É a mesma preocupação que eu tenho, dita pela lente técnica.
- Marca como hipótese que parte dos celulares de entrada não tem biometria forte, e diz que o PIN de reserva precisa ser tão forte quanto a biometria. Para mim, isso é também uma questão de inclusão: o caminho de reserva é o caminho de quem não tem o aparelho "padrão".
- O dado sobre deepfake confere com a fonte: "com uma, duas fotos [...] o criminoso já consegue montar um vídeo bem verossímil", e a biometria "não deve ser utilizada de forma isolada" [17]. Dá uma razão concreta para o rosto não circular.

**Críticas**

- **A diferença-chave fala de hardware que o titular não vê.** TEE, Secure Enclave e chave presa ao hardware explicam por que a promessa é viável, mas a mensagem ao cliente precisa dizer o que ele percebe. Para a pessoa, a diferença é "meu rosto não sai do celular" e "eu vejo o que vai sair antes". Opinião da minha área.
- **"Validação facial remota a cada acesso ou cadastro, como nos níveis da conta gov.br".** As fontes que ele cita [9] mostram a validação facial para subir de nível na conta gov.br. Não encontrei nelas que ela ocorra a cada acesso. Pode ser verdade em outros serviços, mas a fonte não diz isso.
- **"Entrega foto do documento e selfie a cada serviço"** está no "cujo" com fontes que tratam de fraude no gov.br [17] e do golpe como dor [9], e não de quantas vezes o cidadão manda selfie. É a mesma hipótese que eu tinha na minha versão, e nenhum de nós a sustentou com dado público.
- **A frase não fala do consentimento**, que a descrição do produto põe no centro: mostrar o que o serviço quer coletar, separando o obrigatório do opcional. Para quem usa, essa tela é o produto.

## Posição sobre a minha versão

**Defendo a minha versão.**

- **O titular continua o cliente final.** A descrição do produto centra a carteira na pessoa, e a visão é a mensagem para quem vai usar. A Marina tem razão de que o verificador paga, mas isso é o modelo de receita, que está fora da minha área, e não muda para quem a frase fala. O verificador continua nas anotações e vai para as personas.
- **A inclusão de quem tem pouco letramento, celular simples ou deficiência fica.** O Rafael chegou à mesma preocupação pela lente técnica, e a TIC Domicílios sustenta que as habilidades acompanham a escolaridade e o aparelho [7].
- **O problema continua sendo "entregar mais do que precisa sem entender o que entregou".** A leitura das outras versões reforçou isso com evidência. A Helena mostrou que a CIN digital exibe CPF e data de nascimento mesmo na leitura parcial [12]. E uma pesquisa recente com usuários de carteiras na Europa achou que eles tendem a compartilhar demais: cerca de 20% entregaram o documento oficial a sites de notícias, e um assistente reduziu os erros de cerca de 15% para cerca de 7%, sem eliminá-los [13]. Ou seja, a carteira sozinha não garante a divulgação mínima: a tela de pedido precisa ajudar a pessoa a decidir.

**O que mudou da versão atual para a versão remontada, e por quê:**

1. **"diferentemente do":** troquei a alternativa principal pela CIN digital e pelos documentos digitais que mostram o documento inteiro, com a fonte do gov.br [12] trazida pela Helena e conferida por mim. A "foto do documento e selfie" passou para segundo lugar e continua marcada como hipótese, porque nenhum membro encontrou dado público sobre ela.
2. **"cujo":** acrescentei o exemplo da CIN [12] e o dado de compartilhamento excessivo em carteiras [13], que mostram que o excesso de dados acontece até com carteira digital.
3. **"O nosso produto":** tirei "pela cadeia ICP-Brasil" do centro da frase final. Para o titular, a diferença percebida é ver antes o que sai e entregar só o pedido. A ICP-Brasil continua no preenchimento da lacuna, porque é o que dá confiança ao verificador.
4. **Anotações:** acrescentei o estudo de usabilidade do NIST [14] como alerta: ali a compreensão do consentimento foi alta, mas autodeclarada e medida com funcionários do NIST, que é o "usuário médio" que eu questiono. Corrigi o caso do Butão: a fonte fala de programas de conscientização para levar cidadãos mais velhos a baixar e aprender a usar o app [19], e não de um programa de capacitação geral.
5. **Escopo:** não mudou. O cliente, o problema e o benefício são os mesmos, e agora estão mais bem sustentados.

## Versão remontada

### Lacunas

| Lacuna | O que responder | Preenchimento |
|---|---|---|
| Para | Quem é o cliente final | O cidadão brasileiro que precisa provar quem é ou provar um dado seu (como a idade) para usar serviços, incluindo quem tem pouco letramento digital, celular simples ou deficiência [7] [8] |
| cujo | O problema que precisa ser resolvido | Precisa entregar mais dados do que o serviço exige, sem entender o que está aceitando, e fica exposto a golpe e a uso indevido desses dados. Até no documento digital oficial, a leitura do QR da CIN mostra CPF e data de nascimento [12]. 32% dos internautas com 16 anos ou mais receberam tentativas de golpe com seus dados pessoais, e 20% deles foram de fato vítimas [1]. As telas de consentimento quase nunca ajudam: só 11,8% atendem a requisitos mínimos, a maioria das pessoas aceita tudo [5] [6], e até em carteiras digitais os usuários tendem a compartilhar mais do que o necessário [13] |
| O | O nome do produto | Carteira virtual biométrica (a descrição do produto não traz nome comercial) |
| é um | A categoria do produto | Carteira de identidade digital no celular, sob controle do titular |
| que | O benefício-chave, a razão para adquirir o produto | Deixa a pessoa ver o que cada serviço pede, separado em obrigatório e opcional, escolher o que enviar e provar só o necessário (por exemplo, "maior de 18") com a própria biometria, que nunca sai do aparelho. Na Europa e no Butão, as carteiras equivalentes prometem o mesmo: o usuário escolhe o que compartilha e o serviço recebe só o que é necessário [2] [3] [4] |
| diferentemente do | A alternativa da concorrência | Mostrar o documento digital inteiro para provar um único dado, como na CIN digital, cuja conferência exibe os dados do documento [12] [10], ou validar o rosto na conta gov.br [9]. Também enviar foto do documento e selfie a cada cadastro (hipótese, da minha experiência com onboarding por celular, sem dado público encontrado) |
| O nosso produto | A diferença-chave | Mostra antes de compartilhar o que vai sair e o que é opcional, envia o dado ou só a prova, e o verificador confia nela pela cadeia ICP-Brasil, sem receber foto, biometria nem dados além do pedido |

### Frase da visão

#### Frase reunida (colagem das lacunas)

Para o cidadão brasileiro que precisa provar quem é ou provar um dado seu para usar serviços, incluindo quem tem pouco letramento digital, celular simples ou deficiência, cujo problema é entregar mais dados do que o serviço exige, sem entender o que aceita, e ficar exposto a golpe. A Carteira virtual biométrica é uma carteira de identidade digital no celular, sob controle do titular, que deixa a pessoa ver o que cada serviço pede, escolher o que enviar e provar só o necessário com a própria biometria, diferentemente de mostrar o documento digital inteiro, validar o rosto na conta gov.br ou enviar foto do documento e selfie a cada cadastro. O nosso produto mostra antes o que vai sair e o que é opcional, envia o dado ou só a prova, e o verificador confia nela pela cadeia ICP-Brasil, sem receber foto, biometria nem dados além do pedido.

#### Frase final (reescrita)

Para o cidadão brasileiro, inclusive quem tem pouco letramento digital, celular simples ou alguma deficiência, que hoje entrega mais dados do que os serviços pedem sem entender o que aceitou e fica exposto a golpes, a Carteira virtual biométrica é uma carteira de identidade digital no celular que mostra o que cada serviço pede, separa o obrigatório do opcional e deixa a pessoa provar só o necessário, destravada pela própria biometria. Diferentemente de mostrar o documento inteiro para provar um único dado, ela entrega ao serviço apenas o dado ou a prova pedidos, sem que foto ou biometria saiam do aparelho.

### Anotações para a discussão

- **Hipótese:** "foto do documento e selfie a cada cadastro" como alternativa que o titular conhece. Nenhum membro achou dado público sobre isso. Teste rápido: perguntar a cinco titulares, recrutados via CRAS e comércio de bairro, como provaram a identidade no último cadastro por celular.
- **Hipótese:** o titular vai entender a diferença entre "enviar o dado" e "enviar só a prova". Teste rápido: mostrar a tela de pedido e perguntar "o que você acabou de compartilhar?". O estudo de usabilidade do NIST com carteiras de mDL achou compreensão alta do consentimento, mas autodeclarada, com 12 funcionários do NIST, e ainda assim com confusão de termos [14]. Isso não vale como evidência para quem tem pouco letramento.
- **Hipótese (a pedido da PO):** o titular adere se a carteira o livrar de repetir cadastro e de "dar dados demais". Pode entrar no mesmo teste de cinco pessoas, perguntando o que as faria instalar a carteira.
- **Risco de desenho:** carteira não garante divulgação mínima. Usuários compartilham demais mesmo com a carteira, e um assistente reduz, mas não elimina o erro [13]. A tela de pedido precisa de padrões que levem à escolha mais privada, e não ao "aceitar tudo" [6]. Ressalva: li só o resumo do estudo [13].
- **Dúvida:** incluir "pouco letramento digital, celular simples ou deficiência" no cliente final é uma escolha minha, para que a visão não seja pensada só para o "usuário médio". Isso amplia o público, mas não o muda: a descrição fala em pessoa titular, sem recorte. A equipe decide se fica na frase.
- **Quem fica de fora:** se o celular não tiver biometria forte, o caminho de reserva (PIN) é o caminho de quem tem o aparelho mais simples. Ele precisa ser testado com esse público, e não só desenhado.
- **Fora da minha área:** pesquisadores e a AEPD questionam se os formatos usados na EUDI garantem que uma prova não seja ligada a outra (pesquisa prévia, seção 1). O efeito para o usuário: se a prova puder ser rastreada, o "provar só o necessário" fica mais fraco do que o titular entende. Por isso a frase não promete anonimato.
- **O verificador também é usuário:** o pequeno comerciante precisa ver, na hora, que a prova é válida [11]. O banco tem obrigação de verificar e concentra a fraude [15] [16]. Isso fica para as personas, sem mudar o cliente final da frase.
- **Adoção:** no Butão, muitos cidadãos ainda não conheciam o app, e o governo criou programas de conscientização para os mais velhos baixarem e aprenderem a usá-lo [19]. Tecnologia sozinha não traz adoção.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [Canaltech, pesquisa Cetic.br "Privacidade e Proteção de Dados Pessoais"](https://canaltech.com.br/seguranca/45-milhoes-de-brasileiros-ja-sofreram-tentativas-de-golpes-digitais-veja-os-mais-comuns/) | 2026 (campo em dez. 2025) | Pesquisa nova | 32% dos internautas com 16 anos ou mais (cerca de 45 milhões) receberam tentativas de golpe com seus dados pessoais, e 20% deles foram de fato vítimas | Versão remontada: "cujo" |
| 2 | [Comissão Europeia, European Digital Identity](https://commission.europa.eu/topics/digital-economy-and-society/european-digital-identity_en) | 2026 (revisão da página) | Pesquisa nova | A EUDI promete que o usuário escolhe o que compartilha e compartilha só o necessário | Versão remontada: "que" |
| 3 | [ToIP, Case Study Bhutan NDI](https://trustoverip.org/wp-content/uploads/Case-Study-Bhutan-NDI-National-Digital-Identity-ToIP-Digital-Trust-Ecosystems-V1.0-2024-05-21.ext_.pdf) | 2024 | Pesquisa prévia | Identidade digital nacional autossoberana com credenciais verificáveis | Versão remontada: "que" |
| 4 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Versão remontada: "que" |
| 5 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | Só 11,8% das interfaces de consentimento atendem a requisitos mínimos | Crítica à PO; versão remontada: "cujo" |
| 6 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo; "bright patterns" levam a escolhas mais privadas | Crítica à PO; versão remontada: "cujo", anotações |
| 7 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | As habilidades digitais acompanham a escolaridade e o aparelho usado | Crítica à Arquiteta; defesa; versão remontada: "Para" |
| 8 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Obrigação de acessibilidade em apps de empresas com sede no país | Versão remontada: "Para" |
| 9 | [Serpro, recorde de usuários ouro gov.br](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) e [Folha PE](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | Validação facial para os níveis da conta gov.br, e o golpe como dor real | Crítica ao Desenvolvedor; versão remontada: "diferentemente do" |
| 10 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | A CIN digital como solução próxima, que convive com o produto | Versão remontada: "diferentemente do" |
| 11 | [Biometric Update, Project Lifesaver e UR Codes](https://www.biometricupdate.com/202608/project-lifesaver-adopts-facetecs-ur-codes-to-speed-returns-of-at-risk-people) | 2026 | Pesquisa prévia | O verificador leigo precisa de um resultado visível na hora | Versão remontada: anotações |
| 12 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Pesquisa nova (citada pela Arquiteta e conferida) | A leitura parcial exibe CPF e data de nascimento e não confirma a validade; a completa exige internet e conta gov.br e exibe os dados da CIN. A página chama o mesmo modo de "completa" e de "detalhada" | Elogio à Arquiteta; defesa; versão remontada: "cujo", "diferentemente do" |
| 13 | [Zingg et al., Credential Disclosure in (EU) Digital Identity Wallets (arXiv 2606.06354)](https://arxiv.org/abs/2606.06354v1) | 2026 | Pesquisa nova | Usuários tendem a compartilhar demais (cerca de 20% entregaram o documento oficial a sites de notícias); um assistente reduziu os erros de cerca de 15% para cerca de 7%, sem eliminá-los. Li só o resumo; o tamanho da amostra não foi obtido | Defesa; versão remontada: "cujo", anotações |
| 14 | [NIST NCCoE, mDL Usability Assessment Findings](https://pages.nist.gov/nccoe-mdl-project-static-website/use-case-1/usability-results.html) | 2025 | Pesquisa nova | Teste com 12 funcionários do NIST; compreensão do consentimento autodeclarada (cerca de 4,2 a 4,7 de 5); termos como "Issuing authority" e "administrative number" confundiram; recomendação de padronizar terminologia | Crítica à Arquiteta; versão remontada: anotações |
| 15 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Pesquisa nova (conferência de fonte da PO) | 10.886.982 tentativas de janeiro a setembro de 2025, alta de 28,6%; bancos e financeiras com 60% | Elogio à PO; versão remontada: anotações |
| 16 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Pesquisa nova (conferência de fonte da PO) | Fraude de documento concentrada na abertura de conta; o diretor da Serasa chama os desbancarizados de "vítimas principais" (declaração, sem percentual) | Elogio e crítica à PO; versão remontada: anotações |
| 17 | [Canaltech, Fraudes com imagens no gov.br mostram por que biometria sozinha não basta](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Pesquisa nova (conferência de fonte do Desenvolvedor) | Deepfake com uma ou duas fotos; fotos impressas manipuladas; biometria "não deve ser utilizada de forma isolada" | Elogio e crítica ao Desenvolvedor |
| 18 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia (conferida) | A EUDIW não terá sucesso se cada banco integrar sozinho; texto de fornecedor, sem dados de adoção | Elogio à PO |
| 19 | [Biometric Update, Bhutan aims to upskill its citizens](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia (conferida) | Muitos cidadãos não conheciam o app; programas de conscientização para os mais velhos baixarem e aprenderem a usá-lo | Posição (correção); versão remontada: anotações |

**Busca sem resultado útil:** procurei um estudo que medisse se pessoas leigas entendem uma prova de idade por ZKP ou divulgação seletiva em carteira. Não encontrei um teste com esse foco. O SoK de Ambati et al. ([arXiv 2603.06896](https://arxiv.org/abs/2603.06896v2)) cita "significant usability barriers" no resumo, mas não consegui ler o corpo do artigo e não o usei como argumento.
