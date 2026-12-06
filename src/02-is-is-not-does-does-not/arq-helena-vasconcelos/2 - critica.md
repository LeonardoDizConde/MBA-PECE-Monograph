# Atividade 2: crítica, defesa e negociação, rodada 1 de 3 (Helena Vasconcelos Prado, Arquiteta de Soluções)

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Marca cada "não faz" como **(nunca)** ou **(ainda não)**, o que separa decisão permanente de adiamento. Resolve melhor do que a minha versão, que deixou isso só nas notas.
- Põe conformidade legal e acessibilidade **fora do ranking**, como restrição. Correto: uma obrigação legal não se troca por usabilidade [3][10][17].
- Admite que não promete prova de conhecimento zero (ZKP) e deixa a viabilidade com a arquitetura [6]. É a promessa que a criptografia escolhida consegue cumprir.

**Críticas**

- "Ferramenta de rastreamento do titular" em "não é" fica vaga. Sem dizer quem não rastreia (emissor, servidor da carteira, verificadores juntos), vira uma promessa que mdoc e SD-JWT não cumprem por inteiro [6][18].
- "Privacidade além do mínimo legal" no nível 4 só se sustenta se o "mínimo" incluir não avisar o emissor a cada uso e não guardar registro de uso fora do aparelho [5]. Isso precisa estar escrito, ou o nível baixo abre a porta para esse rastreio.
- A fonte [12] da sua versão (Migalhas) é texto de opinião e não confere o artigo da lei, como ela mesma registra. Não deve sustentar um "(nunca)" até o jurídico ler o texto.

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- "Mostra quem está pedindo os dados" e "não aceita pedido de terceiro fora do fluxo" fecham uma ameaça real. Na arquitetura, isso pede que o verificador seja identificado e o pedido venha assinado (opinião da minha área).
- "Deixa os opcionais desmarcados por padrão" é minimização de dados desde o desenho, o mesmo princípio da minha versão.
- Traz quem eu não vejo da minha área: celular simples, leitor de tela e baixo letramento [17].

**Críticas**

- "Não deixa ninguém além do serviço saber onde a pessoa usou a carteira" promete mais do que o mecanismo entrega. Com SD-JWT e mdoc, emissor e verificador que cruzam dados ainda podem rastrear o titular [6][18].
- "Histórico de com quem compartilhou" é bom, mas não diz onde fica. Se o histórico for para um servidor, ele vira exatamente o registro de rastreio que o produto não deve ter.
- Segurança no nível 4, abaixo de usabilidade, trata o golpe como problema só de tela. Mostrar o verificador autenticado e não aceitar pedido de terceiro **são** controles de segurança: a defesa contra o golpe que ele descreve passa pela segurança.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- "Não faz: consulta o emissor a cada uso" e "assina cada apresentação com a chave do aparelho" coincidem com o desenho de confiança que defendo [5][14].
- "Ainda não faz: ZKP desvinculável, porque o hardware só assina com ECDSA P-256" está correto e com fonte [7]. Ele usa o termo com precisão.
- Põe a chave presa ao hardware em "é" e a cópia para a nuvem em "não faz", e explica o custo na recuperação. É a decisão registrada com o motivo.

**Críticas**

- Conferir a integridade do aparelho **a cada apresentação** pelo Play Integrity põe o Google no caminho de cada uso: o token é decifrado nos servidores do Google [19]. O Google fica sabendo quando a carteira é usada, o que reabre a correlação que tiramos ao não consultar o emissor.
- "Apresenta presencialmente, sem internet" em "faz" decide escopo, que é da PO. A Marina pôs como "ainda não".
- Descarta "ser aceita por qualquer verificador" como meio. Aceito como objetivo (ver ponto 6), mas os padrões abertos não podem sair do "é": sem eles, cada verificador integra carteira por carteira [12][21].

## Defesa e negociação

### Inegociáveis

