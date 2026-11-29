# Atividade 1: Visão de produto, crítica rodada 3 (Rafael Takahashi Moura, Desenvolvedor Mobile)

Rodada `3` de no máximo `3`. Li, pela lente de quem constrói o app e de quem tenta atacá-lo, a seção `## Versão remontada` de `po-marina-quintela/3 - critica-2.md`, `uxr-caio-brandao/3 - critica-2.md` e `arq-helena-vasconcelos/3 - critica-2.md`, e as críticas que cada um fez à minha versão nesses registros. Não alterei nenhuma delas. A minha versão atual é a seção `## Versão remontada` de `dev-rafael-takahashi/3 - critica-2.md`.

Nota sobre a entrada: os registros da rodada 2 foram escritos em paralelo. Por isso, as críticas que eles trazem à minha versão foram feitas à versão da rodada 1, e boa parte delas eu já tinha tratado na rodada 2. Respondo abaixo ao que ainda vale para a versão atual.

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Trocou "uma única vez" por "no vínculo inicial [...] refeito só na renovação ou na troca do aparelho" e acrescentou às métricas quantas vezes o cliente volta ao vínculo. É exatamente onde o golpe de troca de aparelho vai aparecer, e é algo que o app consegue registrar desde o primeiro dia [15].
- Tirou "em um único passo do cliente". Do meu lado, um passo rápido demais facilitava o ataque por sobreposição na tela de pedido [18].
- Pôs a fraude por engenharia social nas métricas, separada da fraude no vínculo inicial. São dois ataques diferentes, com defesas diferentes: um engana a captura, o outro engana a pessoa.
- Registrou como incerteza "de onde vem a garantia de que a prova saiu de um aparelho íntegro". É a pergunta certa de quem compra, e tem resposta técnica (ver a crítica abaixo).

**Críticas**

- **A garantia do aparelho já tem resposta, com duas ressalvas que o banco vai perguntar.** No Android, todo aparelho com bloqueio de tela seguro "MUST support key attestation where the attestation signing key is protected by secure hardware" [13]. É essa atestação que mostra ao emissor que a chave está no hardware, qual app a pediu e o estado do boot [5] [17]. As ressalvas: ela encadeia a uma AC da plataforma, e não à ICP-Brasil [5] [17], e só fecha o caminho do app clonado se o emissor recusar a chave que não estiver no hardware, o que é regra de governança, como a Helena apontou. Sugiro que a incerteza passe a dizer isso, em vez de ficar em aberto.
- **O caminho inicial começa pelo público com o aparelho mais simples.** Ela escolhe a abertura de conta e cita os desbancarizados como as vítimas principais da fraude de documento [11]. **Hipótese (sem fonte):** é também o público com mais celulares de entrada, sem biometria Class 3. Nesses aparelhos, só a Class 3 libera chaves do Keystore; uma biometria Class 2, comum em desbloqueio facial simples, não serve para isso [13]. O caminho pelo bloqueio de tela precisa estar pronto e testado desde o primeiro piloto, e não depois. Opinião da minha área.
- **"Sem que [...] dado desnecessário saiam do aparelho" continua sem a chave do aparelho.** A credencial leva a chave pública à qual está ligada [16]. Ela já registra nas incertezas que não promete anonimato [16], o que resolve a frase; só falta dizer que o lote de credenciais, que evita o cruzamento entre verificadores, tem custo no aparelho, que ainda precisa de protótipo.

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- Corrigiu a lacuna "que": a carteira é "destravada no próprio aparelho pela biometria ou, quando o celular não tem leitor, pelo bloqueio de tela". Conferi a fonte que ele usa no texto da própria definição de compatibilidade: o aparelho com bloqueio de tela seguro "SHOULD include a biometric sensor" [13]. Ele leu certo.
- A nota sobre app falso é um ponto que eu não tinha e que aceito (ver a resposta abaixo). Uma carteira que guarda a identidade é um alvo natural de app clonado ou falso. Não abri a pesquisa da Cetic.br que ele cita, e por isso não uso os percentuais dele como argumento meu.
- Escreveu que o bloqueio de tela "precisa ser testado com esse público, e não só desenhado". É o mesmo "já testamos isso, ou estamos supondo?" que eu faço.

