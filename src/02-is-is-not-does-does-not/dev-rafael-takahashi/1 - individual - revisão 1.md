# Atividade 2: O produto é, não é, faz e não faz (Rafael Takahashi Moura, Desenvolvedor Mobile)

## É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho [1])

| É | Não é | Faz | Não faz |
|---|---|---|---|
| **Natureza:** carteira de identidade digital no celular [1]; app nativo para Android e iOS; controlada pelo titular [2] | **Natureza:** documento oficial do governo, como a CIN [1]; serviço de validação facial remota [1]; base central de biometria [2] | **Guarda e mostra:** guarda credenciais assinadas por emissores da ICP-Brasil [2]; mostra o que o serviço pede, separado em obrigatório e opcional [2] | **Biometria:** envia foto, rosto ou modelo biométrico para fora do aparelho [2]; compara o rosto a cada uso [2] |
| **Segurança:** presa ao hardware seguro do aparelho (TEE ou StrongBox no Android, Secure Enclave no iPhone) [3][4]; resistente a ataque conhecido de app móvel, testada pelo OWASP MASVS [11] | **Segurança:** cópia de chave sincronizada na nuvem, como uma passkey comum [12]; "segurança de slide", sem teste contra root, hooking e injeção [11] | **Destrava e assina:** destrava a chave com biometria forte (Class 3) ou, no celular sem ela, com bloqueio de tela de força mínima [1][3]; assina cada apresentação com a chave do aparelho [3] | **Fallback:** aceita senha da conta, SMS ou e-mail como atalho que pule a biometria ou o bloqueio de tela (hipótese da minha área, a partir de achados de pentest) |
| **Alcance:** compatível com celular simples [1][13] | **Alcance:** app só para celular de ponta [13] | **Entrega:** entrega só o dado ou a prova necessária (como "maior de 18") [2]; apresenta presencialmente (QR e BLE), sem internet no momento [8], e também a distância [1] | **Chave:** copia a chave para outro aparelho ou para a nuvem [2][12] |
| **Padrões:** baseada em padrões abertos de formato e de apresentação (SD-JWT VC ou mdoc) [1] | | **Protege o app:** confere a integridade do aparelho e do app antes de liberar credencial [7][11]; no vínculo inicial, detecta câmera virtual e vídeo injetado [5][10] | **Verificador:** consulta o emissor a cada uso [1] |
| | | **Manutenção:** exige refazer o vínculo inicial na troca ou perda do aparelho [2] | **Ainda não faz:** prova de conhecimento zero desvinculável, porque o hardware só assina com ECDSA P-256 [6] |

### Anotações para a discussão

- **Por que "presa ao hardware" vai em "é" e "copia a chave" vai em "não faz":** se a chave puder sair do aparelho, quem a copia não precisa da biometria do titular, e a biometria vira enfeite. O custo é que perder o celular obriga a refazer o vínculo inicial [2].
- **Divergência que registro:** a carteira italiana prevê um backup cifrado das credenciais com uma frase do usuário [9]. Não pus isso em "faz", porque a nossa descrição manda refazer o vínculo [2]. Fica como pergunta para o negócio e para a UX: o custo de recuperação cabe no público?
- **O caminho mais fraco é o fallback.** O PIN do aparelho é o substituto da biometria no celular sem Class 3 [3]. Se ele for fraco, ou se existir um "esqueci, mande SMS", o atacante usa esse caminho. Por isso o "não faz" do fallback.
- **Integridade do aparelho não é bala de prata.** O próprio Google diz que o veredito do Play Integrity deve ser um sinal entre outros, e que guardar o veredito em cache abre ataque por proxy [7]. Proponho usá-lo no vínculo e na apresentação, e não bloquear o app inteiro.
- **Liveness desde o primeiro dia.** O Butão só reforçou o liveness depois do lançamento [10]. No nosso caso, o vínculo inicial é o único momento com o rosto, então é ali que o ataque por injeção se concentra [5].
- **Hipótese (sem fonte):** parte dos celulares de entrada vendidos no Brasil não tem biometria Class 3 nem StrongBox. Proponho um teste curto num lote de aparelhos de até R$ 1.000 antes de fechar o requisito.
- **Fora da minha área:** se a carteira deve ou não guardar a CIN como credencial, e quem paga a verificação. Aponto só que, tecnicamente, a CIN entraria como mais uma credencial assinada.

## Objetivos

1. Reduzir a fraude de identidade no cadastro e no acesso, porque a cada uso circula uma assinatura presa ao aparelho, e não o rosto, que já é forjado com deepfake e injeção [1][5].
2. Entregar a bancos e plataformas uma prova de identidade e de idade assinada no aparelho, sem que eles precisem guardar foto do documento e selfie [1][3]. Se essa prova atende à Res. CMN 4.753 (regra do Banco Central para abrir conta) [14] e ao ECA Digital (lei de proteção de crianças online) [15] é ponto a confirmar pelo negócio.
3. Chegar ao público em aparelhos de todos os preços, presencialmente e sem internet ou a distância, inclusive no celular sem biometria Class 3 [1][3][8][13].