1. **O que é:** não correlação pelo desenho. O emissor não é consultado a cada uso (revogação por lista de status), e nenhum registro de onde a credencial foi usada fica fora do aparelho.
    - **Por que:** quem é consultado em cada uso consegue montar o histórico do titular. A lista de status tira o emissor do caminho [5]; o risco de rastreio entre emissor e verificador é a crítica central ao ARF europeu [18].
    - **Importância para o produto:** a diferença-chave da visão é entregar uma prova, e não o titular [1]. Um registro central de uso transformaria a carteira na base de rastreio que ela promete evitar.
2. **O que é:** nenhuma promessa de privacidade que o mecanismo escolhido não cumpra. Desvinculação forte e ZKP ficam como "ainda não", e "prova de idade" é divulgação seletiva de atributo assinado, e não ZKP.
    - **Por que:** mdoc e SD-JWT não bastam para desvinculação forte [6], e o elemento seguro do celular só assina com ECDSA P-256, o que limita ZKP [7].
    - **Importância para o produto:** o produto vende confiança a bancos e plataformas. Prometer o que a cripto não entrega vira risco perante a LGPD e o ECA Digital, onde a ANPD pede que o verificador não receba dados brutos [9].
3. **O que é:** a prova se confere por padrões abertos até a AC Raiz da ICP-Brasil, sem formato ou protocolo proprietário.
    - **Por que:** a presunção de veracidade vem da assinatura na ICP-Brasil [3]; o POTENTIAL só interoperou com padrões comuns aplicados com rigor [21], e o HAIP define esses formatos [4].
    - **Importância para o produto:** sem isso, o banco não aceita a prova como verificação de identidade [10] ou precisa integrar carteira por carteira [12]. Os dois casos matam a adoção.

### Pontos em disputa

**1. Assinatura de documentos**

- **Ponto:** a carteira assina documentos?
- **Minha resposta:** "não é assinador de documentos" [16].
- **Por que coloquei:** assinatura qualificada é outro uso do certificado ICP-Brasil, com outras regras [16]. Misturar os dois aumenta o escopo da conformidade.
- **Importância para o produto:** evita prometer valor jurídico de assinatura sem desenhar o fluxo que o garante.
- **Resposta dos demais:** Marina: "(ainda não) assina documentos". Caio e Rafael não tratam.
- **Minha posição:** cedo. É decisão de escopo, da PO, e "ainda não" não fere inegociável meu.
- **Proposta que eu assinaria:** "Não faz (ainda não): assina documentos [16]", com a nota de que exige um fluxo próprio de certificado de assinatura.

**2. Apresentação presencial sem internet**

- **Ponto:** a primeira versão apresenta a credencial presencialmente, sem internet?
- **Minha resposta:** offline no último nível dos trade-offs; "pode vir depois".
- **Por que coloquei:** abertura de conta e prova de idade são on-line; o uso presencial (mdoc, ISO 18013-5) pode entrar depois sem mudar a arquitetura [20].
- **Importância para o produto:** concentra o esforço no canal em que estão os dois casos de uso.
- **Resposta dos demais:** Rafael: "faz" (QR e BLE). Marina: "(ainda não)". Caio não trata.
- **Minha posição:** cedo à decisão da PO. Só peço que, quando entrar, use a ISO 18013-5, e não um QR próprio (inegociável 3).
- **Proposta que eu assinaria:** "Não faz (ainda não): apresentação presencial sem internet; quando entrar, pela ISO 18013-5 [20]".

**3. Promessa de não rastreio**

