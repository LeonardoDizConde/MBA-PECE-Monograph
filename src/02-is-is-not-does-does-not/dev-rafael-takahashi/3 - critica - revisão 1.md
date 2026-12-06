# Atividade 2: crítica, defesa e negociação, rodada 2 (Rafael Takahashi Moura, Desenvolvedor Mobile)

Objetivo central usado (o mesmo da rodada 1): entregar uma carteira em que o serviço recebe uma prova assinada, e não o rosto, que funcione no celular que o público tem e resista a ataque (visão do produto [1] mais o objetivo da atividade).

Versões lidas: a `## Versão remontada` de cada registro da rodada 1 (a minha, de Marina, Caio e Helena).

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**
- "Obrigação legal é restrição, fora do ranking" resolve o que eu tinha errado: pus acessibilidade como categoria, e ela é piso. [12 dela]
- Cada objetivo agora diz quem ganha e como se mede. Isso me dá o alvo do que testar no aparelho (conversão, fraude cadastral, campos recebidos).
- O primeiro caso ser abertura de conta on-line deixa claro por que o presencial pode esperar. O ponto de partida é um canal só.

**Críticas**
- "Segurança contra fraude, inclusive a que chega pela pessoa" é boa, mas o quadro continua sem o ataque ao vínculo inicial (câmera virtual, vídeo injetado). Para o banco, é o ponto de entrada da fraude. [5][10]
- "Compatibilidade com celular simples" em 4, abaixo de privacidade e de "entrega rápida", é voto dela, mas o "(ainda não)" e os "(nunca)" não dizem o que acontece no aparelho sem Class 3. Sem essa linha, a compatibilidade vira só desejo. [3][13]
- O número "cerca de 60% das tentativas de fraude em bancos" vem de um release da Serasa que eu não abri. Não ponho peso nele no meu argumento.

### Caio Brandão (UX Researcher)

**Elogios**
- Inclusão como condição de lançamento, e não etapa futura. Para mim é a mesma regra do "celular de R$ 800": se não roda para quem precisa, não está pronto. [13]
- "Resultado claro, válido ou inválido, para o verificador leigo" tem custo baixo no aparelho e peso alto na confiança. Entra no meu "faz".
- Os testes de cinco pessoas (CRAS, "perdi o celular") são o tipo de protótipo curto que eu pediria antes de decidir.

**Críticas**
- "Não deixa ninguém além do serviço saber onde a pessoa usou a carteira" promete mais do que o aparelho cumpre. O mecanismo (mdoc, SD-JWT) não impede o cruzamento entre emissor e verificadores. Helena aponta o mesmo [6 e 18 dela], e eu não abri essas fontes (opinião da minha área).
- O histórico de compartilhamento "só no aparelho" precisa ficar atrás do desbloqueio, senão quem pega o celular desbloqueado vê com quem a pessoa se relaciona. Ele fica fora do backup e da nuvem. (opinião da minha área)
- "Recuperação refaz o vínculo" é a troca que mais pesa para o titular, e a versão dele só registra como hipótese. Falta dizer qual é o caminho de ajuda: isso é dele e de Marina, e eu aponto o que o aparelho permite.

### Helena Vasconcelos (Arquiteta)

**Elogios**
- Achou uma falha minha: conferir a integridade pelo Play Integrity **a cada apresentação** põe o Google no caminho de cada uso. Conferi a página citada: ela diz que o token "must be decrypted on Google's servers" [19].
- Separar "(nunca)" de "(ainda não)" e escrever quem não rastreia (emissor, servidor da carteira) deixa a promessa testável.
- "Chama terceiro a cada apresentação" em "nunca" é um critério que dá para verificar no código.

**Críticas**
- "Só aceita pedido de verificador identificado" fica sem dizer como o app confere a identidade (pedido assinado? lista de verificadores registrados?). Sem isso, o app não tem o que checar, e o item vira promessa. (opinião da minha área)
- "Emite credenciais em lote, uma por verificador" está em "faz" sem teste em aparelho simples. Concordo com Marina: fica em "ainda não" até medir.
- O quadro não diz onde fica a captura do rosto (app ou PSBio) nem quem protege o vínculo inicial contra injeção. É a mesma lacuna da Marina e do Caio.

## Resposta às críticas recebidas

