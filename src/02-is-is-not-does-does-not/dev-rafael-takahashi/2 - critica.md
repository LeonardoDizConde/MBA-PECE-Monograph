# Atividade 2: crítica, defesa e negociação, rodada 1 (Rafael Takahashi Moura, Desenvolvedor Mobile)

Objetivo central usado: entregar uma carteira em que o serviço recebe uma prova assinada, e não o rosto, que funcione no celular que o público tem e resista a ataque (visão do produto [1] mais o objetivo da atividade).

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**
- Separa **(nunca)** de **(ainda não)** no "não faz". Isso vira backlog direto: o que nunca entra e o que só espera. [1]
- "Não é fornecedor de KYC completo" fecha uma fronteira que eu não tinha desenhado. A decisão de abrir a conta fica com o banco [14].
- Cada objetivo vem com uma medida (conversão, plataformas integradas, campos recebidos). Dá para saber se o produto chegou lá.

**Críticas**
- Nada no quadro cobre o ataque ao vínculo inicial (câmera virtual, vídeo injetado) nem o fallback fraco. O "nunca recupera sem refazer o vínculo" ajuda, mas não basta. [5][10]
- A "verificação presencial por QR ou NFC" fica em "ainda não" sem custo apontado. Do lado do aparelho ela é barata, porque o padrão já existe [8]. Isso é discussão de prazo, não de impossibilidade.
- Compatibilidade com celular simples não é categoria nos trade-offs, embora "acessível" esteja no quadro. Sem ela, o requisito some na hora de priorizar. [13]

### Caio Brandão (UX Researcher)

**Elogios**
- "Não aceita pedido de terceiro para liberar a carteira" e "não recupera por SMS ou e-mail" batem com o meu "não faz" do fallback. O golpe de engenharia social é o mesmo caminho fraco visto pelo usuário [17].
- O resultado "válido ou inválido" para o verificador leigo e a categoria Desempenho são coisas que eu não tinha. No celular simples, a resposta rápida no balcão é requisito técnico também.
- Todo ponto sem evidência vem marcado como hipótese, com teste de cinco pessoas. É o mesmo espírito do meu pedido de protótipo.

**Críticas**
- Segurança em 4, abaixo de usabilidade, não se sustenta no aparelho. O golpe chega pela pessoa, mas a chave no hardware é o que impede o clone quando a pessoa erra. Não abri a fonte [12] e não sei se ela fala de rebaixar segurança. (opinião da minha área)
- "Mostra quem está pedindo" só vale se o verificador for autenticado. Sem registro do verificador, o nome na tela é falsificável. A norma europeia exige esse registro [16].
- O histórico de compartilhamento é bom, mas é dado sensível. Ele precisa ficar só no aparelho, atrás do desbloqueio. (opinião da minha área)

### Helena Vasconcelos (Arquiteta)

**Elogios**
- Separa divulgação seletiva de prova de conhecimento zero (ZKP). Isso evita prometer o que o elemento seguro não faz, pois ele só aceita ECDSA P-256 [6].
- "Copia a chave para a nuvem ou outro aparelho" está em "não faz", como no meu quadro. É a base de tudo [12].
- Aponta o custo da credencial em lote (mais emissões e mais gestão) em vez de só propô-la.

**Críticas**
- Funcionamento offline em último lugar e "pode vir depois" é aceitável como prazo. Mas vale registrar que o presencial reaproveita a mesma chave e o mesmo formato mdoc, e o custo cresce se a escolha do formato o excluir [8].
- A credencial em lote não foi testada em aparelho simples. Muitas chaves e provas guardadas pesam em celular de entrada. (hipótese minha)
- O trade-off "Segurança (da chave, do vínculo e da assinatura)" cita o vínculo, mas o quadro não diz como ele resiste a deepfake injetado [5].

## Defesa e negociação

### Inegociáveis

1. **Chave presa ao hardware, sem cópia para a nuvem ou para outro aparelho.**
   - **Por que:** quem copia a chave não precisa da biometria do titular. O FIDO distingue passkey sincronizada de passkey presa ao aparelho justamente por isso [12]. O hardware seguro que guarda a chave é o do Android [3] e o do iPhone [4].
   - **Importância para o produto:** sem isso a carteira dá a um fraudador uma prova "verdadeira". O custo é refazer o vínculo ao perder o celular [9].