- **Ponto:** o que a carteira promete sobre quem sabe onde ela foi usada.
- **Minha resposta:** "não avisa o emissor a cada uso" [5] e "não garante, por ora, desvinculação forte" [6][18].
- **Por que coloquei:** é o que o mecanismo cumpre: o emissor sai do caminho, mas emissor e verificadores juntos ainda podem cruzar dados com mdoc e SD-JWT.
- **Importância para o produto:** uma promessa falsa de privacidade é pior do que nenhuma, porque o banco e o titular confiam nela.
- **Resposta dos demais:** Caio: "não deixa ninguém além do serviço saber onde a pessoa usou". Marina: "não é ferramenta de rastreamento" e "(ainda não) promete ZKP". Rafael: "(ainda não) ZKP desvinculável" [7].
- **Minha posição:** não cedo na promessa ampla (inegociáveis 1 e 2). Cedo na forma: aceito a frase "não é rastreador" se ela disser quem não rastreia.
- **Proposta que eu assinaria:** "Não é: rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada [5]" e "Não faz (ainda não): impede que emissor e serviços, juntos, rastreiem o titular [6][18]". A emissão em lote, uma credencial por verificador, reduz o cruzamento entre verificadores [4] (hipótese de custo a medir).

**4. Histórico de compartilhamentos**

- **Ponto:** onde fica o histórico que o Caio propõe.
- **Minha resposta:** não tinha o item.
- **Por que coloquei:** não o coloquei; a minha preocupação é onde ele mora.
- **Importância para o produto:** histórico no aparelho dá controle ao titular; histórico no servidor é registro de rastreio.
- **Resposta dos demais:** Caio: "mostra ao titular o histórico de com quem compartilhou e quando". Os demais não tratam.
- **Minha posição:** cedo em parte. Adoto o histórico, mas só no aparelho (inegociável 1).
- **Proposta que eu assinaria:** "Faz: mostra ao titular o histórico de compartilhamentos, guardado só no aparelho" e "Não faz (nunca): guarda registro de uso fora do aparelho".

**5. Integridade do aparelho a cada apresentação**

- **Ponto:** quando conferir a integridade do aparelho e do app.
- **Minha resposta:** não tinha o item.
- **Por que coloquei:** a checagem é útil, mas o Play Integrity decifra o token nos servidores do Google [19], que então fica sabendo de cada uso.
- **Importância para o produto:** evita trocar a correlação pelo emissor pela correlação pelo fornecedor da plataforma.
- **Resposta dos demais:** Rafael: "confere a integridade do aparelho e do app antes de liberar credencial", no vínculo e na apresentação. Os demais não tratam.
- **Minha posição:** cedo em parte. A checagem é da área do Rafael; não cedo em pôr um terceiro no caminho de cada uso (inegociável 1).
- **Proposta que eu assinaria:** checagem com o servidor do fornecedor no vínculo inicial e na renovação; na apresentação, só checagem local, sem chamada a terceiro. Se o Rafael mostrar que isso abre uma fraude relevante, revejo com ele.

**6. Objetivos**

- **Ponto:** quais são os três objetivos de negócio.
- **Minha resposta:** prova com valor jurídico; menos dado pessoal circulando; aceita por qualquer verificador sem integração uma a uma.
- **Por que coloquei:** os três decorrem da diferença-chave da visão [1].
- **Importância para o produto:** orientam o que a arquitetura entrega primeiro.
- **Resposta dos demais:** Marina: abertura de conta, prova de idade do ECA Digital, verificador guarda menos dado. Caio: confiança sem guardar documento, controle do cidadão, inclusão. Rafael: menos fraude, prova assinada sem guardar documento, alcance em todos os aparelhos.
- **Minha posição:** cedo. Objetivo de negócio é da PO, e a versão dela já cobre os meus objetivos 1 e 2. A interoperabilidade sai dos objetivos e fica no "é" e nos trade-offs (inegociável 3).
- **Proposta que eu assinaria:** os três objetivos da Marina, sem as métricas, que são da área dela, e com o valor jurídico explícito no objetivo da abertura de conta [3][10].

**7. Ordem dos trade-offs**