- **Aceito, Helena:** integridade por apresentação põe um terceiro no caminho. Muda o meu "faz" (ver ponto 2). Limite: a página que abri não diz se cada pedido de token chega ao Google. Por isso a checagem local na apresentação precisa de protótipo antes de virar promessa.
- **Aceito, Helena e Marina:** presencial é decisão de escopo da PO, e não é inegociável meu. Vai para "ainda não". Custo "baixo" do presencial era estimativa minha, não da fonte [8], como Marina notou.
- **Aceito, Marina:** o objetivo 3 da minha versão descrevia alcance técnico, não resultado de negócio. Assino os três objetivos dela.
- **Aceito, Marina e Helena:** lote por verificador sem dono do custo. Volta para "ainda não".
- **Aceito, Caio:** acessibilidade faltava na minha versão. Entra como restrição fora do ranking, junto com a lei. Também aceito "resultado claro para o verificador" no "faz".
- **Aceito em parte, Caio:** "quem ajuda a refazer o vínculo" é lacuna real, mas a resposta é de UX e PO. Não invento o caminho: marco como pergunta.
- **Rejeito, Caio (da rodada 1):** segurança abaixo da usabilidade. Ele já cedeu (6, logo abaixo da inclusão), e a ordem fina fica para a equalização.
- **Rejeito, Helena:** compatibilidade em 3, abaixo de interoperabilidade. É voto. Mantenho o meu, porque no meu perfil o aparelho do público pesa. Não é inegociável: a ordem única sai da equalização.

## Defesa e negociação

### Inegociáveis

Os três da rodada 1 **permanecem**. Nenhuma fonte nova nem argumento dos colegas mostrou que algum não se sustenta. A crítica de Helena não os toca: ela tira o terceiro do caminho da apresentação, e o inegociável 2 só pede que o vínculo inicial resista à injeção.

1. **Chave presa ao hardware, sem cópia para a nuvem ou para outro aparelho.**
   - **Por que:** quem copia a chave não precisa da biometria do titular. O FIDO distingue passkey sincronizada de presa ao aparelho por isso [12]. O hardware seguro é o do Android [3] e o do iPhone [4].
   - **Importância para o produto:** sem isso a carteira dá a um fraudador uma prova "verdadeira". O custo é refazer o vínculo ao perder o celular [9].
2. **Nenhum caminho alternativo mais fraco que o principal.** Vale para o fallback (SMS, e-mail, PIN fraco) e para o vínculo inicial, que precisa resistir a câmera virtual e vídeo injetado.
   - **Por que:** o atacante procura o caminho mais fraco. A injeção de imagem no canal de captura é um ataque catalogado [5], e o Butão só reforçou o liveness depois do lançamento [10]. O fallback fraco vem do que vi em pentest (opinião da minha área).
   - **Importância para o produto:** o vínculo inicial é o único momento com o rosto. Se ele for forjado, a ICP-Brasil assina uma identidade falsa.
3. **Funcionar em aparelho simples sem baixar o nível da chave.** Sem biometria forte, vale o bloqueio de tela de força mínima. A chave continua no hardware.
   - **Por que:** a visão inclui "celular simples" [1], e as habilidades digitais acompanham o aparelho [13]. Só a biometria Class 3 libera chaves do Keystore [3].
   - **Importância para o produto:** um app que só roda em celular de ponta exclui parte do público e deixa de cumprir a visão.

### Pontos em disputa

**Ponto 1: ordem dos trade-offs e o que fica fora do ranking**
- **Minha resposta:** segurança 9, acessibilidade 8, privacidade 7, compatibilidade e desempenho 6, usabilidade 5 (rodada 1).
- **Por que coloquei:** a carteira só vale se a prova não puder ser clonada. A compatibilidade fica abaixo, pois no aparelho sem Class 3 aceito o bloqueio de tela, mas não abro mão da chave no hardware.
- **Importância para o produto:** uma ordem errada pode levar a trocar a chave no hardware por conforto.
- **Resposta dos demais:** Marina: segurança no topo, lei e acessibilidade fora do ranking. Helena: igual, e põe o mínimo de privacidade também fora. Caio: acessibilidade como condição de lançamento, segurança em 6 por ênfase, e cede.
- **Minha posição:** cedo em parte. Acessibilidade, lei e o mínimo de privacidade saem do ranking. Não cedo segurança abaixo de usabilidade: toca os inegociáveis 1 e 2. A ordem fina entre as outras categorias é preferência.
- **Proposta que eu assinaria:** a tabela de Marina e Helena, com segurança em primeiro. Abaixo dela, as restrições: lei (LGPD, ECA Digital, Res. CMN 4.753), acessibilidade (LBI) e o mínimo de privacidade. Compatibilidade com celular simples fica na tabela, porque ela troca com outras coisas.

