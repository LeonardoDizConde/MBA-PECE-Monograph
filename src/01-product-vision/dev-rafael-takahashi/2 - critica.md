# Atividade 1: Visão de produto, crítica rodada 1 (Rafael Takahashi Moura, Desenvolvedor Mobile)

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Separa a confirmação da identidade, feita uma vez no vínculo inicial, do uso, que se repete sem que foto ou scan facial saiam do aparelho. É a mesma separação que, pela minha lente, tira o rosto do caminho do atacante a cada uso [5] [15].
- Não promete prova de conhecimento zero e explica por quê, citando a AEPD [14]. Do lado do aparelho, isso bate com a limitação dos elementos seguros a ECDSA P-256 [9]: não dá para prometer na frase o que o hardware ainda não entrega.
- Conferi a fonte [5] dela, da Serasa: a página diz que as tentativas de fraude de documento "foram identificadas, majoritariamente, na fase de abertura de conta", e descreve a sobreposição de foto, manual ou com IA, sobre documentos verdadeiros [11]. A afirmação se sustenta, e é justamente o ataque que vi em banco: o golpe mira a etapa em que se captura documento e rosto.

**Críticas**

- Ajuste de fonte: a página da Serasa usada como [5] é de setembro de 2024, com dados de abril de 2023 a fevereiro de 2024, e não de 2025 como está na tabela dela [11]. O fato continua valendo, mas o ano deve ser corrigido.
- "Em um único passo do cliente" e "confirma a identidade uma única vez" deixam de fora o caminho mais fraco. O vínculo inicial é o único momento em que o rosto é capturado, então é ali que o ataque por injeção de imagem vai se concentrar [4], e o Butão só reforçou o liveness depois do lançamento [7]. Além disso, pela própria descrição do produto, perder ou trocar o aparelho obriga a refazer o vínculo [15]: o "uma única vez" é por aparelho, e não por toda a vida do cliente. Opinião da minha área: o banco que compra essa promessa vai perguntar quantas vezes o cliente volta ao vínculo e quão protegido ele é.
- Fora da minha área decidir se o cliente final é o verificador ou o titular. Aponto só a consequência técnica: se o cliente é o banco, a frase precisa sustentar que a prova vem de um aparelho íntegro e de uma chave presa a ele, porque é isso que o banco vai querer auditar. A versão dela não diz de onde vem essa garantia no aparelho (opinião da minha área).

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- Coloca "celular simples" no cliente final. Concordo, e há base técnica para isso: pela definição de compatibilidade do Android, um aparelho com bloqueio de tela seguro apenas "SHOULD include a biometric sensor", ou seja, a biometria não é obrigatória, e um celular de entrada pode nem ter sensor [13]. Uma visão que só vale para celular de ponta fica incompleta.
- Marca as hipóteses e propõe um teste curto para cada uma, como "o que você acabou de compartilhar?". É o mesmo jeito que eu tenho de encerrar uma dúvida: protótipo e teste antes de opinião.
- Deixa claro que foto e biometria não saem do aparelho, o que está de acordo com a descrição do produto [15] e com o que as plataformas fazem [5] [6].

**Críticas**

- "Provar só o necessário com a própria biometria" e "destravada pela própria biometria" misturam papéis. A biometria não prova nada ao verificador: ela só autoriza, dentro do ambiente isolado, uma chave a assinar, e o que prova é a assinatura [5]. Na tela isso pode ser simplificado, mas na frase da visão a confusão leva a requisitos errados, como "enviar a biometria como prova". E, como o sensor não é obrigatório no Android [13], o texto precisa admitir o desbloqueio pelo bloqueio de tela do aparelho, que também é verificado no ambiente isolado, desde que seja forte.
- A alternativa "foto do documento e selfie a cada serviço" está marcada por ele como hipótese sem fonte. Ela tem fonte: a Serasa mostra a fraude com foto sobreposta em documento na abertura de conta [11], e a Canaltech mostra deepfake montado com "uma, duas fotos" para enganar a validação facial do gov.br [1]. Fica como sugestão para ele transformar a hipótese em fato.
- O dado de golpe usado no "cujo" diz, na própria versão dele, que o canal mais citado foram os apps de mensagem (84%). Pela minha experiência em banco, golpe por mensagem é engenharia social, e a carteira não o impede sozinha: o atacante convence a pessoa a desbloquear e compartilhar, ou a trocar de aparelho. Opinião da minha área: a ligação entre esse número e o que o produto resolve é mais fraca do que a frase sugere.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- Separa divulgação seletiva de prova de conhecimento zero e lembra que os elementos seguros só aceitam ECDSA P-256 [9] [14]. É a mesma cautela da minha versão, e ela a explica melhor do lado da criptografia.
- Conferi a fonte [9] dela, a página do gov.br sobre o QR Code da CIN: a leitura parcial "exibi CPF e data de nascimento" e "não permite confirmar a validade"; a leitura detalhada "requer conexão ativa com a internet e conta no gov.br" [12]. A fonte diz o que ela afirma, e o "cujo" dela fica bem sustentado.
- Levanta o problema da revogação por OCSP: se o verificador consulta o emissor a cada uso, o emissor sabe quem verifica. É um ponto real que vai bater no app quando eu tiver de decidir o que fica em cache no aparelho.