**Críticas**

- **O bloqueio de tela entrou, mas sem a exigência de força.** Se o caminho de reserva aceitar um PIN curto, ele anula a biometria para todo mundo, e não só para quem tem celular simples; o Butão usava PIN de 4 dígitos para abrir a carteira [7]. A inclusão que ele defende e a segurança que eu defendo se encontram aqui: o caminho de reserva precisa ser fácil de usar e difícil de adivinhar. Fica para o teste dele. Opinião da minha área.
- **"Sem foto, biometria nem dados além do pedido" continua sem a chave do aparelho.** O que sai do aparelho também é a chave pública e a assinatura do aparelho [16], e isso liga uma apresentação à outra se a chave não for nova a cada credencial [5] [16]. É a crítica da rodada 2, que ele ainda não tinha lido.
- **A tela de pedido, que é a diferença-chave dele, precisa ser protegida contra sobreposição.** Se outro app desenhar por cima, a pessoa vê uma coisa e aprova outra [18]. Isso não muda a frase dele, mas é requisito da tela que ele vai testar.
- **App falso: a atestação ajuda só em parte.** A atestação mostra ao emissor qual app pediu a chave [5], então um app falso não recebe credencial. Mas ela não impede que o app falso imite a carteira e colete os dados que a pessoa digita. Opinião da minha área: essa parte é educação do usuário e retirada de apps falsos das lojas, e não criptografia.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- A crítica de governança sobre a atestação procede, e eu a aceito (ver a resposta). Conferi na definição de compatibilidade o que o aparelho garante: com bloqueio de tela seguro, o Keystore "MUST" ser apoiado num ambiente de execução isolado, e a atestação "MUST" usar chave protegida por hardware seguro [13]. O certificado de atestação traz o nível (Software, TrustedEnvironment, StrongBox) [17]. O mecanismo existe; quem decide o que aceitar é a regra do ecossistema, como ela diz.
- A revogação por lista responde à crítica que fiz na rodada 1. Conferi a W3C Bitstring Status List: a lista padrão tem 131.072 entradas, "equivalent to 16 KB of single bit values", e o GZIP a reduz "to a few hundred bytes" [19]. Pelo tamanho, cabe com folga num celular simples. A especificação também prevê que o titular entregue a lista junto com a credencial, de modo que "the verifier does not need to contact the issuer" [19].
- Respondeu à minha crítica da rodada 1 sobre a chave presa ao aparelho, e a lacuna "que" agora diz onde a chave fica. Também separou nas notas as duas assinaturas da apresentação [16].

**Críticas**

- **"Depois de um desbloqueio biométrico" continua na lacuna "que" e na frase.** O sensor não é obrigatório [13], e o Caio apontou o mesmo. Sem sensor Class 3, a chave é liberada pelo bloqueio de tela [13]. A versão dela continua condicionando o benefício à biometria.
- **A pergunta dela ("quantos aparelhos ficam sem hardware seguro?") tem uma resposta parcial na norma.** Aparelho Android certificado com bloqueio de tela seguro tem Keystore em ambiente isolado e atestação [13]. A exceção são aparelhos lançados numa versão anterior do Android que não declaram leitor de digital [13]. O StrongBox é só "STRONGLY RECOMMENDED" [13]. Por isso, uma regra de governança que exigir StrongBox vai excluir muito mais aparelhos do que uma que exigir o ambiente isolado. **Hipótese (sem fonte):** a maioria dos celulares de entrada não tem StrongBox. Não encontrei dado de participação por faixa de preço.
- **A atestação é uma segunda âncora, fora da ICP-Brasil, e a nota dela não diz isso.** A atestação encadeia a uma AC reconhecida pela plataforma [5], num certificado X.509 próprio [17]. A arquitetura de confiança dela passa a depender dessa cadeia para aceitar o aparelho. É a crítica da rodada 2, que ela ainda não tinha lido.
- **"Lista que pode guardar consigo, sem consultar o emissor a cada uso" está na diferença-chave como fato, mas o uso sem rede não está na fonte.** O próprio algoritmo de validação manda buscar a lista pelo endereço e dá erro se a busca falhar [19], e o `ttl` é opcional, sem valor padrão [19]. A nota dela diz que o uso sem rede não é tratado diretamente, o que confere com o que li; mas a lacuna promete mais do que a nota. Opinião da minha área: deixar o "sem rede" como hipótese até um protótipo, e definir quanto tempo uma lista guardada continua aceitável.
- **Fontes que não conferi:** não abri o HAIP 1.0 que ela cita, e por isso não comento as exigências que ela atribui a ele.