- **Ponto:** posição de segurança, privacidade, conformidade e acessibilidade.
- **Minha resposta:** segurança 8, conformidade 7, privacidade 6, interoperabilidade 5, acessibilidade 4.
- **Por que coloquei:** se a chave vaza ou o vínculo falha, a prova não vale; sem valor jurídico, o banco volta a pedir documento e selfie [10].
- **Importância para o produto:** a ordem diz o que perde quando duas coisas colidem.
- **Resposta dos demais:** Marina: segurança 7, privacidade além do mínimo 4, conformidade e acessibilidade fora do ranking. Caio: acessibilidade 7, usabilidade 6, privacidade 5, segurança 4. Rafael: segurança 8, privacidade 7.
- **Minha posição:** cedo em parte. Aceito conformidade e acessibilidade fora do ranking, como restrição. Mantenho segurança em primeiro e privacidade em segundo no meu voto; o mínimo de privacidade (inegociáveis 1 e 2) entra como restrição, ao lado da conformidade.
- **Proposta que eu assinaria:** conformidade legal, acessibilidade e o mínimo de privacidade (sem biometria fora do aparelho, sem consulta ao emissor no uso, sem registro de uso fora do aparelho) como restrições; o ranking ordena o resto.

### Pontos de acordo

- Carteira de identidade digital no celular, controlada pelo titular [1][2].
- Não é documento oficial nem substituto da CIN [15].
- Ancorada na ICP-Brasil e verificável até a AC Raiz [3].
- Foto, selfie e biometria não saem do aparelho; não é base de biometria nem validação facial remota [2][11].
- Pedido separado em obrigatório e opcional; entrega só o dado ou a prova pedida [2][8].
- Chave presa ao hardware, sem cópia para a nuvem; recuperação refaz o vínculo inicial [2][14].
- Biometria forte ou, sem ela, bloqueio de tela de força mínima [14].
- O verificador não consulta o emissor a cada uso [5].
- ZKP e desvinculação forte ficam para depois [6][7].

## Posição e convergência

- **Cedo:** assinatura de documentos como "ainda não"; presencial sem internet como "ainda não"; os objetivos de negócio da Marina; conformidade e acessibilidade fora do ranking.
- **Cedo em parte:** histórico só no aparelho; integridade do aparelho com o fornecedor só no vínculo e na renovação.
- **Não cedo:** promessa ampla de não rastreio; registro de uso fora do aparelho; formato ou protocolo proprietário.
- **O que mudou na versão:** marquei "nunca" e "ainda não"; incluí histórico local, verificador identificado e integridade do aparelho; troquei os objetivos; tirei conformidade e acessibilidade do ranking e incluí compatibilidade com aparelhos simples.

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho) [1]

