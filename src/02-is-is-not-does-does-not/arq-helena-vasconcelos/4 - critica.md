# Atividade 2: crítica, defesa e negociação, rodada 3 de 3 (Helena Vasconcelos Prado, Arquiteta de Soluções)

Objetivo central usado (o mesmo das rodadas anteriores): entregar uma carteira em que o serviço recebe uma prova assinada, e não o rosto, ancorada na ICP-Brasil, que o titular controla e que não vira ferramenta de rastreio (visão do produto [1] mais o objetivo da atividade).

Nesta rodada abri só o HAIP [4], para conferir o que ele diz sobre emissão em lote. As demais fontes são as das rodadas anteriores.

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Adotou a minha frase de "rastreador de uso" e o "(nunca) guarda registro de uso fora do aparelho", e retirou o item sem fonte (Migalhas). Isso fecha o ponto 2 da rodada anterior.
- Pôs o lote em "ainda não" com três condições (teste em aparelho simples, custo estimado, quem paga). Dá dono ao custo que a minha versão não tinha.
- Abriu o PDF da ANPD e corrigiu o que eu tinha dito ("recomenda"). A fonte cita credenciais verificáveis e ZKP como exemplo, e não como obrigação [9].

**Críticas**

- "Atende à prova de idade do ECA Digital" (em "faz") promete mais do que o texto da ANPD sustenta. O documento é preliminar [9], e dois mecanismos contra correlação ficam em "ainda não". O objetivo 2 dela já diz "que atenda": convém o mesmo cuidado que ela teve no objetivo 1.
- O quadro dela não diz quem não rastreia entre verificadores. Sem isso, a promessa de "não rastreador" cobre só emissor e servidor da carteira, e o leitor pode entender mais.
- A dúvida "quem mantém o cadastro de verificadores?" ficou para a Arquiteta, mas não define o que a carteira mostra enquanto não houver cadastro. Respondo nos pontos em disputa.

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- "Explica em linguagem simples" e "opcionais desmarcados" como critério de lançamento testado com o público de baixo letramento. É minimização desde o desenho, que a ANPD também pede [9].
- Tratou o "ainda não" de rastreio com a minha frase e deixou claro o que é decisão dele e o que é hipótese.
- Cedeu o ranking e o objetivo próprio, sem abrir mão do critério de lançamento. É a separação certa entre preferência e inegociável.

**Críticas**

- "Resultado claro de válido ou inválido" continua sem definição no quadro. "Válido" quer dizer assinatura conferida até a AC Raiz, credencial não revogada e prova ligada à chave do aparelho. Não quer dizer que a pessoa diante do verificador é a descrita. O verificador leigo não pode ler mais do que isso.
- A nota diz que o histórico "só vale se couber no aparelho sem ferir a desvinculação". O histórico local não afeta a correlação entre emissor e verificadores. O risco é outro: quem pega o celular desbloqueado (Rafael já pediu desbloqueio e fora de backup).
- "Compreensível para quem tem pouco letramento" está em "É", mas é hipótese ainda não testada. Item de teste não descreve o produto.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- Assinou a minha regra de integridade: no vínculo e na renovação, e na apresentação só checagem local, sem terceiro. Ele diz que a página do Google não descreve verificação local e deixa isso para protótipo [19].
- Passou a proteção do vínculo inicial ao PSBio ou à AR onde a captura for deles, e deixou a dúvida "app ou PSBio?" como pergunta aberta, e não como premissa.
- "(nunca) consulta o emissor ou chama terceiro a cada uso" é um critério que dá para testar no código.

**Críticas**

- O objetivo 1 diz "prova de identidade assinada no aparelho". Isso mistura duas assinaturas: a da credencial, feita pelo emissor sob a ICP-Brasil, que dá a presunção de veracidade [3], e a da apresentação, feita pela chave do aparelho. O objetivo é a primeira.
- Interoperabilidade em 4, abaixo de usabilidade e privacidade, enfraquece o que o quadro diz em "É" (padrões abertos). Sem verificadores, ninguém abre a carteira [12][21]. É voto, mas peço que "padrões abertos" fique como restrição de desenho e não só como linha votável.
- "Só aceita pedido assinado por verificador identificado" não diz o que acontece com o verificador sem cadastro. A Marina levanta o custo disso, e o quadro dele não responde.

## Resposta às críticas recebidas