## Resposta às críticas recebidas

As críticas abaixo estão nos registros da rodada 2 dos demais e foram feitas à minha versão da rodada 1.

**Já tratadas na rodada 2** (mantenho o que fiz)

- **Frase com "a cada verificação" e lacuna com "a cada cadastro ou validação" (Marina e Caio).** A frase agora diz "para ser comparada".
- **"Foto do documento e selfie a cada serviço" como fato (Marina e Caio).** A frequência é hipótese.
- **"Token assinado" (Marina e Helena).** Corrigido para token autenticado por HMAC [5].
- **Frase sem a tela de pedido (Caio).** A frase diz que a carteira mostra o que o serviço pede.
- **Duas assinaturas misturadas (Helena).** Separadas na diferença-chave [16].
- **Chave do aparelho como identificador (Helena).** A chave é nova por credencial [5] [16], com o custo no aparelho como hipótese.

**Aceito nesta rodada**

- **A atestação só fecha o caminho do app clonado se houver regra de governança (Helena).** Ela está certa: a atestação diz em que nível a chave está [17], mas não decide nada. A minha anotação dizia "a atestação de chave fecha esse caminho". Agora diz que fecha se o emissor recusar a chave de nível Software, e recomendo, pela minha área, exigir o ambiente isolado como mínimo e não o StrongBox, para não excluir o celular simples [13].
- **App falso de carteira (Caio).** Entra nas anotações como risco, com o que a atestação resolve e o que não resolve [5].
- **A pergunta da Helena sobre aparelhos sem hardware seguro.** Respondi com a definição de compatibilidade [13] e registrei nas anotações.

**Rejeito**

- **O verificador como cliente final (Marina).** Mantenho a resposta da rodada 2: é decisão de negócio, fora da minha área, e nada do que o aparelho precisa garantir muda com essa escolha.

## Posição sobre a minha versão

**Defendo a minha versão.**

O escopo continua o mesmo: o cliente final é o cidadão titular, inclusive com celular simples, e a diferença-chave é a biometria, ou na falta dela o bloqueio de tela, que só destrava uma chave presa ao hardware, de modo que o que chega ao serviço é uma prova assinada, e não o rosto. As críticas desta rodada deixaram as anotações mais precisas sobre o que o aparelho garante e o que depende de regra, mas não mudaram o que a visão promete.

O que mudou da versão atual para a versão remontada, e por quê:

- **"Para" e "que":** passam a dizer que só a biometria forte (Class 3) libera a chave, e que sem ela vale o bloqueio de tela, pelo texto da definição de compatibilidade [13].
- **Anotações:** a atestação depende da regra do emissor, com a recomendação de exigir o ambiente isolado e não o StrongBox, pela crítica da Helena e pela definição de compatibilidade [13] [17]; a chave de atestação é compartilhada por modelo e não vira identificador do aparelho [13]; o risco de app falso, pela crítica do Caio [5]; a lista de revogação cabe no celular simples, mas o uso sem rede continua hipótese [19]; o iPhone tem atestação ainda a confirmar, porque a busca falhou.
- **Frase da visão:** acrescentei o bloqueio de tela, para a frase não excluir quem não tem sensor, que é a crítica que fiz à Helena e que valia também para mim.

## Versão remontada

### Lacunas