**Críticas**

- A diferença contra a CIN é que ela "depende de consulta online à base do governo" [12]. Só que a nossa carteira também depende de consulta online se a revogação for por OCSP, como ela mesma aponta. A diferença só se sustenta se a apresentação presencial funcionar sem rede, com o estado de revogação guardado e atualizado no aparelho do verificador. Isso é viável em princípio, mas não está testado: é hipótese, e precisa de protótipo num celular simples de comércio.
- "Desbloqueio biométrico feito no próprio aparelho" não diz onde fica a chave. Se a chave da credencial puder ser copiada do aparelho, um app clonado num celular com root apresenta a credencial de outra pessoa, e a cadeia ICP-Brasil vai validar a assinatura do emissor normalmente. O que impede isso é a chave presa ao hardware, com atestação para o emissor [5]. Opinião da minha área: sem isso, "sem receber a biometria" é verdade, mas não basta para o verificador confiar.
- "Qualquer verificador valide" vale para a validação da assinatura, mas não diz nada do aparelho do verificador. O pequeno comércio vai verificar num celular barato, talvez sem rede. Hipótese a testar, sem mudar a frase dela.

## Posição sobre a minha versão

**Defendo a minha versão.**

O escopo continua o mesmo: o cliente final é o cidadão titular, inclusive com celular simples, e a diferença-chave é a biometria que só destrava uma chave presa ao hardware, de modo que circula uma assinatura, e não o rosto. As outras versões reforçaram isso em vez de contrariar: a Marina e a Helena também tiram o rosto do caminho a cada uso, e a Helena e eu chegamos, por lados diferentes, à mesma cautela com a ZKP [9] [14]. Escolher o verificador como cliente final, como propõe a Marina, é decisão de negócio, fora da minha área, e não muda o que o aparelho precisa garantir.

O que mudou da versão atual para a versão remontada, e por quê:

- **"cujo":** acrescentei a fraude com foto sobreposta em documento na abertura de conta [11], que encontrei ao conferir a fonte da Marina. Ela reforça o ataque à captura de documento e rosto, que é o centro do meu problema.
- **"diferentemente do":** troquei "a cada acesso ou cadastro" por "a cada cadastro ou validação", porque eu não tenho fonte de que a validação facial do gov.br acontece a cada acesso [3]. Prefiro não afirmar o que não conferi.
- **"Para" e anotações:** a hipótese de que celulares de entrada podem não ter biometria virou, em parte, fato: o Android não obriga o sensor [13]. Continua hipótese quantos aparelhos vendidos no Brasil estão nessa situação. Por isso o "que" passa a dizer "biometria ou, na falta dela, o bloqueio de tela do aparelho", sem mudar o produto, que segue com desbloqueio local.
- **Anotações:** acrescentei a verificação presencial sem rede e o estado de revogação no aparelho, provocados pela crítica que fiz à versão da Helena [12], e a engenharia social como caminho que a carteira não fecha sozinha, provocada pela leitura da versão do Caio.
- **Frase da visão:** só ajustes de clareza; o sentido é o mesmo.

## Versão remontada

### Lacunas

| Lacuna | O que responder | Preenchimento |
|---|---|---|
| Para | Quem é o cliente final | O cidadão brasileiro que precisa provar quem é, ou só um dado seu (como ter mais de 18 anos), a sites, bancos e comércios, usando o celular que tem, inclusive um aparelho simples [13] |
| cujo | O problema que precisa ser resolvido | Para se identificar, ele entrega foto do documento e selfie a cada serviço, e o rosto vira uma "senha" que circula pela rede, fica copiada em vários lugares e já é forjada com deepfake montado a partir de poucas fotos e com foto sobreposta em documento verdadeiro, sobretudo na abertura de conta [1] [2] [4] [11]. A biometria é dado sensível, e cada cópia a mais é risco [10] |
| O | O nome do produto | Carteira virtual biométrica (a descrição não traz um nome comercial, então uso o nome descritivo) |
| é um | A categoria do produto | Carteira de identidade digital no celular, que guarda credenciais assinadas por emissores da cadeia ICP-Brasil [15] |
| que | O benefício-chave, a razão para adquiri-lo | Permite provar só o que o serviço pede, com o dado ou com uma prova, liberado por uma biometria, ou na falta dela pelo bloqueio de tela, verificada dentro do próprio aparelho, sem que nada disso saia dele [5] [6] [8] [13] |
| diferentemente do | A alternativa da concorrência | Validação facial remota a cada cadastro ou validação (selfie comparada a uma base central, como nos níveis da conta gov.br), que manda a imagem do rosto pela rede e pode ser enganada no próprio canal de captura [1] [3] [4] |
| O nosso produto | A diferença-chave | Usa a biometria só para destravar uma chave presa ao hardware seguro do celular (TEE ou elemento seguro no Android, Secure Enclave no iPhone). O que chega ao verificador é uma assinatura que ele confere pela cadeia até a AC Raiz, e não o rosto. O rosto só é capturado e comparado no vínculo inicial [5] [6] [7] [15] |