**Ponto 2: proteção do vínculo inicial e do app (integridade do aparelho)**
- **Minha resposta:** "faz" detecta câmera virtual e vídeo injetado no vínculo, e confere a integridade como um sinal, no vínculo, na renovação e na apresentação.
- **Por que coloquei:** é onde o ataque por deepfake se concentra [5], e o veredito de integridade é um sinal entre outros [7].
- **Importância para o produto:** protege a única captura do rosto e o selo da ICP-Brasil.
- **Resposta dos demais:** Helena: checagem com o servidor do fornecedor só no vínculo e na renovação, sem terceiro na apresentação. Marina e Caio não tratam do ataque.
- **Minha posição:** cedo em parte. Aceito a restrição de Helena para a apresentação. Não cedo a proteção do vínculo (inegociável 2).
- **Proposta que eu assinaria:** no vínculo e na renovação, o app detecta injeção e confere a integridade com o fornecedor. Na apresentação, só checagem local, sem chamar terceiro. Se a captura for do PSBio, a proteção vira exigência a ele. Protótipo: medir quanto a checagem local reduz de fraude. Pergunta aberta para Helena: a captura do rosto é no app ou no PSBio?

**Ponto 3: apresentação presencial sem internet**
- **Minha resposta:** "faz" na rodada 1, e já passei para "ainda não" na versão remontada.
- **Por que coloquei:** o padrão mdoc já traz o presencial e reaproveita a mesma chave.
- **Importância para o produto:** alcança o verificador sem rede.
- **Resposta dos demais:** Marina e Helena: "ainda não". Helena pede ISO 18013-5 quando entrar. Caio: o verificador leigo precisa de resultado claro quando entrar.
- **Minha posição:** cedo. É prazo, e não inegociável.
- **Proposta que eu assinaria:** "(ainda não) apresentação presencial sem internet, pela ISO 18013-5 [8]". O formato escolhido não pode fechar essa porta.

**Ponto 4: credencial em lote, uma por verificador**
- **Minha resposta:** "faz" condicionado a teste (rodada 1).
- **Por que coloquei:** ajuda a dificultar o rastreio entre verificadores.
- **Importância para o produto:** privacidade real, mas com custo de espaço e de emissões em aparelho simples (hipótese minha, sem fonte).
- **Resposta dos demais:** Helena: "faz", com custo a medir. Marina: "ainda não", sem estimativa de custo nem dono. Caio pede que seja medido em aparelho simples.
- **Minha posição:** cedo. Sem teste e sem dono do custo, não prometo.
- **Proposta que eu assinaria:** "(ainda não) credencial em lote". O que a faria entrar: protótipo em lote de aparelhos de até R$ 1.000 (espaço e tempo de emissão) e a PO dizer quem paga a emissão.

**Ponto 5: quem pede e histórico**
- **Minha resposta:** "mostra quem pede" se o verificador estiver registrado, e avisa quando não estiver. Histórico só no aparelho, atrás do desbloqueio.
- **Por que coloquei:** o nome na tela só vale se o verificador for autenticado [16], e o histórico é dado sensível.
- **Importância para o produto:** corta o golpe de engenharia social, que é dor real [17].
- **Resposta dos demais:** Helena: só aceita pedido de verificador identificado, histórico só no aparelho, e "nunca" guardar registro de uso fora dele. Caio: mostra quem pede e o histórico, só no aparelho. Marina: lista o histórico e "nunca usa dado para outra finalidade".
- **Minha posição:** cedo. A regra de Helena é mais forte que a minha, e no MVP os verificadores são bancos e plataformas (Marina), então não há pequeno comerciante sem registro para o caso. Não toca inegociável.
- **Proposta que eu assinaria:** o app só entrega dado a pedido assinado por verificador identificado, e mostra quem pede. Histórico só no aparelho, atrás do desbloqueio e fora de backup. "(nunca) guarda registro de uso fora do aparelho". Pergunta para Marina e Helena: o registro de verificadores cobre o pequeno comércio no futuro?