| Grupo | É | Não é | Faz | Não faz |
|---|---|---|---|---|
| Confiança e normas | Carteira de identidade digital no celular, de credenciais verificáveis (emissor, titular e verificador), controlada pelo titular [1][2]. Ancorada na cadeia da ICP-Brasil, que dá presunção de veracidade ao que é assinado [3] | Emissora de identidade: quem confirma e emite é a AR, o PSBio e a AC [2]. Documento oficial de identificação, como a CIN, com a qual convive [15] | Recebe credenciais assinadas sob a cadeia ICP-Brasil [2]. Permite ao verificador conferir a assinatura até a AC Raiz e a revogação por lista de status [2][5]. Só aceita pedido de verificador identificado e mostra ao titular quem pede | **(nunca)** Avisa o emissor a cada apresentação [5]. **(ainda não)** Assina documentos [16] |
| Privacidade | Minimizadora de dados por padrão (privacy by design: a privacidade vem do desenho) [1][11] | Base biométrica: não guarda biometria fora do aparelho [2][11]. Validação facial remota [1]. Rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada [5] | Separa o pedido em obrigatório e opcional [2]. Entrega só o dado ou a prova pedida, por divulgação seletiva (revelar só alguns campos assinados) [8]. Prova um atributo, como "maior de 18", sem revelar a identidade [9]. Emite as credenciais em lote, uma por verificador, para dificultar o cruzamento entre verificadores [4]. Mostra ao titular o histórico de compartilhamentos, guardado só no aparelho | **(nunca)** Envia foto, scan facial ou biometria ao verificador [2]. **(nunca)** Guarda registro de uso fora do aparelho. **(ainda não)** Impede que emissor e serviços, juntos, rastreiem o titular (desvinculação forte): mdoc e SD-JWT não a garantem, e o elemento seguro limita a cripto de ZKP [6][7][18] |
| Arquitetura e ciclo de vida | Baseada em padrões abertos de formato e apresentação (SD-JWT VC, mdoc, OpenID4VP) [4]. Independente de uma blockchain específica [13] | Solução proprietária que prende o verificador a um fornecedor [12]. Ledger de dados pessoais [13] | Destrava a chave presa ao hardware por biometria forte local ou, sem ela, por bloqueio de tela com força mínima [14]. Confere a integridade do aparelho no vínculo inicial e na renovação [19]. Refaz o vínculo inicial na renovação, na troca de aparelho e na recuperação [2] | **(nunca)** Copia a chave da credencial para a nuvem ou para outro aparelho [1][14]. **(nunca)** Compara o rosto com o cadastro fora do vínculo inicial e da renovação [2]. **(nunca)** Chama terceiro a cada apresentação [19]. **(ainda não)** Apresenta presencialmente sem internet; quando entrar, pela ISO 18013-5 [20] |

Notas:

- **Termo.** "Prova de idade" é divulgação seletiva de um atributo assinado, e não prova de conhecimento zero (ZKP) [6].
- **Credencial em lote.** O HAIP recomenda o lote quando o emissor o oferece, mas não exige uso único [4]. O uso único por verificador é hipótese minha, com custo de mais emissões e mais gestão de status.
- **Verificador identificado.** Exige pedido assinado por verificador conhecido (opinião da minha área). O mecanismo exato será escolhido no perfil HAIP [4].
- **Ponte X.509 e credencial verificável.** Continua sem padrão definido. **Hipótese:** a AC credenciada emite a credencial com chave sob a cadeia ICP-Brasil.

### Objetivos

1. Dar ao banco, na abertura de conta, uma prova de identidade com valor jurídico, que cumpra a verificação exigida sem que ele guarde documento e selfie [3][10].
2. Dar às plataformas uma prova de idade aceita pelo ECA Digital, sem expor a identidade do usuário [9].
3. Fazer o verificador receber e guardar menos dado sensível, em especial a biometria [9][11].

Descartados: "ser aceita por qualquer verificador por padrões abertos" é meio, e fica no "é"; "adotar ZKP" e "usar a ICP-Brasil" também são meios.

### Trade-offs

**Restrições, fora do ranking:** conformidade legal (valor jurídico ICP-Brasil, LGPD, ECA Digital, Res. CMN 4.753) [3][9][10][11]; acessibilidade [17]; mínimo de privacidade: biometria não sai do aparelho, emissor não é consultado no uso e não há registro de uso fora do aparelho [2][5].

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança (da chave, do vínculo, da assinatura e contra pedido falso) | 7 |
| Privacidade além do mínimo (minimização e não correlação entre verificadores) [6][18] | 6 |
| Interoperabilidade por padrões abertos [4][12][21] | 5 |
| Usabilidade | 4 |
| Compatibilidade com aparelhos simples | 3 |
| Escalabilidade | 2 |
| Funcionamento offline | 1 |

#### Por que essa ordem