2. **Nenhum caminho alternativo mais fraco que o principal.** Vale para o fallback (SMS, e-mail, PIN fraco) e para o vínculo inicial, que precisa resistir a câmera virtual e vídeo injetado.
   - **Por que:** o atacante procura o caminho mais fraco. A injeção de imagem no canal de captura é um ataque catalogado [5], e o Butão só reforçou o liveness depois do lançamento [10]. O fallback fraco vem do que vi em pentest (opinião da minha área).
   - **Importância para o produto:** o vínculo inicial é o único momento com o rosto. Se ele for forjado, a ICP-Brasil assina uma identidade falsa.
3. **Funcionar em aparelho simples sem baixar o nível da chave.** Onde falta biometria forte, vale o bloqueio de tela de força mínima. A chave continua no hardware.
   - **Por que:** a visão do produto inclui "celular simples" [1], e as habilidades digitais acompanham o aparelho [13]. A biometria Class 3 é a que libera chaves do Keystore [3].
   - **Importância para o produto:** um app que só roda em celular de ponta exclui parte do público e deixa de cumprir a visão.

Todos os três vêm dos princípios e das prioridades do meu perfil.

### Pontos em disputa

**Ponto:** ordem entre segurança, acessibilidade e usabilidade.
- **Minha resposta:** segurança 8, compatibilidade com aparelho simples 6, usabilidade 5, sem categoria de acessibilidade.
- **Por que coloquei:** a carteira só vale se a prova não puder ser clonada. Compatibilidade fica abaixo, pois no aparelho sem Class 3 aceito o bloqueio de tela, mas não aceito abrir mão da chave no hardware.
- **Importância para o produto:** ordem errada pode levar a abrir mão da chave no hardware para ganhar conforto.
- **Resposta dos demais:** Marina (7) e Helena (8) põem segurança em primeiro. Caio põe acessibilidade em 7 e segurança em 4, porque o golpe chega pela pessoa [17].
- **Minha posição:** cedo em parte. Aceito acessibilidade como categoria e acima da privacidade, que já é garantida pelos "nunca" do quadro. Não cedo segurança abaixo de usabilidade: toca os inegociáveis 1 e 2.
- **Proposta que eu assinaria:** segurança em primeiro, acessibilidade e inclusão em segundo. Os "nunca" garantem o mínimo de privacidade, e a engenharia social é tratada no "faz" (quem pede, histórico), e não rebaixando a chave.

**Ponto:** proteção do vínculo inicial e do app (anti-injeção, integridade do aparelho).
- **Minha resposta:** "faz" detecta câmera virtual e vídeo injetado no vínculo, e confere a integridade do aparelho como um sinal, e não como bloqueio total [7].
- **Por que coloquei:** é onde o ataque por deepfake se concentra [5]. O próprio Google diz que o veredito de integridade é um sinal entre outros [7].
- **Importância para o produto:** protege a única captura do rosto e o selo da ICP-Brasil.
- **Resposta dos demais:** nenhum dos três traz isso no quadro. Helena cita "segurança do vínculo" só como categoria.
- **Minha posição:** não cedo, toca o inegociável 2. Dúvida para Helena: se a captura do rosto acontece no app ou no PSBio. Se for no PSBio, a proteção cabe a ele (hipótese a confirmar).
- **Proposta que eu assinaria:** o item entra no "faz" de todos. Onde a captura for do PSBio, vira exigência ao PSBio.

**Ponto:** apresentação presencial sem internet (QR, BLE).
- **Minha resposta:** estava em "faz" [8] e em trade-off 2.
- **Por que coloquei:** o padrão mdoc já traz o presencial, e ele reaproveita a mesma chave no aparelho.
- **Importância para o produto:** alcança verificador sem rede, como o pequeno comerciante.
- **Resposta dos demais:** Marina põe em "ainda não" e começa pelo canal remoto. Helena põe offline em último e "pode vir depois".
- **Minha posição:** cedo. Não é inegociável, é prazo.
- **Proposta que eu assinaria:** a primeira versão é remota, e o presencial vai para "ainda não faz". A escolha do formato não deve fechar essa porta.