| Lacuna | O que responder | Preenchimento |
|---|---|---|
| Para | Quem é o cliente final | O cidadão brasileiro que precisa provar quem é, ou só um dado seu (como ter mais de 18 anos), a sites, bancos e comércios, usando o celular que tem, inclusive um aparelho simples, sem biometria forte [13] |
| cujo | O problema que precisa ser resolvido | Para se identificar, ele envia foto do documento e selfie, e o rosto vira uma "senha" que circula pela rede, fica copiada em vários lugares e já é forjada com deepfake montado a partir de poucas fotos e com foto sobreposta em documento verdadeiro, sobretudo na abertura de conta [1] [2] [4] [11]. A biometria é dado sensível, e cada cópia a mais é risco [10]. **Hipótese:** que ele repita esse envio a cada novo serviço; não encontrei dado público de frequência |
| O | O nome do produto | Carteira virtual biométrica (a descrição não traz um nome comercial, então uso o nome descritivo) |
| é um | A categoria do produto | Carteira de identidade digital no celular, que guarda credenciais assinadas por emissores da cadeia ICP-Brasil [15] |
| que | O benefício-chave, a razão para adquiri-lo | Mostra o que o serviço pede e permite provar só isso, com o dado ou com uma prova, liberado por uma biometria forte, ou na falta dela pelo bloqueio de tela, verificada dentro do próprio aparelho, sem que foto ou biometria saiam dele [5] [6] [8] [13] [15] |
| diferentemente do | A alternativa da concorrência | Validação facial remota a cada cadastro ou validação (selfie comparada a uma base central, como nos níveis da conta gov.br), que manda a imagem do rosto pela rede e pode ser enganada no próprio canal de captura [1] [3] [4] |
| O nosso produto | A diferença-chave | Usa a biometria só para destravar uma chave presa ao hardware seguro do celular (ambiente isolado ou elemento seguro no Android, Secure Enclave no iPhone), gerada para cada credencial e atestada ao emissor. O verificador recebe duas assinaturas: a do emissor, que ele confere pela cadeia até a AC Raiz, e a do aparelho, que ele confere pela chave pública que vem na credencial. Nenhuma delas é o rosto, que só é capturado e comparado no vínculo inicial [5] [6] [7] [13] [15] [16] [17] |

#### Anotações para a discussão