- **Marina, bloquear o verificador sem cadastro (aceito).** Não há cadastro brasileiro de verificadores, ninguém diz quem o mantém, e bloquear trava o primeiro verificador. Passo a "mostra e avisa".
- **Marina, lote sem dono do custo (aceito).** O lote vira "ainda não" para os dois casos, com as três condições dela.
- **Marina, métricas nos objetivos (aceito).** As medidas ficam, e são da PO. Eu pedi para tirá-las por serem da área dela, e o argumento dela vale.
- **Marina, ANPD "recomenda" (já corrigido).** Mantida a correção da rodada anterior.
- **Caio, usabilidade em 4 (aceito).** Com o consentimento como critério de lançamento, a usabilidade sobe no meu voto.
- **Caio, texto do aviso "não registrado" (aceito).** Teste de texto é da UX. Não toca a arquitetura.
- **Caio, "nada pede compreensão" (já aceito).** "Explica em linguagem simples" está na minha versão desde a rodada 2.
- **Rafael, lote sem teste (aceito).** Mesmo ponto da Marina.
- **Rafael, o quadro não diz onde fica a captura (já aceito, e a resposta continua aberta).** Minha versão deixa a captura ao PSBio ou à AR. Se o app captura ou não, não está definido, e eu não sei responder: é hipótese a fechar com o PSBio.
- **Rafael, compatibilidade em 3 (aceito).** Subo a compatibilidade no meu voto. O argumento vem de três colegas e de uma razão técnica: o que sobra em "privacidade além do mínimo" é o que está em "ainda não".

## Defesa e negociação

### Inegociáveis

Os três da rodada 2 **permanecem**. Nenhum argumento novo mostrou que algum não se sustenta.

1. **O que é:** não correlação pelo desenho. O emissor não é consultado a cada uso (revogação por lista de status), e nenhum registro de onde a credencial foi usada fica fora do aparelho. **Permanece.**
    - **Por que:** quem é consultado em cada uso monta o histórico do titular [5][18]. Na aferição de idade, a ANPD trata a vedação à rastreabilidade como garantia mínima do art. 24 do Decreto, em orientação preliminar [9].
    - **Importância para o produto:** a diferença-chave é entregar uma prova, e não o titular [1]. Um registro central de uso faria da carteira a base de rastreio que ela promete evitar.
2. **O que é:** nenhuma promessa de privacidade que o mecanismo escolhido não cumpra. Desvinculação forte e ZKP ficam em "ainda não", e "prova de idade" é divulgação seletiva de atributo assinado, e não ZKP. **Permanece.**
    - **Por que:** mdoc e SD-JWT não bastam para desvinculação forte [6], e o elemento seguro só assina com ECDSA P-256 [7]. A ANPD cita ZKP como exemplo, e não como obrigação [9].
    - **Importância para o produto:** o produto vende confiança a bancos e plataformas. Prometer o que a cripto não entrega vira risco perante a LGPD e o ECA Digital.
3. **O que é:** a prova se confere por padrões abertos até a AC Raiz da ICP-Brasil, sem formato ou protocolo proprietário. **Permanece.**
    - **Por que:** a presunção de veracidade vem da assinatura na ICP-Brasil [3], e o POTENTIAL só interoperou com padrões comuns aplicados com rigor [21]. O HAIP define esses formatos [4].
    - **Importância para o produto:** sem isso, o banco não aceita a prova como parte da verificação de identidade [10] ou integra carteira por carteira [12].

### Pontos em disputa

**1. Credencial em lote por verificador**

- **Ponto:** o lote entra em "faz" para a prova de idade?
- **Minha resposta:** na rodada 2, "faz" para a prova de idade, com condições.
- **Por que coloquei:** com SD-JWT, a assinatura e os identificadores de uma credencial reutilizada ligam os usos entre verificadores [6][18]. Uma credencial por verificador evita isso. O blueprint europeu usa prova de idade em lote e de uso único [22].
- **Importância para o produto:** a ANPD pede que a solução de idade não permita "a correlação entre acessos" [9]. Sem mecanismo, a promessa "atende ao ECA Digital" fica sem base.
- **Resposta dos demais:** Marina: "ainda não", com três condições (teste em aparelho simples, custo estimado, quem paga). Rafael: "ainda não", com protótipo em aparelho de até R$ 1.000. Caio: pede medida em celular simples.
- **Minha posição:** cedo. Conferi o HAIP: o lote é opcional (o emissor indica se oferece, e a carteira "deve" usá-lo se houver), e o texto não fala em uso único por verificador [4]. Portanto o meu "faz" era mais forte do que a fonte. Não cedo a promessa: sem o lote, o produto não diz que impede o cruzamento entre verificadores (inegociável 2).
- **Proposta que eu assinaria:** "(ainda não) emite credenciais em lote, uma por verificador", com as três condições da Marina. A frase "(ainda não) impede que verificadores, ou emissor e serviços juntos, rastreiem o titular" fica no quadro. Item registrado para o jurídico: se a vedação da ANPD alcança o cruzamento entre verificadores, o lote vira condição para lançar a prova de idade, e não só desejo. A leitura é minha, e o jurídico a confirma.