**Ponto:** credencial emitida em lote, uma por verificador (Helena).
- **Minha resposta:** não tinha.
- **Por que coloquei:** não coloquei. Do aparelho, muitas chaves e provas guardadas custam espaço e emissões em celular de entrada.
- **Importância para o produto:** dificulta rastrear o titular entre verificadores, um ganho real de privacidade.
- **Resposta dos demais:** Helena propõe e marca como hipótese. Marina e Caio não tratam.
- **Minha posição:** cedo em parte. Fica de fora a promessa antes de medir.
- **Proposta que eu assinaria:** "faz" condicionado a um teste curto em lote de aparelhos de até R$ 1.000 (hipótese minha, sem fonte). Se não couber, volta para "ainda não".

**Ponto:** mostrar quem está pedindo e guardar o histórico (Caio).
- **Minha resposta:** não tinha.
- **Por que coloquei:** não coloquei. O nome na tela só ajuda se o verificador for autenticado, e o histórico é dado sensível.
- **Importância para o produto:** ataca o golpe de engenharia social, que é dor real [17].
- **Resposta dos demais:** Caio propõe, como hipótese de proteção contra golpe. Marina e Helena não tratam.
- **Minha posição:** cedo em parte. Fica de fora o nome sem verificador registrado.
- **Proposta que eu assinaria:** mostra quem pede quando o verificador está registrado [16]. Se não estiver, avisa "verificador não registrado". O histórico fica só no aparelho, atrás do desbloqueio.

**Ponto:** objetivos 1 e 3.
- **Minha resposta:** objetivo 1 era reduzir a fraude de identidade. Objetivo 3 era chegar a aparelhos de todos os preços.
- **Por que coloquei:** o liveness e a assinatura presa ao aparelho existem para isso, e o aparelho simples é o público.
- **Importância para o produto:** os dois medem se a segurança chega a todos.
- **Resposta dos demais:** Caio descarta "reduzir fraude" porque é efeito do objetivo 1 dele. Marina e Helena trazem objetivos sobre menos dado sensível no verificador.
- **Minha posição:** cedo. É forma, não inegociável.
- **Proposta que eu assinaria:** objetivo 1 vira "prova assinada no aparelho", e a fraude fica como consequência. O objetivo 2 passa a ser menos dado sensível, como Marina e Helena. O 3 mantém "celular simples" e acolhe a inclusão do Caio.

### Pontos de acordo

- Nome de trabalho e categoria: carteira de identidade digital no celular, controlada pelo titular.
- Não é documento oficial, nem substituto da CIN, nem base central de biometria, nem validação facial remota.
- Foto e biometria nunca saem do aparelho. O verificador não consulta o emissor a cada uso.
- O rosto só é comparado no vínculo inicial e nas renovações. Recuperação refaz o vínculo, e não passa por SMS ou e-mail.
- Sem biometria forte, vale o bloqueio de tela. A chave não é copiada.
- Prova de conhecimento zero (ZKP) fica em "ainda não": o hardware só assina com ECDSA P-256 [6].
- Padrões abertos de formato e de apresentação [18].

## Posição e convergência

- **Cedo:** presencial para depois, a redação dos objetivos, a acessibilidade como categoria e o histórico no aparelho.
- **Cedo em parte:** credencial em lote (só depois de teste) e "mostra quem pede" (só com verificador registrado).
- **Não cedo:** chave no hardware sem cópia, nenhum caminho alternativo mais fraco (fallback e vínculo) e aparelho simples sem baixar a chave.
- **Mudou da versão atual:** presencial em "ainda não", novos itens em "faz", objetivos reescritos e trade-offs com nove categorias (acessibilidade nova, desempenho dentro de compatibilidade).
- Não pesquisei nada novo nesta rodada e não abri as fontes de Caio e Helena. Os pontos que dependem delas ficaram marcados como opinião.

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho [1])