- **Por que essa diferença, pela minha lente:** o ataque que mais vi é o que engana a captura do rosto (foto, deepfake, câmera virtual). Se o rosto só serve para liberar uma chave no aparelho, quem quiser se passar pela pessoa precisa do aparelho dela e da biometria dela ao mesmo tempo, e não só de uma foto. No Android, a comparação acontece no ambiente isolado, e o KeyMint só usa a chave depois de verificar um token de autenticação de hardware autenticado por HMAC, com um segredo entre o TEE e o elemento seguro, que o sistema operacional não consegue forjar [5] [13].
- **O que o aparelho Android garante.** Com bloqueio de tela seguro, o Keystore tem de ser apoiado num ambiente de execução isolado, e a atestação de chave tem de usar uma chave protegida por hardware seguro [13]. A exceção são aparelhos lançados numa versão anterior do Android sem leitor de digital [13]. O StrongBox, um processador seguro dedicado, é só fortemente recomendado [13].
- **A atestação fecha o caminho do app clonado, se o emissor a exigir.** Se a chave puder ser copiada, um app clonado num celular com root apresenta a credencial de outra pessoa com uma assinatura válida do emissor. A atestação mostra ao emissor o nível em que a chave está (Software, TrustedEnvironment ou StrongBox), qual app a pediu e o estado do boot verificado [5] [17]. Ela só protege se o emissor recusar a chave de nível Software: é uma regra de governança, e não do aparelho. Pela minha área, a regra deve exigir o ambiente isolado como mínimo, e não o StrongBox, para não excluir o celular simples. **Hipótese (sem fonte):** a maioria dos celulares de entrada não tem StrongBox.
- **A atestação não identifica o aparelho.** A chave que assina a atestação não pode ser usada como identificador permanente, e é compartilhada por modelo, salvo em modelos com 100.000 unidades ou mais [13]. Isso evita que a própria atestação vire rastreio.
- **A atestação é uma segunda âncora, fora da ICP-Brasil (hipótese).** A atestação encadeia a uma AC reconhecida pela plataforma [5], num certificado X.509 próprio [17]. Não encontrei atestação de aparelho encadeada à AC Raiz da ICP-Brasil. O emissor passa a depender dessa outra cadeia para aceitar o aparelho, e isso precisa ser tratado na arquitetura.
- **iPhone (hipótese).** A Secure Enclave guarda a chave e o Face ID a libera no aparelho [6]. Não consegui ler a documentação de atestação da Apple: a página voltou vazia. Como a atestação é feita no iPhone, e a que AC ela encadeia, fica para conferir antes de virar requisito.
- **A chave do aparelho não pode virar identificador.** O verificador confere a assinatura do aparelho com a chave pública que vem na credencial [16]. Se for sempre a mesma, verificadores conseguem cruzar o titular. Por isso, a chave tem de ser nova para cada credencial do lote [5] [16]. **Hipótese (sem fonte):** num celular simples, sem StrongBox e com pouco armazenamento, gerar, guardar e renovar o lote pode pesar. Precisa de protótipo.
- **O caminho mais fraco continua no vínculo inicial.** É o único momento em que o rosto é capturado e comparado, então é ali que o ataque por injeção vai se concentrar [4]. Como perder ou trocar o aparelho obriga a refazer o vínculo [15], ele não acontece só uma vez na vida do cliente, e cada repetição é uma nova chance para o atacante. O Butão só reforçou o liveness depois do lançamento, e a lição é deixar isso no plano desde o início [7].
- **Aparelhos simples e o caminho de reserva:** a biometria não é obrigatória no Android, e só a biometria Class 3 libera chaves do Keystore para apps de terceiros; uma biometria Class 2 pode ser usada pelo app, mas não libera a chave [13]. Sem Class 3, a chave é liberada pelo bloqueio de tela, também verificado no ambiente isolado [13]. O bloqueio de tela usado no lugar da biometria tem de ser tão forte quanto ela, senão a anula; o Butão usava PIN de 4 dígitos para abrir a carteira [7]. **Hipótese (sem fonte):** parte dos celulares de entrada vendidos no Brasil não tem biometria Class 3. Não encontrei dados de participação por faixa de preço; isso precisa de teste em aparelhos reais.
- **A tela de pedido é superfície de ataque.** É nela que a pessoa decide o que compartilhar, e é ela que um app malicioso tenta cobrir com uma sobreposição para que a pessoa aprove outra coisa. O OWASP trata isso como categoria própria de teste (MASTG-TEST-0035, ataques por sobreposição) [18]. A proteção contra sobreposição entra como requisito da tela de consentimento.
- **App falso de carteira.** Uma carteira que guarda a identidade é alvo de app falso. A atestação mostra ao emissor qual app pediu a chave [5], então o app falso não recebe credencial. Mas ela não impede que o app falso imite a carteira e colete o que a pessoa digita. Opinião da minha área: essa parte depende de educação do usuário e de retirar os apps falsos das lojas.
- **Verificação presencial sem rede (hipótese).** A assinatura feita no aparelho não depende de rede, e o cofre local evita expor horário, data e IP de cada uso a um servidor central [5]. A lista de revogação padrão tem 16 KB, ou algumas centenas de bytes comprimida, e o titular pode entregá-la junto com a credencial, sem que o verificador consulte o emissor [19]. Pelo tamanho, cabe num celular simples. Mas o algoritmo de validação busca a lista pelo endereço, e o tempo de vida da lista é opcional [19]: o uso sem rede não está na norma. É preciso definir quanto tempo uma lista guardada continua aceitável e testar num celular simples. Se a revogação exigir consulta online a cada uso, a carteira perde essa vantagem sobre a leitura da CIN, que só confirma a validade com internet e conta gov.br [12].
- **O que a carteira não fecha sozinha (opinião da minha área):** engenharia social. O golpista que convence a pessoa a desbloquear e compartilhar, ou a trocar de aparelho, não precisa enganar a biometria. Isso fica como risco para as próximas atividades, sem mudar a frase.
- **Incerteza técnica:** a promessa de prova de conhecimento zero esbarra no fato de os elementos seguros aceitarem só ECDSA P-256 [9] [14]. Por isso, a frase fala em "provar só o necessário" e não promete ZKP como diferença. Isso precisa de protótipo.
- **Fora da minha área:** se a alternativa da concorrência a destacar é a validação facial remota ou a CIN digital como produto, se o cliente final é o titular ou o verificador, e como posicionar isso no mercado. Essas decisões são do pilar de negócio. A regra de quais aparelhos o emissor aceita é governança do ecossistema; da minha área vem só o que cada regra exclui.

### Frase da visão