**2. Verificador identificado: bloquear ou avisar**

- **Ponto:** o que a carteira faz com o pedido de verificador que não está em cadastro.
- **Minha resposta:** "só aceita pedido de verificador identificado" na rodada 1, e "avisa" na rodada 2.
- **Por que coloquei:** um nome na tela que a carteira não consegue conferir pode ser falsificado (opinião da minha área). A pesquisa prévia lista o registro de verificadores no modelo europeu [24].
- **Importância para o produto:** o pedido falso é a porta do golpe que Caio e Rafael descrevem.
- **Resposta dos demais:** Marina: mostra e avisa, não bloqueia até haver cadastro e quem pague. Rafael: só aceita pedido assinado por verificador identificado. Caio: mostra quem pede e avisa, com texto testado.
- **Minha posição:** cedo. Bloquear ou não é decisão de escopo da Marina e não toca inegociável meu. Não cedo uma coisa só: a carteira não mostra como "quem pede" um nome que não conseguiu conferir.
- **Proposta que eu assinaria:** "mostra quem pede quando o pedido é assinado por verificador identificado e avisa quando o verificador não está identificado". Se Marina e Rafael divergirem sobre bloquear, a decisão é da PO, depois de definido quem mantém o cadastro (pergunta aberta para a governança).

**3. Promessa de não rastreio**

- **Ponto:** o que a carteira promete sobre quem sabe onde ela foi usada.
- **Minha resposta:** "não é rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada", e "(ainda não) impede que emissor e serviços, juntos, rastreiem".
- **Por que coloquei:** é o que o mecanismo cumpre [5][6][18].
- **Importância para o produto:** uma promessa falsa de privacidade é pior que nenhuma.
- **Resposta dos demais:** Marina e Caio adotaram a frase. Rafael registra o mesmo limite.
- **Minha posição:** acordo.
- **Proposta que eu assinaria:** a frase atual, acrescida do "ainda não" para o cruzamento entre verificadores (ponto 1).

**4. Integridade do aparelho**

- **Ponto:** quando conferir a integridade do aparelho e do app.
- **Minha resposta:** no vínculo e na renovação. Na apresentação, nenhuma chamada a terceiro.
- **Por que coloquei:** o token do Play Integrity é decifrado nos servidores do Google [19]. A cada apresentação, o Google saberia do uso.
- **Importância para o produto:** evita trocar a correlação pelo emissor pela correlação pelo fornecedor da plataforma (inegociável 1).
- **Resposta dos demais:** Rafael: assina, com checagem local na apresentação, a confirmar em protótipo. Marina e Caio não tratam.
- **Minha posição:** acordo. A página do Google não descreve verificação local [19], então a existência da alternativa é do Rafael confirmar.
- **Proposta que eu assinaria:** a de Rafael. Se o protótipo mostrar que a checagem local não existe, registramos a decisão e o risco.

**5. Objetivos de negócio**

- **Ponto:** quais são os três e se levam medida.
- **Minha resposta:** assino os da Marina. Na rodada 2 deixei as medidas "a definir pela PO".
- **Por que coloquei:** os três decorrem da diferença-chave [1].
- **Importância para o produto:** orientam a arquitetura.
- **Resposta dos demais:** Marina: três objetivos com medidas. Caio: assina, pedindo a compreensão do titular na medida do 3. Rafael: assina, e põe "pensada para atender" a Res. CMN 4.753 e o ECA Digital.
- **Minha posição:** cedo. A frase sobre a Res. CMN 4.753 já está com a responsabilidade no banco [10], como pedi. A medida do 3 inclui a compreensão do titular, como Caio pede. Só pergunto ao Rafael: "assinada no aparelho" não é o objetivo 1, e sim a credencial assinada sob a ICP-Brasil [3].
- **Proposta que eu assinaria:** os objetivos da versão remontada da Marina, com "que ele possa usar" no objetivo 1 e o mesmo cuidado no 2.