| É | Não é | Faz | Não faz |
|---|---|---|---|
| **Natureza:** carteira de identidade digital no celular [1]; app nativo para Android e iOS; controlada pelo titular [2] | **Natureza:** documento oficial do governo, como a CIN [1]; serviço de validação facial remota [1]; base central de biometria [2] | **Guarda e mostra:** guarda credenciais assinadas por emissores da ICP-Brasil [2]; mostra o que o serviço pede, separado em obrigatório e opcional [2] | **Biometria:** envia foto, rosto ou modelo biométrico para fora do aparelho [2]; compara o rosto a cada uso [2] |
| **Segurança:** presa ao hardware seguro do aparelho (TEE ou StrongBox no Android, Secure Enclave no iPhone) [3][4]; resistente a ataque conhecido de app móvel, testada pelo OWASP MASVS [11] | **Segurança:** cópia de chave sincronizada na nuvem, como uma passkey comum [12]; "segurança de slide", sem teste contra root, hooking e injeção [11] | **Destrava e assina:** destrava a chave com biometria forte (Class 3) ou, no celular sem ela, com bloqueio de tela de força mínima [1][3]; assina cada apresentação com a chave do aparelho [3] | **Fallback:** aceita senha da conta, SMS ou e-mail como atalho que pule a biometria ou o bloqueio de tela (hipótese da minha área, a partir de achados de pentest) |
| **Alcance:** compatível com celular simples [1][13] | **Alcance:** app só para celular de ponta [13] | **Entrega:** entrega só o dado ou a prova necessária (como "maior de 18") [2]; apresenta a distância [1]; pede credenciais em lote, uma por verificador, se o teste em aparelho simples mostrar que cabe (hipótese) [18] | **Chave:** copia a chave para outro aparelho ou para a nuvem [2][12] |
| **Padrões:** baseada em padrões abertos de formato e de apresentação (SD-JWT VC ou mdoc) [1][18] | | **Protege o app:** confere a integridade do aparelho e do app como um sinal, e não como bloqueio total [7][11]; no vínculo inicial, detecta câmera virtual e vídeo injetado, no app ou no PSBio [5][10] | **Verificador:** consulta o emissor a cada uso [1] |
| | | **Para o titular:** mostra quem pede, se o verificador estiver registrado, e avisa quando não estiver [16]; guarda o histórico de com quem compartilhou só no aparelho, atrás do desbloqueio (hipótese de proteção contra golpe) [17] | **Ainda não faz:** apresentação presencial sem internet (QR e BLE) [8]; prova de conhecimento zero desvinculável, porque o hardware só assina com ECDSA P-256 [6] |
| | | **Manutenção:** exige refazer o vínculo inicial na troca ou perda do aparelho [2] | |

### Objetivos

1. Entregar a bancos e plataformas uma prova de identidade e de idade assinada no aparelho, sem que eles precisem guardar foto do documento e selfie. Assim, o cadastro e o acesso deixam de depender de um rosto enviado, alvo de deepfake e de injeção [1][5]. Se essa prova atende à Res. CMN 4.753 [14] e ao ECA Digital [15] é ponto a confirmar pelo negócio.
2. Fazer o verificador receber e guardar menos dado sensível, e nenhuma biometria sair do aparelho [1][2].
3. Chegar ao público em aparelhos de todos os preços, inclusive no celular sem biometria Class 3, sem baixar o nível de proteção da chave [1][3][13].

### Trade-offs

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança (chave no hardware, anti-fraude no vínculo, proteção do app) [3][5][11] | 9 |
| Acessibilidade e inclusão | 8 |
| Privacidade (só o necessário sai do aparelho) [2] | 7 |
| Compatibilidade e desempenho em aparelhos simples [13] | 6 |
| Usabilidade | 5 |
| Interoperabilidade (padrões abertos) [18] | 4 |
| Facilidade de recuperação após perder o aparelho [9] | 3 |
| Funcionamento offline na apresentação presencial [8] | 2 |
| Escalabilidade do lado do servidor | 1 |

**Por que essa ordem**

