# Atividade 1: Visão de produto (Rafael Takahashi Moura, Desenvolvedor Mobile)

## Lacunas

| Lacuna | O que responder | Preenchimento |
|---|---|---|
| Para | Quem é o cliente final | O cidadão brasileiro que precisa provar quem é, ou só um dado seu (como ter mais de 18 anos), a sites, bancos e comércios, usando o celular que tem, inclusive um aparelho simples |
| cujo | O problema que precisa ser resolvido | Para se identificar, ele entrega foto do documento e selfie a cada serviço, e o rosto vira uma "senha" que circula pela rede, fica copiada em vários lugares e já é forjada com deepfake e foto manipulada para invadir contas [1] [2] [4]. A biometria é dado sensível, e cada cópia a mais é risco [10] |
| O | O nome do produto | Carteira virtual biométrica (a descrição não traz um nome comercial, então uso o nome descritivo) |
| é um | A categoria do produto | Carteira de identidade digital no celular, que guarda credenciais assinadas por emissores da cadeia ICP-Brasil |
| que | O benefício-chave, a razão para adquiri-lo | Permite provar só o que o serviço pede, com o dado ou com uma prova, liberado por uma biometria que acontece dentro do próprio aparelho e nunca sai dele [5] [6] [8] |
| diferentemente do | A alternativa da concorrência | Validação facial remota a cada acesso ou cadastro (selfie comparada a uma base central, como nos níveis da conta gov.br), que manda a imagem do rosto pela rede e pode ser enganada no próprio canal de captura [1] [3] [4] |
| O nosso produto | A diferença-chave | Usa a biometria só para destravar uma chave presa ao hardware seguro do celular (TEE ou elemento seguro no Android, Secure Enclave no iPhone). O que chega ao verificador é uma assinatura que ele confere pela cadeia até a AC Raiz, e não o rosto. O rosto só é capturado e comparado uma vez, no vínculo inicial [5] [6] [7] |

### Anotações para a discussão

- **Por que essa diferença, pela minha lente:** o ataque que mais vi é o que engana a captura do rosto (foto, deepfake, câmera virtual). Se o rosto só serve para liberar uma chave no aparelho, quem quiser se passar pela pessoa precisa do aparelho dela e da biometria dela ao mesmo tempo, e não só de uma foto. No Android, o sensor fala direto com o ambiente isolado, e o sistema operacional só repassa um token assinado que autoriza a chave a assinar [5].
- **O caminho mais fraco continua no vínculo inicial.** É o único momento em que o rosto é capturado e comparado, então é ali que o ataque por injeção vai se concentrar [4]. O Butão só reforçou o liveness depois do lançamento, e a lição é deixar isso no plano desde o início [7].
- **Premissa:** o celular tem biometria forte (Class 3 no Android) ou, ao menos, chave protegida em hardware. O documento do Google indica que o padrão é a chave no TEE e que o elemento seguro dedicado (StrongBox) é o nível mais alto, sem dizer quantos aparelhos o têm [5].
- **Hipótese (sem fonte):** parte dos celulares de entrada vendidos no Brasil não tem biometria Class 3. Não encontrei dados de participação por faixa de preço. Isso precisa de teste em aparelhos reais. O fallback (PIN do aparelho) tem de ser tão forte quanto a biometria, senão anula a biometria.
- **Incerteza técnica:** a promessa de prova de conhecimento zero esbarra no fato de os elementos seguros aceitarem só ECDSA P-256 [9]. Por isso, a frase fala em "provar só o necessário" e não promete ZKP como diferença. Isso precisa de protótipo.
- **Fora da minha área:** se a alternativa da concorrência a destacar é a validação facial remota ou a CIN digital como produto, e como posicionar isso no mercado. Essa decisão é do pilar de negócio.

## Frase da visão

Para o cidadão brasileiro que precisa provar quem é, ou só um dado seu, a sites, bancos e comércios, e que hoje entrega foto e selfie a cada serviço num processo que já é alvo de deepfake e fraude, a carteira virtual biométrica é uma carteira de identidade digital no celular que permite comprovar só o que o serviço pede, com credenciais assinadas por emissores da ICP-Brasil. Diferentemente da validação facial remota, que envia o rosto pela rede a cada verificação, o nosso produto usa a biometria apenas para destravar uma chave guardada no hardware seguro do próprio celular, de modo que o que circula é uma assinatura verificável, e não o rosto da pessoa.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [Canaltech, Fraudes com imagens no gov.br mostram por que biometria sozinha não basta](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Pesquisa nova | Com uma ou duas fotos, o criminoso monta um deepfake verossímil. Fotos impressas manipuladas também são usadas. A biometria "não deve ser utilizada de forma isolada" | cujo, diferentemente do |
| 2 | [Folha PE, validação biométrica de conta ouro do gov.br dificulta ação de golpistas](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe como dor real do público brasileiro em torno da verificação facial | cujo |
| 3 | [Serpro, recorde de usuários ouro no gov.br](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) | 2025 | Pesquisa prévia | Os níveis da conta gov.br usam validação facial contra bases do TSE e da CNH, solução próxima já conhecida do público | diferentemente do |
| 4 | [CEN/TS 18099:2024, ataque por injeção biométrica](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura, o que exige teste no vínculo inicial | cujo, diferentemente do, anotações |
| 5 | [Google, High Assurance Digital Credentials on Android](https://services.google.com/fh/files/misc/high_assurance_digital_credentials_on_android_report.pdf) | 2026 | Pesquisa nova | A biometria é comparada em ambiente isolado (TEE) e só libera um token assinado que autoriza a chave a assinar. Chave presa ao aparelho com atestação para o emissor. O padrão é a chave no TEE, e o StrongBox (elemento seguro dedicado) é o nível mais alto. Documento do próprio fornecedor da plataforma | que, O nosso produto, anotações |
| 6 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves no iPhone, com a biometria local | que, O nosso produto |
| 7 | [Biometric Update, Bhutan stands up self-sovereign identity with a small team and smaller budget](https://www.biometricupdate.com/202312/bhutan-stands-up-self-sovereign-identity-with-a-small-team-and-smaller-budget) e [Biometric Update 2025b, upgrade com liveness](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2023 e 2025 | Pesquisa nova (2023) e pesquisa prévia (2025) | No Bhutan NDI, o reconhecimento facial é usado na emissão da primeira credencial, e a biometria é pedida a cada abertura da carteira, com PIN de 4 dígitos. O liveness foi reforçado depois do lançamento | O nosso produto, anotações |
| 8 | [FaceTec, Intro to UR Codes](https://facetec.com/Intro_to_UR_Codes.pdf) e [Biometric Update 2025, UR Encoder](https://www.biometricupdate.com/202503/ur-encoder-launch-by-facetec-introduces-new-option-for-biometric-id-issuers) | 2025 | Pesquisa prévia | Verificação com credencial assinada (ECDSA) e comparação facial local, sem dado biométrico saindo do aparelho. Mostra que a abordagem é viável em produto real | que |
| 9 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Os elementos seguros só aceitam ECDSA P-256, o que limita a criptografia de provas | anotações |
| 10 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível na LGPD, com minimização e finalidade | cujo |

Busca sem resultado útil: procurei a participação de mercado dos celulares de entrada (até R$ 1.000) no Brasil e só encontrei listas de recomendação de compra, sem dados de vendas por faixa de preço. Por isso, a falta de biometria Class 3 nesses aparelhos ficou marcada como hipótese.