**6. Ordem dos trade-offs**

- **Ponto:** onde ficam privacidade além do mínimo, interoperabilidade, usabilidade e compatibilidade.
- **Minha resposta:** segurança 7, interoperabilidade 6, privacidade além do mínimo 5, usabilidade 4, compatibilidade 3.
- **Por que coloquei:** o mínimo de privacidade já é restrição, e o que resta é a desvinculação forte, que fica em "ainda não" [6][7].
- **Importância para o produto:** a ordem diz o que perde numa colisão.
- **Resposta dos demais:** Marina: integração 7, usabilidade 6, inclusão 5, privacidade 4. Caio: usabilidade 6, compatibilidade 5, privacidade 4, integração 3. Rafael: compatibilidade 7, privacidade 6, usabilidade 5, interoperabilidade 4.
- **Minha posição:** cedo em parte. Subo usabilidade e compatibilidade acima de privacidade além do mínimo, por tudo o que está acima. Não cedo interoperabilidade abaixo de usabilidade como restrição de desenho: o "É" de padrões abertos é o inegociável 3, e vale fora do ranking.
- **Proposta que eu assinaria:** segurança 7, interoperabilidade 6, usabilidade 5, compatibilidade 4, privacidade além do mínimo 3, escalabilidade 2, offline 1. A ordem única sai da equalização.

### Pontos de acordo

- Carteira de identidade digital no celular, controlada pelo titular, ancorada na ICP-Brasil e verificável até a AC Raiz [1][2][3].
- Não é documento oficial nem substituto da CIN, não é emissora de identidade, não é base de biometria nem validação facial remota, não é assinador de documentos [2][11][15][16].
- Foto, selfie e biometria não saem do aparelho.
- Pedido separado em obrigatório e opcional, opcionais desmarcados, explicação em linguagem simples.
- Chave presa ao hardware, sem cópia, sem fallback por senha, SMS ou e-mail. Biometria forte ou, sem ela, bloqueio de tela de força mínima [14].
- O verificador não consulta o emissor a cada uso [5].
- Histórico de compartilhamentos só no aparelho, atrás do desbloqueio.
- Resultado claro para o verificador (com "válido" definido).
- Presencial sem internet fica para depois, pela ISO 18013-5 [20].
- ZKP, desvinculação forte e lote por verificador ficam para depois [6][7].
- Conformidade legal, acessibilidade, o mínimo de privacidade e os critérios de lançamento de inclusão e consentimento são restrições, fora do ranking.
- Segurança no topo do ranking.

## Posição e convergência