Para o cidadão brasileiro que precisa provar quem é, ou só um dado seu, a sites, bancos e comércios, com o celular que tem, e que hoje se identifica enviando foto do documento e selfie num processo que já é alvo de deepfake e fraude, a carteira virtual biométrica é uma carteira de identidade digital no celular que mostra o que o serviço pede e permite comprovar só isso, com credenciais assinadas por emissores da ICP-Brasil. Diferentemente da validação facial remota, que envia a imagem do rosto pela rede para ser comparada, o nosso produto usa a biometria, ou na falta dela o bloqueio de tela, apenas para destravar uma chave guardada no hardware seguro do próprio celular, de modo que o que chega ao serviço é uma prova assinada, e não o rosto da pessoa.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [Canaltech, Fraudes com imagens no gov.br mostram por que biometria sozinha não basta](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Pesquisa nova (rodada individual) | Com "uma, duas fotos" o criminoso monta um vídeo verossímil; fotos impressas manipuladas também enganam sistemas biométricos | Versão remontada: cujo, diferentemente do |
| 2 | [Folha PE, validação biométrica de conta ouro do gov.br dificulta ação de golpistas](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe como dor real do público brasileiro em torno da verificação facial | Versão remontada: cujo |
| 3 | [Serpro, recorde de usuários ouro no gov.br](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) | 2025 | Pesquisa prévia | Os níveis da conta gov.br usam validação facial contra bases do TSE e da CNH | Versão remontada: diferentemente do |
| 4 | [CEN/TS 18099:2024, ataque por injeção biométrica](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Versão remontada: cujo, diferentemente do, anotações |
| 5 | [Google, High Assurance Digital Credentials on Android](https://services.google.com/fh/files/misc/high_assurance_digital_credentials_on_android_report.pdf), seções 2.4.1, 2.5, 3 e 4.1 | 2026 (agosto) | Pesquisa nova (rodada 1, relida na rodada 2) | KeyMint só opera após verificar o HMAC de um Hardware Authentication Token; a atestação prova que a chave está no hardware, identifica o app e o estado do boot e "chains back to a recognized Certificate Authority"; chaves aleatórias e desvinculáveis; o cofre local assina sem rede. Documento do próprio fornecedor da plataforma | Críticas à Marina, ao Caio e à Helena; resposta; versão remontada: que, O nosso produto, anotações |
| 6 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves no iPhone, com a biometria local | Versão remontada: que, O nosso produto, anotações |
| 7 | [Biometric Update, Bhutan stands up self-sovereign identity](https://www.biometricupdate.com/202312/bhutan-stands-up-self-sovereign-identity-with-a-small-team-and-smaller-budget) e [Biometric Update 2025b](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2023 e 2025 | Pesquisa nova (2023) e pesquisa prévia (2025) | Biometria a cada abertura com PIN de 4 dígitos; liveness reforçado depois do lançamento | Crítica ao Caio; versão remontada: O nosso produto, anotações |
| 8 | [FaceTec, Intro to UR Codes](https://facetec.com/Intro_to_UR_Codes.pdf) e [Biometric Update 2025, UR Encoder](https://www.biometricupdate.com/202503/ur-encoder-launch-by-facetec-introduces-new-option-for-biometric-id-issuers) | 2025 | Pesquisa prévia | Credencial assinada (ECDSA) e comparação facial local | Versão remontada: que |
| 9 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Os elementos seguros só aceitam ECDSA P-256 | Versão remontada: anotações |
| 10 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível na LGPD | Versão remontada: cujo |
| 11 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 (publicada em 04/09/2024) | Pesquisa nova (rodada 1) | Fraude de documento "majoritariamente, na fase de abertura de conta"; sobreposição de foto em RG e CNH verdadeiros; desbancarizados como alvo principal | Crítica à Marina; versão remontada: cujo |
| 12 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Pesquisa nova (rodada 1) | A leitura detalhada exige internet e conta gov.br | Versão remontada: anotações |
| 13 | [Android 16 Compatibility Definition Document (CDD)](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10, 9.11 e 9.11.2 | 2025 (atualizado em 02/12/2025) | Pesquisa nova (rodada 1; seções 9.11 e 9.11.2 lidas nesta rodada) | "SHOULD include a biometric sensor"; para liberar chaves a apps de terceiros, "MUST meet the requirements for Class 3", enquanto o uso por apps aceita Class 3 ou Class 2; com bloqueio de tela seguro, "MUST back up the keystore implementation with an isolated execution environment" e "MUST support key attestation where the attestation signing key is protected by secure hardware"; a chave de atestação não pode ser identificador permanente e é compartilhada por SKU abaixo de 100.000 unidades; exceção para aparelhos lançados em versão anterior sem leitor de digital; StrongBox "STRONGLY RECOMMENDED" | Críticas à Marina e à Helena; elogios ao Caio e à Helena; resposta; posição; versão remontada: Para, que, O nosso produto, anotações |
| 14 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Versão remontada: anotações |
| 15 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Tela de pedido; vínculo inicial como único momento de captura biométrica; recuperação exige refazer o vínculo; credenciais da ICP-Brasil validadas até a AC Raiz | Elogio à Marina; versão remontada: é um, que, O nosso produto, anotações |
| 16 | [IETF RFC 9901, SD-JWT](https://www.rfc-editor.org/rfc/rfc9901.html), seções 1, 3.4, 4.1.2, 4.3.2 e 10.1 | 2025 | Pesquisa prévia (link); seções lidas na rodada 2 | O verificador confere a assinatura do KB-JWT com a chave pública da credencial; chaves e sais novos para cada credencial do lote | Críticas à Marina e ao Caio; elogio à Helena; resposta; versão remontada: O nosso produto, anotações |
| 17 | [AOSP, Key and ID attestation](https://source.android.com/docs/security/features/keystore/attestation) | 2026 (consultada na rodada 2) | Pesquisa nova | A atestação mostra se a chave "is hardware-backed"; certificado X.509 com o nível de segurança (Software, TrustedEnvironment, StrongBox) e o estado do boot | Crítica à Marina; elogio e crítica à Helena; resposta; versão remontada: O nosso produto, anotações |
| 18 | [OWASP MASTG-TEST-0035, Testing for Overlay Attacks](https://mas.owasp.org/MASTG/tests/android/MASVS-PLATFORM/MASTG-TEST-0035/) | 2026 (consultada na rodada 2) | Pesquisa nova | Teste próprio do OWASP para ataques por sobreposição no Android. Só li o título e a classificação | Elogio à Marina; crítica ao Caio; versão remontada: anotações |
| 19 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/), seções 1, 1.1, 2.2, 3.1 e 3.2 | 2025 (Recomendação de 15/05/2025) | Pesquisa nova (fonte citada pela Helena, conferida nesta rodada) | 131.072 entradas, "equivalent to 16 KB"; GZIP reduz "to a few hundred bytes"; o titular pode entregar a lista e "the verifier does not need to contact the issuer"; o algoritmo de validação busca a lista pelo endereço e dá erro se falhar; `ttl` opcional, sem valor padrão. As seções 3.3 em diante, 6 e 7 não foram lidas na íntegra | Elogio e crítica à Helena; posição; versão remontada: anotações |

Busca que falhou: tentei ler a documentação de App Attest da Apple (`developer.apple.com/documentation/devicecheck`), para saber como a atestação de chave funciona no iPhone e a que AC ela encadeia. As páginas voltaram só com o título. Por isso, a atestação no iPhone ficou como hipótese.

Busca sem resultado útil (mantida das rodadas anteriores): participação de mercado dos celulares de entrada no Brasil por faixa de preço. Por isso, a falta de biometria Class 3 e de StrongBox nesses aparelhos continua marcada como hipótese.

Fontes dos colegas não conferidas: não abri a pesquisa da Cetic.br citada pelo Caio nem o HAIP 1.0 citado pela Helena. Comento só a forma como entram nas versões, sem usar os números delas como argumento meu.

Divergência registrada: a Helena escreve que a Bitstring Status List manda o verificador guardar a lista ("SHOULD cache"). No trecho que consegui ler, encontrei a recomendação ao emissor de publicar a lista de forma que possa ser guardada, e não a frase dirigida ao verificador, que estaria numa parte da seção 3.2 que não li na íntegra [19]. Não a contesto; só não a confirmei.