**Descartados ao reler:** "passar no MASVS" é requisito para chegar aos objetivos, e não objetivo do negócio. "Ser aceita por qualquer verificador por padrões abertos" vem da visão da equipe [1] e já está no "é"; para mim é meio, e não objetivo. "Oferecer prova de conhecimento zero" é um meio técnico, e hoje nem é viável no hardware [6].

## Trade-offs

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança (chave no hardware, anti-fraude no vínculo, proteção do app) [3][5][11] | 8 |
| Privacidade (só o necessário sai do aparelho) [2] | 7 |
| Compatibilidade com aparelhos simples [13] | 6 |
| Usabilidade | 5 |
| Interoperabilidade (padrões abertos) [1] | 4 |
| Facilidade de recuperação após perder o aparelho [9] | 3 |
| Funcionamento offline na apresentação presencial [8] | 2 |
| Escalabilidade do lado do servidor | 1 |

### Por que essa ordem

- **Segurança acima de tudo:** uma carteira de identidade que se deixa clonar é pior do que não ter carteira, porque dá a um fraudador uma prova "verdadeira". Privacidade vem logo depois, e as duas quase sempre andam juntas aqui.
- **Compatibilidade acima de usabilidade:** se não roda no celular que o público tem, a melhor tela não adianta [13]. Mas compatibilidade fica abaixo de segurança: no aparelho sem Class 3, aceito o bloqueio de tela com força mínima, e não aceito abrir mão da chave no hardware [3].
- **Recuperação perde para segurança:** prefiro refazer o vínculo a deixar a chave sair do aparelho. Hipótese a confirmar pela UX: esta deve ser a troca que mais pesa para o usuário, e por isso a deixo explícita [2][9].
- **Offline e escalabilidade por último:** o offline presencial já vem do padrão mdoc e custa pouco [8]. A escalabilidade do servidor está fora da minha área, e por isso ficou por último.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Categoria, padrões abertos, biometria Class 3 ou bloqueio de tela, entrega de prova assinada, sem consulta ao emissor a cada uso | Quadro, Objetivos, Trade-offs |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Titular decide o que libera; foto e biometria nunca saem; recuperação refaz o vínculo inicial | Quadro, Trade-offs |
| 3 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Classes de biometria; só a Class 3 libera chaves do Keystore | Quadro, Objetivos, Trade-offs |
| 4 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves no iPhone | Quadro |
| 5 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Quadro, Objetivos, Trade-offs |
| 6 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros só aceitam ECDSA P-256, o que limita provas desvinculáveis | Quadro, Objetivos |
| 7 | [Android Developers, Integrity verdicts](https://developer.android.com/google/play/integrity/verdicts) | 2025-2026 | Pesquisa nova | Veredito detecta root, hooking e emulador; deve ser um sinal entre outros, e o cache abre ataque por proxy. Documento do fornecedor | Quadro, anotações |
| 8 | [Google, In-person Acceptance of Digital Credentials (Offline)](https://developers.google.com/wallet/identity/verify/accepting-ids-from-wallet-offline) e [NIST, Verifiable digital credential presentment](https://www.nist.gov/blogs/cybersecurity-insights/verifiable-digital-credential-presentment) | 2025 | Pesquisa nova e pesquisa prévia | Apresentação presencial pela ISO 18013-5, iniciada por QR ou NFC e feita por BLE, sem internet | Quadro, Objetivos, Trade-offs |
| 9 | [IT Wallet, Backup and Restore](https://italia.github.io/eid-wallet-it-docs/v0.9.3/en/backup-restore.html) | 2024 | Pesquisa nova | A carteira italiana prevê backup cifrado com frase do usuário, ao contrário da nossa descrição | Anotações, Trade-offs |
| 10 | [Biometric Update 2025b, Bhutan NDI](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2025 | Pesquisa prévia | O liveness entrou depois do lançamento | Quadro, anotações |
| 11 | [OWASP MASVS](https://github.com/OWASP/owasp-masvs/releases) | 2023-2026 | Pesquisa prévia | Requisitos e testes de segurança do app móvel | Quadro, Trade-offs |
| 12 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Pesquisa prévia | Flags que distinguem passkey sincronizada de passkey presa ao aparelho | Quadro |
| 13 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidades digitais acompanham a escolaridade e o aparelho | Quadro, Objetivos, Trade-offs |
| 14 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | Banco precisa verificar a identidade na abertura de conta (encaixe a confirmar pelo negócio) | Objetivos |
| 15 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2025-2026 | Pesquisa prévia | ECA Digital exige prova de idade confiável; cita credenciais verificáveis (encaixe a confirmar pelo negócio) | Objetivos |

Busca sem resultado útil: procurei uma regra do ARF europeu que proíba ou permita backup em nuvem da chave presa ao aparelho e não achei texto que decida isso. Por isso, a recuperação ficou ancorada na nossa descrição [2] e no caso italiano [9].