- **Cedo:** lote para "ainda não" nos dois casos; "mostra e avisa" para o verificador sem cadastro; objetivos da Marina com medidas; usabilidade e compatibilidade acima de privacidade além do mínimo; critérios de lançamento da UX.
- **Não cedo:** a promessa de privacidade sem mecanismo (inegociável 2); registro de uso fora do aparelho e consulta ao emissor ou a terceiro a cada uso (inegociável 1); formato proprietário (inegociável 3).
- **Mudou da versão atual:** lote só em "ainda não"; aviso no lugar de bloqueio, sem mostrar nome não conferido; objetivos com as medidas da PO e o cuidado "que possa usar"; critérios de lançamento nas restrições; nova ordem dos trade-offs.
- **Impasses:** nenhum. Todos os pontos fecham com uma proposta que preserva os inegociáveis dos quatro.
- **Para o facilitador:** a leitura de que a vedação da ANPD alcança o cruzamento entre verificadores é minha e precisa do jurídico. Se alcançar, o lote passa a ser condição de lançamento da prova de idade.

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho) [1]

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| Grupo | É | Não é | Faz | Não faz |
|---|---|---|---|---|
| Confiança e normas | Carteira de identidade digital no celular, de credenciais verificáveis (emissor, titular e verificador), controlada pelo titular [1][2]. Ancorada na cadeia da ICP-Brasil, que dá presunção de veracidade ao que é assinado [3]. Sem dependência de serviço de terceiro a cada uso: a apresentação não chama nenhum terceiro (ver nota) [19] | Emissora de identidade: quem confirma e emite é a AR, o PSBio e a AC [2]. Documento oficial de identificação, como a CIN, com a qual convive [15]. Assinador de documentos [16] | Recebe credenciais assinadas sob a cadeia ICP-Brasil [2]. Permite ao verificador conferir a assinatura até a AC Raiz e a revogação por lista de status [2][5]. Mostra ao titular quem pede quando o pedido é assinado por verificador identificado, e avisa quando o verificador não está identificado [24]. Dá ao verificador remoto, inclusive sem equipe técnica, um resultado de válido ou inválido (ver nota) | **(nunca)** Avisa o emissor a cada apresentação [5] |
| Privacidade | Minimizadora de dados por padrão (privacy by design: a privacidade vem do desenho) [1][9][11] | Base biométrica: não guarda biometria fora do aparelho [2][11]. Validação facial remota [1]. Rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada [5] | Separa o pedido em obrigatório e opcional, deixa os opcionais desmarcados e explica em linguagem simples o que vai sair [2]. Entrega só o dado ou a prova pedida, por divulgação seletiva (revelar só alguns campos assinados) [8]. Prova um atributo, como "maior de 18", sem revelar a identidade [9]. Mostra ao titular o histórico de compartilhamentos, guardado só no aparelho, atrás do desbloqueio | **(nunca)** Envia foto, scan facial ou biometria ao verificador [2]. **(nunca)** Guarda registro de uso fora do aparelho. **(ainda não)** Impede que emissor e serviços, juntos, ou os verificadores entre si, rastreiem o titular (desvinculação forte): mdoc e SD-JWT não a garantem, e o elemento seguro limita a cripto de ZKP [6][7][18]. **(ainda não)** Emite credenciais em lote, uma por verificador, para dificultar o cruzamento entre verificadores: só entra após teste em aparelho simples, estimativa de custo e definição de quem paga [4][9][22] |
| Arquitetura e ciclo de vida | Baseada em padrões abertos de formato e apresentação (SD-JWT VC, mdoc, OpenID4VP) [4]. Independente de uma blockchain específica [13] | Solução proprietária que prende o verificador a um fornecedor [12]. Ledger de dados pessoais [13] | Destrava a chave presa ao hardware por biometria forte local ou, sem ela, por bloqueio de tela com força mínima [14]. Deixa a captura do vínculo inicial ao PSBio ou à AR; a proteção dessa captura contra injeção de imagem é deles, com o Dev [23]. Refaz o vínculo inicial na renovação, na troca de aparelho e na recuperação [2] | **(nunca)** Copia a chave da credencial para a nuvem ou para outro aparelho [1][14]. **(nunca)** Aceita senha, SMS ou e-mail que pule a biometria ou o bloqueio de tela. **(nunca)** Compara o rosto com o cadastro fora do vínculo inicial e da renovação [2]. **(nunca)** Chama terceiro a cada apresentação [19]. **(ainda não)** Apresenta presencialmente sem internet; quando entrar, pela ISO 18013-5 e com a tela do verificador testada [20] |

Notas:

- **Termo.** "Prova de idade" é divulgação seletiva de um atributo assinado, e não prova de conhecimento zero (ZKP) [6].
- **"Válido".** Quer dizer: a assinatura confere até a AC Raiz, a credencial não foi revogada e a prova está ligada à chave do aparelho. Não quer dizer que a pessoa diante do verificador é a descrita.
- **Credencial em lote.** O HAIP deixa o lote opcional: o emissor indica se o oferece, e a carteira o usa quando há [4]. O texto não fala em uso único por verificador. Essa é hipótese minha, com custo de mais emissões e mais gestão de status, a estimar. A ANPD veda a rastreabilidade e a correlação entre acessos na aferição de idade, em orientação preliminar [9]; a leitura de que isso alcança o cruzamento entre verificadores é minha, e o jurídico a confirma. Se alcançar, o lote passa a ser condição para lançar a prova de idade.
- **Terceiro a cada uso.** Nenhuma chamada a terceiro a cada apresentação, para que o fornecedor da plataforma não saiba de cada uso [19]. A checagem de integridade do aparelho (no vínculo e na renovação), a compatibilidade com celular simples e o texto do aviso são do PSBio, do Dev e da UX. Se existe checagem local na apresentação, o protótipo do Dev dirá.
- **Restrições legais.** O uso dos dados do titular para outra finalidade e as demais restrições legais são definidos pela PO. A arquitetura sustenta só a minimização e a não correlação.
- **Verificador identificado.** A carteira só mostra um nome que conseguiu conferir (pedido assinado por verificador conhecido; opinião da minha área). Não há cadastro brasileiro de verificadores, e quem o mantém e quem paga não está definido. Se a carteira passa a bloquear, é decisão da PO. O mecanismo será escolhido no perfil HAIP [4].
- **Ponte X.509 e credencial verificável.** Continua sem padrão definido. **Hipótese:** a AC credenciada emite a credencial com chave sob a cadeia ICP-Brasil.
- **Captura do vínculo.** Se o rosto é capturado no app ou no PSBio, não está definido. É hipótese a fechar com o PSBio.