#### Anotações para a discussão

- **Por que essa diferença, pela minha lente:** o ataque que mais vi é o que engana a captura do rosto (foto, deepfake, câmera virtual). Se o rosto só serve para liberar uma chave no aparelho, quem quiser se passar pela pessoa precisa do aparelho dela e da biometria dela ao mesmo tempo, e não só de uma foto. No Android, a comparação acontece no ambiente isolado, e o sistema só repassa um token assinado que autoriza a chave a assinar [5] [13].
- **A chave precisa estar presa ao hardware e ser atestada.** Se a chave puder ser copiada, um app clonado num celular com root apresenta a credencial de outra pessoa com uma assinatura válida do emissor. A atestação da chave para o emissor é o que fecha esse caminho [5].
- **O caminho mais fraco continua no vínculo inicial.** É o único momento em que o rosto é capturado e comparado, então é ali que o ataque por injeção vai se concentrar [4]. Como perder ou trocar o aparelho obriga a refazer o vínculo [15], ele não acontece só uma vez na vida do cliente, e cada repetição é uma nova chance para o atacante. O Butão só reforçou o liveness depois do lançamento, e a lição é deixar isso no plano desde o início [7].
- **Aparelhos simples:** pela definição de compatibilidade do Android, a biometria não é obrigatória, e só a biometria Class 3 libera chaves do Keystore para outros apps e exige keystore em hardware [13]. Sem sensor, a chave pode ser liberada pelo bloqueio de tela, também verificado no ambiente isolado [13]. **Hipótese (sem fonte):** parte dos celulares de entrada vendidos no Brasil não tem biometria Class 3. Não encontrei dados de participação por faixa de preço; isso precisa de teste em aparelhos reais. O bloqueio de tela usado no lugar da biometria tem de ser tão forte quanto ela, senão anula a biometria.
- **Verificação presencial sem rede (hipótese):** para o pequeno comércio, a verificação deveria funcionar sem internet, com o estado de revogação guardado e atualizado no aparelho do verificador. Isso não está testado e precisa de protótipo num celular simples. Se a revogação exigir consulta online a cada uso, a carteira perde essa vantagem sobre a leitura da CIN, que só confirma a validade com internet e conta gov.br [12].
- **O que a carteira não fecha sozinha (opinião da minha área):** engenharia social. O golpista que convence a pessoa a desbloquear e compartilhar, ou a trocar de aparelho, não precisa enganar a biometria. Isso fica como risco para as próximas atividades, sem mudar a frase.
- **Incerteza técnica:** a promessa de prova de conhecimento zero esbarra no fato de os elementos seguros aceitarem só ECDSA P-256 [9] [14]. Por isso, a frase fala em "provar só o necessário" e não promete ZKP como diferença. Isso precisa de protótipo.
- **Fora da minha área:** se a alternativa da concorrência a destacar é a validação facial remota ou a CIN digital como produto, se o cliente final é o titular ou o verificador, e como posicionar isso no mercado. Essas decisões são do pilar de negócio.

### Frase da visão