**Ponto 6: objetivos**
- **Minha resposta:** prova assinada no aparelho; menos dado sensível no verificador; chegar a aparelhos de todos os preços.
- **Por que coloquei:** o liveness e a assinatura presa ao aparelho existem para isso.
- **Importância para o produto:** mede se a segurança chega a todos.
- **Resposta dos demais:** Marina: banco com medida, plataformas com medida e menos dado com controle do titular. Helena: os três de Marina, sem métrica. Caio: confiança do serviço, controle do titular e inclusão.
- **Minha posição:** cedo. Objetivo de negócio é da PO, e a inclusão fica como restrição.
- **Proposta que eu assinaria:** os três de Marina, com medida. "Funcionar em celular simples" fica como restrição e como parte da compatibilidade (inegociável 3), com um teste de lançamento no aparelho de entrada.

**Ponto 7: resultado claro para o verificador (Caio)**
- **Minha resposta:** não tinha.
- **Por que coloquei:** não coloquei. A tela do verificador é parte do produto que eu não tinha olhado.
- **Importância para o produto:** sem confiança do verificador, ele volta a pedir documento e selfie.
- **Resposta dos demais:** Caio propõe. Marina e Helena não tratam.
- **Minha posição:** cedo. Do lado do aparelho é barato: a conferência da assinatura devolve válido ou inválido.
- **Proposta que eu assinaria:** "faz: dá ao verificador um resultado claro de válido ou inválido". O desempenho dessa conferência entra no teste de aparelho simples.

### Pontos de acordo

- Carteira de identidade digital no celular, controlada pelo titular, ancorada na ICP-Brasil e em padrões abertos [18].
- Não é documento oficial nem substituto da CIN, nem base central de biometria, nem validação facial remota, nem assinador de documentos.
- Foto e biometria nunca saem do aparelho. O emissor não é consultado a cada uso, e não há registro de uso fora do aparelho.
- Chave presa ao hardware, sem cópia. Recuperação refaz o vínculo inicial, sem SMS ou e-mail.
- Sem biometria forte, vale o bloqueio de tela de força mínima.
- ZKP e desvinculação forte em "ainda não": o hardware só assina com ECDSA P-256 [6].
- Presencial em "ainda não", sem fechar a porta, pela ISO 18013-5.
- Lei, acessibilidade e o mínimo de privacidade como restrições, fora do ranking.
- Segurança em primeiro lugar entre as trocas.

## Posição e convergência