### Objetivos

1. Dar ao banco uma prova de identidade assinada sob a ICP-Brasil, com presunção de veracidade [3], que ele possa usar para cumprir a verificação da Res. CMN 4.753, sem guardar documento e selfie. A responsabilidade pela abertura segue com o banco [10]. Medida (da PO): conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual.
2. Dar às plataformas uma prova de idade que elas possam usar no ECA Digital, sem expor a identidade do usuário [9]. Medida (da PO): número de plataformas integradas no primeiro ano, sem integração carteira a carteira.
3. Fazer o verificador receber e guardar menos dado sensível, com o titular escolhendo e entendendo o que entrega [9][11]. Medida (da PO e da UX): campos recebidos por verificação, comparados ao cadastro atual; percentual de pessoas que respondem certo a "o que você acabou de compartilhar?".

Descartados: "ser aceita por qualquer verificador por padrões abertos", "adotar ZKP" e "usar a ICP-Brasil" são meios. A inclusão é restrição de lançamento, definida pela PO e pela UX.

### Trade-offs

**Restrições, fora do ranking:** conformidade legal (valor jurídico ICP-Brasil, LGPD, ECA Digital, Res. CMN 4.753), que a PO define [3][9][10][11]; acessibilidade e inclusão, que a PO e a UX definem [17]; mínimo de privacidade, que a arquitetura sustenta: biometria não sai do aparelho, emissor não é consultado no uso, não há registro de uso fora do aparelho [2][5]; critérios de lançamento da UX: o fluxo central completado sem ajuda por quem usa leitor de tela, celular de entrada ou tem pouco letramento, e a tela de consentimento testada com esse público.

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança (da chave, do vínculo, da assinatura e contra pedido falso) | 7 |
| Interoperabilidade por padrões abertos [4][12][21] | 6 |
| Usabilidade | 5 |
| Compatibilidade com aparelhos simples | 4 |
| Privacidade além do mínimo (desvinculação entre verificadores) [6][18] | 3 |
| Escalabilidade | 2 |
| Funcionamento offline | 1 |

#### Por que essa ordem