- **Segurança em primeiro:** uma carteira que se deixa clonar dá a um fraudador uma prova "verdadeira". A engenharia social se trata no "faz" (quem pede, histórico), e não baixando a chave [17].
- **Acessibilidade e privacidade logo depois:** o mínimo de privacidade já vem dos "não faz". Acessibilidade é obrigação legal e fica com a UX para a ordem fina. Conformidade legal fica fora do voto, como restrição, porque é fora da minha área.
- **Compatibilidade acima de usabilidade:** se não roda no celular do público, a melhor tela não adianta [13]. Mas fica abaixo da segurança: no aparelho sem Class 3, aceito o bloqueio de tela, e não aceito abrir mão da chave no hardware [3].
- **Recuperação perde para segurança:** prefiro refazer o vínculo a deixar a chave sair [9]. Hipótese para a UX confirmar: essa é a troca que mais pesa para o usuário.
- **Offline e escalabilidade por último:** o presencial fica para uma segunda versão [8], e a escalabilidade do servidor está fora da minha área.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Categoria, celular simples, bloqueio de tela, prova assinada, sem consulta ao emissor a cada uso | Objetivo central, Inegociáveis, Versão remontada |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`), conforme citada nas versões | 2026 | Decisão da equipe | Titular decide; foto e biometria nunca saem; recuperação refaz o vínculo | Versão remontada |
| 3 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Só a Class 3 libera chaves do Keystore | Inegociáveis 1 e 3, Versão remontada |
| 4 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves | Inegociável 1, Versão remontada |
| 5 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Inegociável 2, Pontos em disputa, Versão remontada |
| 6 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros só aceitam ECDSA P-256 | Elogios, Pontos de acordo, Versão remontada |
| 7 | [Android Developers, Integrity verdicts](https://developer.android.com/google/play/integrity/verdicts) | 2025-2026 | Pesquisa nova (da minha versão 1) | O veredito é um sinal entre outros. Documento do fornecedor | Pontos em disputa, Versão remontada |
| 8 | [Google, In-person Acceptance of Digital Credentials (Offline)](https://developers.google.com/wallet/identity/verify/accepting-ids-from-wallet-offline) e [NIST, Verifiable digital credential presentment](https://www.nist.gov/blogs/cybersecurity-insights/verifiable-digital-credential-presentment) | 2025 | Pesquisa nova e pesquisa prévia | Presencial pela ISO 18013-5, por QR ou NFC e BLE, sem internet | Críticas, Pontos em disputa, Versão remontada |
| 9 | [IT Wallet, Backup and Restore](https://italia.github.io/eid-wallet-it-docs/v0.9.3/en/backup-restore.html) | 2024 | Pesquisa nova (da minha versão 1) | A carteira italiana prevê backup cifrado, ao contrário da nossa descrição | Inegociável 1, Versão remontada |
| 10 | [Biometric Update 2025b, Bhutan NDI](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2025 | Pesquisa prévia | O liveness entrou depois do lançamento | Inegociável 2, Versão remontada |
| 11 | [OWASP MASVS](https://github.com/OWASP/owasp-masvs/releases) | 2023-2026 | Pesquisa prévia | Requisitos e testes de segurança do app móvel | Versão remontada |
| 12 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Pesquisa prévia | Flags que distinguem passkey sincronizada de presa ao aparelho | Inegociável 1, Versão remontada |
| 13 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidades digitais acompanham a escolaridade e o aparelho | Inegociável 3, Versão remontada |
| 14 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | Banco precisa verificar a identidade e responde pela abertura | Elogios, Versão remontada |
| 15 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2025-2026 | Pesquisa prévia | ECA Digital exige prova de idade confiável | Versão remontada |
| 16 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng), conforme a versão da Marina | 2024-2025 | Pesquisa prévia | Verificador se registra e informa o uso pretendido. Não abri o texto | Críticas, Pontos em disputa, Versão remontada |
| 17 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Elogios, Pontos em disputa, Versão remontada |
| 18 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html), conforme a versão da Helena | 2025 | Pesquisa prévia | Formatos e protocolo comuns; emissão em lote quando o emissor a oferece. Não conferi o trecho do lote | Pontos de acordo, Versão remontada |

Nada de pesquisa nova nesta rodada. Não abri as fontes citadas só por Caio e Helena, e por isso as críticas que dependem delas estão marcadas como opinião da minha área.