Para o cidadão brasileiro que precisa provar quem é, ou só um dado seu, a sites, bancos e comércios, com o celular que tem, e que hoje entrega foto do documento e selfie a cada serviço num processo que já é alvo de deepfake e fraude, a carteira virtual biométrica é uma carteira de identidade digital no celular que permite comprovar só o que o serviço pede, com credenciais assinadas por emissores da ICP-Brasil. Diferentemente da validação facial remota, que envia o rosto pela rede a cada verificação, o nosso produto usa a biometria apenas para destravar uma chave guardada no hardware seguro do próprio celular, de modo que o que circula é uma assinatura verificável, e não o rosto da pessoa.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [Canaltech, Fraudes com imagens no gov.br mostram por que biometria sozinha não basta](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Pesquisa nova | Com "uma, duas fotos" o criminoso monta um vídeo verossímil; fotos impressas manipuladas também enganam sistemas biométricos; a biometria "não deve ser utilizada de forma isolada". Trata da conta gov.br | Crítica ao Caio; versão remontada: cujo, diferentemente do |
| 2 | [Folha PE, validação biométrica de conta ouro do gov.br dificulta ação de golpistas](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe como dor real do público brasileiro em torno da verificação facial | Versão remontada: cujo |
| 3 | [Serpro, recorde de usuários ouro no gov.br](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) | 2025 | Pesquisa prévia | Os níveis da conta gov.br usam validação facial contra bases do TSE e da CNH | Posição; versão remontada: diferentemente do |
| 4 | [CEN/TS 18099:2024, ataque por injeção biométrica](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura, o que exige teste no vínculo inicial | Crítica à Marina; versão remontada: cujo, diferentemente do, anotações |
| 5 | [Google, High Assurance Digital Credentials on Android](https://services.google.com/fh/files/misc/high_assurance_digital_credentials_on_android_report.pdf) | 2026 | Pesquisa nova (rodada anterior) | Biometria comparada no TEE, que só libera um token assinado para a chave assinar; chave presa ao aparelho com atestação para o emissor; StrongBox como nível mais alto | Elogios à Marina e ao Caio; críticas ao Caio e à Helena; versão remontada: que, O nosso produto, anotações |
| 6 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves no iPhone, com a biometria local | Elogio ao Caio; versão remontada: que, O nosso produto |
| 7 | [Biometric Update, Bhutan stands up self-sovereign identity](https://www.biometricupdate.com/202312/bhutan-stands-up-self-sovereign-identity-with-a-small-team-and-smaller-budget) e [Biometric Update 2025b, upgrade com liveness](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2023 e 2025 | Pesquisa nova (2023) e pesquisa prévia (2025) | Reconhecimento facial na primeira credencial, biometria a cada abertura com PIN de 4 dígitos, liveness reforçado depois do lançamento | Crítica à Marina; versão remontada: O nosso produto, anotações |
| 8 | [FaceTec, Intro to UR Codes](https://facetec.com/Intro_to_UR_Codes.pdf) e [Biometric Update 2025, UR Encoder](https://www.biometricupdate.com/202503/ur-encoder-launch-by-facetec-introduces-new-option-for-biometric-id-issuers) | 2025 | Pesquisa prévia | Credencial assinada (ECDSA) e comparação facial local, sem dado biométrico saindo do aparelho | Versão remontada: que |
| 9 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Os elementos seguros só aceitam ECDSA P-256, o que limita a criptografia de provas | Elogios à Marina e à Helena; posição; versão remontada: anotações |
| 10 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível na LGPD, com minimização e finalidade | Versão remontada: cujo |
| 11 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 (publicada em 04/09/2024; dados de abr. 2023 a fev. 2024) | Pesquisa nova (conferência da fonte da Marina) | Tentativas de fraude de documento "majoritariamente, na fase de abertura de conta"; sobreposição de foto, manual ou com IA, em RG e CNH verdadeiros; montagem de documento falso com dados de vítimas | Elogio e crítica à Marina; crítica ao Caio; posição; versão remontada: cujo |
| 12 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 (modificada em 19/11/2026) | Pesquisa nova (conferência da fonte da Helena) | Leitura parcial exibe CPF e data de nascimento e não confirma validade; leitura detalhada exige internet e conta gov.br | Elogio e crítica à Helena; posição; versão remontada: anotações |
| 13 | [Android 16 Compatibility Definition Document (CDD)](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 (atualizado em 02/12/2025) | Pesquisa nova | Com bloqueio de tela seguro, o aparelho "SHOULD include a biometric sensor" (não é obrigatório); Class 2 e 3 fazem a comparação em ambiente isolado; Class 3 exige keystore em hardware e taxa de aceitação de ataque de até 7%; só Class 3 libera chaves para apps de terceiros; sem biometria, a autenticação do bloqueio de tela é feita no ambiente isolado e libera as chaves. A seção 9.11 foi lida em resumo, e não na íntegra | Elogio e crítica ao Caio; posição; versão remontada: Para, que, anotações |
| 14 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte; ZKP não obrigatória | Elogios à Marina e à Helena; posição; versão remontada: anotações |
| 15 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Vínculo inicial como único momento de captura biométrica; recuperação após perder o aparelho exige refazer o vínculo; credenciais da ICP-Brasil validadas até a AC Raiz | Elogios à Marina e ao Caio; crítica à Marina; versão remontada: é um, O nosso produto, anotações |

Busca sem resultado útil (rodada anterior, mantida): procurei a participação de mercado dos celulares de entrada (até R$ 1.000) no Brasil e só encontrei listas de recomendação de compra, sem dados de vendas por faixa de preço. Por isso, a falta de biometria Class 3 nesses aparelhos continua marcada como hipótese.

Divergência registrada: a versão da Marina data a fonte da Serasa sobre fraude de documento como 2025; a página publicada é de 04/09/2024 [11].