- **Segurança em primeiro.** Se a chave vaza ou o vínculo falha, a prova não vale, e a privacidade também cai. Inclui a defesa contra o golpe: pedido assinado e verificador identificado.
- **Interoperabilidade em segundo.** Sem verificadores, ninguém abre a carteira [12][21]. Os padrões abertos são também restrição de desenho.
- **Usabilidade e compatibilidade.** Fora da minha área; a ordem fina fica com UX, Dev e PO. Subi as duas porque o consentimento e a inclusão agora têm critério de lançamento próprio.
- **Privacidade além do mínimo em quinto.** O mínimo já é restrição. O que sobra é a desvinculação forte e o lote, ambos em "ainda não" [6][7].
- **Escalabilidade e offline por último.** A lista de status já tira o emissor do caminho de cada uso [5]. O presencial vem depois [20].
- **Fora do meu voto.** "Entrega rápida" (Marina), "recuperação" (Rafael) e "inclusão além da lei" (Marina) não entram, por serem de outra área ou já cobertos pelos critérios de lançamento.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Categoria, diferença-chave, chave presa ao hardware | Objetivo central, Inegociáveis, Versão remontada |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Vínculo com AR, PSBio e AC; obrigatório e opcional; biometria não circula; recuperação refaz o vínculo | Pontos de acordo, Versão remontada |
| 3 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Atividade 1 | Declarações assinadas na ICP-Brasil presumem-se verdadeiras | Inegociável 3, Ponto 5, Críticas, Objetivos |
| 4 | [OpenID Foundation, HAIP 1.0 Final](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia, aberta nesta rodada | Formatos e protocolo comuns. O emissor indica se oferece lote, e a carteira o usa se houver; o texto não fala em uso único por verificador | Inegociável 3, Ponto 1, Notas, Versão remontada |
| 5 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação por lista, sem consultar o emissor a cada uso | Inegociável 1, Versão remontada |
| 6 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Inegociável 2, Pontos 1, 3 e 6 |
| 7 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros só com ECDSA P-256 limitam ZKP | Inegociável 2, Ponto 6 |
| 8 | [IETF, RFC 9901 (SD-JWT)](https://rfc-editor.org/rfc/rfc9901.html) | 2025 | Pesquisa prévia | Divulgação seletiva com vínculo de chave | Versão remontada |
| 9 | [ANPD, Mecanismos confiáveis de aferição de idade: orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf), p. 16 a 18 | 2026 | Pesquisa prévia, aberta na rodada 2 | Garantias mínimas do art. 24 do Decreto: minimização, uso secundário vedado, rastreabilidade vedada, sem "correlação entre acessos". Cita credenciais verificáveis e ZKP como exemplo, e não como obrigação. O documento é preliminar | Elogios, Críticas, Inegociáveis 1 e 2, Ponto 1, Versão remontada |
| 10 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | Obrigação de verificar a identidade na abertura de conta; o banco responde | Inegociável 3, Ponto 5, Objetivos |
| 11 | [ANPD, Nota Técnica 23/2025](https://www.gov.br/anpd/pt-br/acesso-a-informacao/participacao-social/outras-acoes/ts-01-2025/nota-tecnica-no-23-2025-con1-cgn-anpd.pdf) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível | Pontos de acordo, Versão remontada |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Inegociável 3, Críticas, Trade-offs |
| 13 | [Biometric Update, Bhutan migra para Ethereum](https://www.biometricupdate.com/202510/bhutan-begins-migrating-self-sovereign-digital-id-to-ethereum) | 2025 | Pesquisa prévia | Troca de ledger; só provas vão para a cadeia | Versão remontada |
| 14 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Só biometria forte libera chaves; sem ela, vale o bloqueio de tela | Pontos de acordo, Versão remontada |
| 15 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | A CIN é o documento oficial | Pontos de acordo, Versão remontada |
| 16 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Regras da assinatura eletrônica qualificada, outro uso da ICP-Brasil | Pontos de acordo, Versão remontada |
| 17 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | Trade-offs |
| 18 | [RWC 2025, Cryptographers' feedback on the ARF](https://iacr.org/submit/files/slides/2025/rwc/rwc2025/95/95_slides.pdf) | 2025 | Pesquisa prévia | O ARF não garante desvinculação; risco de rastreio entre emissor e verificador | Inegociáveis 1 e 2, Pontos 1, 3 e 6 |
| 19 | [Android Developers, Play Integrity: standard requests](https://developer.android.com/google/play/integrity/standard) | 2026 | Pesquisa nova (rodada 1), conferida na rodada 2 | O backend envia o token a um servidor do Google, que o decifra e verifica. A página não descreve verificação só local. Documento do fornecedor | Elogios, Ponto 4, Versão remontada |
| 20 | [NIST, Verifiable digital credential presentment](https://www.nist.gov/blogs/cybersecurity-insights/verifiable-digital-credential-presentment) e [ISO 18013-5](https://www.iso.org/standard/69084.html) | 2021-2025 | Pesquisa prévia | Apresentação presencial do mdoc por QR, BLE ou NFC | Pontos de acordo, Versão remontada |
| 21 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Interoperar exigiu padrões comuns aplicados com rigor | Inegociável 3, Críticas, Trade-offs |
| 22 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia (seção 2) | Prova de idade em lote, de uso único, sem vincular uma transação a outra. Não reabri a página | Ponto 1, Versão remontada |
| 23 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia (seção 4) | Ataque que injeta imagem ou vídeo no canal de captura. Não abri o texto | Versão remontada |
| 24 | [EUR-Lex, Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng/pdf) | 2025 | Pesquisa prévia (seção 4) | Registro de partes verificadoras (relying parties) no modelo europeu. Não abri o texto; só a descrição da pesquisa prévia | Ponto 2, Versão remontada |