- **Cedo:** presencial, lote, objetivos (os de Marina), integridade na apresentação, "quem pede" mais forte (só verificador identificado), resultado claro para o verificador e acessibilidade fora do ranking.
- **Não cedo:** chave no hardware sem cópia; nenhum caminho alternativo mais fraco (fallback e vínculo); aparelho simples sem baixar a chave.
- **Mudou da versão atual:** lote para "ainda não"; integridade só local na apresentação; "só aceita verificador identificado"; novo "faz" de resultado claro; objetivos reescritos; acessibilidade, lei e mínimo de privacidade fora do ranking, com oito categorias.
- **Perguntas abertas:** a captura do rosto é no app ou no PSBio (Helena); quem ajuda a refazer o vínculo (Caio e Marina); se a checagem local sem terceiro basta (protótipo, meu).

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho [1])

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| É | Não é | Faz | Não faz |
|---|---|---|---|
| **Natureza:** carteira de identidade digital no celular [1]; app nativo para Android e iOS; controlada pelo titular [2] | **Natureza:** documento oficial do governo, como a CIN [1]; serviço de validação facial remota [1]; base central de biometria [2]; assinador de documentos | **Guarda e mostra:** guarda credenciais assinadas por emissores da ICP-Brasil [2]; mostra o que o serviço pede, separado em obrigatório e opcional [2]; mostra quem pede e só aceita pedido assinado por verificador identificado [16] | **(nunca) Biometria:** envia foto, rosto ou modelo biométrico para fora do aparelho [2]; compara o rosto a cada uso [2] |
| **Segurança:** presa ao hardware seguro do aparelho (TEE ou StrongBox no Android, Secure Enclave no iPhone) [3][4]; resistente a ataque conhecido de app móvel, testada pelo OWASP MASVS [11] | **Segurança:** cópia de chave sincronizada na nuvem, como uma passkey comum [12]; "segurança de slide", sem teste contra root, hooking e injeção [11] | **Destrava e assina:** destrava a chave com biometria forte (Class 3) ou, no celular sem ela, com bloqueio de tela de força mínima [1][3]; assina cada apresentação com a chave do aparelho [3] | **(nunca) Fallback:** aceita senha da conta, SMS ou e-mail como atalho que pule a biometria ou o bloqueio de tela (hipótese da minha área, a partir de achados de pentest) |
| **Alcance:** compatível com celular simples [1][13] | **Alcance:** app só para celular de ponta [13] | **Entrega:** entrega só o dado ou a prova necessária (como "maior de 18") [2]; dá ao verificador um resultado claro de válido ou inválido | **(nunca) Chave:** copia a chave para outro aparelho ou para a nuvem [2][12] |
| **Padrões:** baseada em padrões abertos de formato e de apresentação (SD-JWT VC ou mdoc) [1][18] | | **Protege o app:** no vínculo inicial e na renovação, detecta câmera virtual e vídeo injetado (no app ou no PSBio) e confere a integridade do aparelho como um sinal, e não como bloqueio total [5][7][10][11]; na apresentação, só checagem local, sem chamar terceiro [19] | **(nunca) Rastro:** guarda registro de uso fora do aparelho; consulta o emissor ou chama terceiro a cada uso [1][19] |
| | | **Para o titular:** guarda o histórico de com quem compartilhou só no aparelho, atrás do desbloqueio e fora de backup (hipótese de proteção contra golpe) [17] | **(ainda não) Presencial:** apresentação presencial sem internet; quando entrar, pela ISO 18013-5 [8] |
| | | **Manutenção:** exige refazer o vínculo inicial na troca ou perda do aparelho [2] | **(ainda não) Privacidade forte:** prova de conhecimento zero e desvinculação forte, porque o hardware só assina com ECDSA P-256 [6]; credencial em lote, uma por verificador, até haver teste em aparelho simples e dono do custo [18] |

### Objetivos

1. Dar ao banco uma prova de identidade assinada no aparelho, pensada para atender à Res. CMN 4.753 [14], a confirmar pelo negócio, sem que ele guarde documento e selfie e com menos fraude no cadastro [1][5]. Medida: conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual.
2. Dar às plataformas uma prova de idade pensada para atender ao ECA Digital [15], a confirmar pelo negócio, sem expor a identidade do usuário. Medida: número de plataformas integradas no primeiro ano, sem integração carteira a carteira.
3. Fazer o verificador receber e guardar menos dado sensível, com o titular escolhendo o que entrega [1][2]. Medida: campos recebidos por verificação, comparados ao cadastro atual.

### Trade-offs

**Restrições, fora do ranking:** lei (LGPD, ECA Digital, Res. CMN 4.753) [14][15]; acessibilidade (LBI, WCAG); mínimo de privacidade (biometria não sai do aparelho, emissor não é consultado no uso, sem registro de uso fora do aparelho) [2].

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança (chave no hardware, anti-fraude no vínculo, proteção do app) [3][5][11] | 8 |
| Compatibilidade e desempenho em aparelhos simples [13] | 7 |
| Privacidade além do mínimo (minimização e não correlação entre verificadores) [2] | 6 |
| Usabilidade | 5 |
| Interoperabilidade por padrões abertos [18] | 4 |
| Facilidade de recuperação após perder o aparelho [9] | 3 |
| Funcionamento offline na apresentação presencial [8] | 2 |
| Escalabilidade do lado do servidor | 1 |

**Por que essa ordem**