- **Segurança em primeiro.** Se a chave vaza ou o vínculo falha, a prova não vale nada, e a privacidade prometida também cai. Inclui a defesa contra o golpe: verificador identificado e pedido assinado.
- **Privacidade antes de interoperabilidade.** Prefiro aceitar menos formatos a adotar um que permita rastrear o titular [6][18].
- **Usabilidade e compatibilidade.** Fora da minha área; a ordem fina fica com UX, Dev e PO.
- **Escalabilidade e offline por último.** A lista de status já tira o emissor do caminho de cada uso [5]. O presencial sem internet vem depois [20].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Categoria, diferença-chave, chave presa ao hardware | Inegociável 1, Versão remontada |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Vínculo com AR, PSBio e AC; obrigatório e opcional; biometria não circula; recuperação refaz o vínculo | Pontos de acordo, Versão remontada |
| 3 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Atividade 1 | Declarações assinadas na ICP-Brasil presumem-se verdadeiras | Inegociável 3, Objetivos, Trade-offs |
| 4 | [OpenID Foundation, HAIP 1.0 Final](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns; emissão em lote quando o emissor a oferece | Inegociável 3, Ponto 3, Versão remontada |
| 5 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação por lista, sem consultar o emissor a cada uso | Inegociável 1, Pontos 3 e 4, Versão remontada |
| 6 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Críticas, Inegociável 2, Ponto 3 |
| 7 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros só com ECDSA P-256 limitam ZKP | Elogios (Rafael), Inegociável 2 |
| 8 | [IETF, RFC 9901 (SD-JWT)](https://rfc-editor.org/rfc/rfc9901.html) | 2025 | Pesquisa prévia | Divulgação seletiva com vínculo de chave | Versão remontada |
| 9 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Recomenda credenciais verificáveis e que o verificador não receba dados brutos | Inegociável 2, Objetivos |
| 10 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | Obrigação de verificar a identidade na abertura de conta | Inegociável 3, Ponto 7, Objetivos |
| 11 | [ANPD, Nota Técnica 23/2025](https://www.gov.br/anpd/pt-br/acesso-a-informacao/participacao-social/outras-acoes/ts-01-2025/nota-tecnica-no-23-2025-con1-cgn-anpd.pdf) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível | Pontos de acordo, Versão remontada |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Críticas (Rafael), Inegociável 3, Trade-offs |
| 13 | [Biometric Update, Bhutan migra para Ethereum](https://www.biometricupdate.com/202510/bhutan-begins-migrating-self-sovereign-digital-id-to-ethereum) | 2025 | Pesquisa prévia | Troca de ledger; só provas vão para a cadeia | Versão remontada |
| 14 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Só biometria forte libera chaves; sem ela, vale o bloqueio de tela | Elogios (Rafael), Pontos de acordo, Versão remontada |
| 15 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | A CIN é o documento oficial | Pontos de acordo, Versão remontada |
| 16 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Regras da assinatura eletrônica qualificada, outro uso da ICP-Brasil | Ponto 1, Versão remontada |
| 17 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | Elogios (Marina, Caio), Trade-offs |
| 18 | [RWC 2025, Cryptographers' feedback on the ARF](https://iacr.org/submit/files/slides/2025/rwc/rwc2025/95/95_slides.pdf) | 2025 | Pesquisa prévia | O ARF não garante desvinculação; risco de rastreio entre emissor e verificador | Críticas, Inegociável 1, Ponto 3 |
| 19 | [Android Developers, Play Integrity: standard requests](https://developer.android.com/google/play/integrity/standard) | 2026 | Pesquisa nova | O backend envia o token a um servidor do Google, que o decifra e verifica. Documento do fornecedor | Críticas (Rafael), Ponto 5, Versão remontada |
| 20 | [NIST, Verifiable digital credential presentment](https://www.nist.gov/blogs/cybersecurity-insights/verifiable-digital-credential-presentment) e [ISO 18013-5](https://www.iso.org/standard/69084.html) | 2021-2025 | Pesquisa prévia | Apresentação presencial do mdoc por QR, BLE ou NFC | Ponto 2, Versão remontada |
| 21 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Interoperar exigiu padrões comuns aplicados com rigor | Críticas (Rafael), Inegociável 3, Trade-offs |