- **Segurança em primeiro:** uma carteira que se deixa clonar dá a um fraudador uma prova "verdadeira". A engenharia social se trata no "faz" (quem pede, histórico), e não baixando a chave [17].
- **Compatibilidade acima de usabilidade:** se não roda no celular do público, a melhor tela não adianta [13]. Fica abaixo da segurança: no aparelho sem Class 3, aceito o bloqueio de tela, e não aceito abrir mão da chave no hardware [3].
- **Privacidade além do mínimo:** o mínimo já é restrição. O que vem além, como o lote, depende de teste em aparelho simples.
- **Recuperação perde para segurança:** prefiro refazer o vínculo a deixar a chave sair [9]. Hipótese para a UX confirmar: essa é a troca que mais pesa para o usuário.
- **Offline e escalabilidade por último:** o presencial fica para uma segunda versão [8], e a escalabilidade do servidor está fora da minha área.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Categoria, celular simples, bloqueio de tela, prova assinada, sem consulta ao emissor a cada uso | Objetivo central, Versão remontada |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`), conforme citada nas versões | 2026 | Decisão da equipe | Titular decide; foto e biometria nunca saem; recuperação refaz o vínculo | Versão remontada |
| 3 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Só a Class 3 libera chaves do Keystore | Inegociáveis 1 e 3, Versão remontada |
| 4 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves | Inegociável 1, Versão remontada |
| 5 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Inegociável 2, Ponto 2, Versão remontada |
| 6 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros só aceitam ECDSA P-256 | Pontos de acordo, Versão remontada |
| 7 | [Android Developers, Integrity verdicts](https://developer.android.com/google/play/integrity/verdicts) | 2025-2026 | Pesquisa nova (da minha versão 1) | O veredito é um sinal entre outros. Documento do fornecedor | Ponto 2, Versão remontada |
| 8 | [Google, In-person Acceptance of Digital Credentials (Offline)](https://developers.google.com/wallet/identity/verify/accepting-ids-from-wallet-offline) e [NIST, Verifiable digital credential presentment](https://www.nist.gov/blogs/cybersecurity-insights/verifiable-digital-credential-presentment) | 2025 | Pesquisa nova e pesquisa prévia | Presencial pela ISO 18013-5, por QR ou NFC e BLE, sem internet. Fala do padrão, e não do custo | Ponto 3, Versão remontada |
| 9 | [IT Wallet, Backup and Restore](https://italia.github.io/eid-wallet-it-docs/v0.9.3/en/backup-restore.html) | 2024 | Pesquisa nova (da minha versão 1) | A carteira italiana prevê backup cifrado, ao contrário da nossa descrição | Inegociável 1, Versão remontada |
| 10 | [Biometric Update 2025b, Bhutan NDI](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2025 | Pesquisa prévia | O liveness entrou depois do lançamento | Inegociável 2, Versão remontada |
| 11 | [OWASP MASVS](https://github.com/OWASP/owasp-masvs/releases) | 2023-2026 | Pesquisa prévia | Requisitos e testes de segurança do app móvel | Versão remontada |
| 12 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Pesquisa prévia | Flags que distinguem passkey sincronizada de presa ao aparelho | Inegociável 1, Versão remontada |
| 13 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidades digitais acompanham a escolaridade e o aparelho | Inegociável 3, Versão remontada |
| 14 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | Banco precisa verificar a identidade e responde pela abertura. Uso como contexto do objetivo, sem afirmar conformidade: regulação é da área do negócio | Versão remontada |
| 15 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2025-2026 | Pesquisa prévia | ECA Digital exige prova de idade confiável. Não abri o texto. Uso como contexto do objetivo, sem afirmar conformidade: regulação é da área do negócio | Versão remontada |
| 16 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng), conforme as versões de Marina e Helena | 2024-2025 | Pesquisa prévia | Verificador se identifica e registra o uso pretendido. Não abri o texto | Ponto 5, Versão remontada |
| 17 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Ponto 5, Versão remontada |
| 18 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html), conforme a versão de Helena | 2025 | Pesquisa prévia | Formatos e protocolo comuns; emissão em lote quando o emissor a oferece. Não conferi o trecho do lote | Pontos de acordo, Ponto 4, Versão remontada |
| 19 | [Android Developers, Play Integrity: standard requests](https://developer.android.com/google/play/integrity/standard) | 2026 | Pesquisa nova (aberta nesta rodada) | "You must decrypt the integrity token on Google's servers." A página não diz se cada pedido de token chega ao Google, nem descreve verificação local | Elogios a Helena, Resposta às críticas, Ponto 2, Versão remontada |

Pesquisa nova nesta rodada: só a fonte 19, para conferir a crítica de Helena. Ela confirma que a decifragem do veredito é no Google, mas não responde se a checagem local na apresentação basta: isso fica para protótipo. Não abri as fontes que só Marina, Caio e Helena citam (Serasa, Freshfields, AEPD, RWC 2025), e os argumentos que dependem delas estão marcados como opinião da minha área.
