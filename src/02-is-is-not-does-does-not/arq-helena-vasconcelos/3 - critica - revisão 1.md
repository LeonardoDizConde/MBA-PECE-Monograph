# Atividade 2: crítica, defesa e negociação, rodada 2 de 3 (Helena Vasconcelos Prado, Arquiteta de Soluções)

Objetivo central usado: entregar uma carteira em que o serviço recebe uma prova assinada, e não o rosto, ancorada na ICP-Brasil, que o titular controla e que não vira ferramenta de rastreio (visão do produto [1] mais o objetivo da atividade).

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Pôr a obrigação legal como restrição, fora do ranking, e deixar "nunca" e "ainda não" marcados. Isso dá ao time o que não se negocia e o que só espera [3][10][17].
- Manter o lote por verificador em "ainda não" até haver custo e pagador. Cobra a estimativa que faltava na minha versão.
- "(nunca) usa os dados do titular para outra finalidade" agora tem base: a ANPD trata a vedação ao uso secundário como garantia mínima da aferição de idade [9].

**Críticas**

- "(ainda não) garante desvinculação forte nem emite credencial em lote" deixa a prova de idade sem mecanismo contra rastreio. A ANPD lista a vedação à rastreabilidade entre as garantias mínimas e pede que a solução não permita "a correlação entre acessos" [9]. O objetivo 2 promete prova "aceita pelo ECA Digital", e isso não fecha com os dois itens adiados.
- "Ferramenta de rastreamento do titular" em "não é" continua sem dizer quem não rastreia. Sem isso, a promessa vai além do que mdoc e SD-JWT entregam [6][18].
- A fonte [22] dela (Migalhas) não sustenta o "(nunca)", pois ela mesma não conferiu o artigo. A base certa é a ANPD [9].

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- "Dá ao verificador, inclusive o leigo, um resultado claro de válido ou inválido". Sem isso, o banco ou o comércio volta a pedir documento. A arquitetura entrega o resultado; a tela é dele.
- "Deixa os opcionais desmarcados por padrão" e "explica em linguagem simples" é minimização desde o desenho. A ANPD pede o mesmo para a aferição de idade [9].
- Os testes de cinco pessoas por hipótese dão um jeito barato de rever o que a arquitetura assumiu.

**Críticas**

- "Não deixa ninguém além do serviço saber onde a pessoa usou a carteira" continua no quadro dele e promete mais do que o mecanismo entrega: emissor e serviços, juntos, ainda podem cruzar dados [6][18].
- "Válido" precisa de definição. Na apresentação remota, ele diz que a assinatura confere até a AC Raiz, que a credencial não foi revogada e que a prova está ligada à chave do aparelho. Não diz que "a pessoa na frente é quem a credencial descreve". O verificador leigo não deve ler mais do que isso.
- "Mostra quem está pedindo" só vale com verificador identificado. A versão dele não diz de onde vem essa identificação.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- Exigir proteção contra câmera virtual e vídeo injetado no vínculo inicial, e passar a exigência ao PSBio onde a captura é dele. É onde a ICP-Brasil assina uma identidade e onde o erro custa mais [23].
- "Mostra quem pede se o verificador está registrado, e avisa se não está" fecha a falha da versão do Caio e coincide com o registro de verificadores do modelo europeu [24].
- "Nenhum caminho alternativo mais fraco" (senha, SMS, e-mail) coincide com o meu pedido de que a prova não tenha porta lateral.

**Críticas**

- "Confere a integridade do aparelho e do app como um sinal" não diz quando. Se for a cada apresentação, o token é decifrado nos servidores do Google [19], que passa a saber de cada uso.
- O lote por verificador entra em "faz" sem separar o caso. Para a identidade no banco, o cruzamento por um verificador conhecido pesa pouco; para a prova de idade, a vedação à rastreabilidade o torna necessário [9][22]. O teste em aparelho simples serve aos dois, mas a urgência é diferente.

## Resposta às críticas recebidas

- **Marina, lote sem dono do custo (aceito).** O custo existe e ninguém o assumiu. Passo a condicionar o lote a estimativa de custo e a teste em aparelho simples.
- **Marina, objetivo sem medida (aceito).** Adoto os três objetivos dela com as medidas. As medidas são da área dela.
- **Marina, conformidade fora do ranking (já aceito).** Mantido.
- **Caio, compreensão do consentimento (aceito).** Entram "explica em linguagem simples" e "opcionais desmarcados por padrão". Não toca nenhum inegociável meu.
- **Caio, acessibilidade abaixo de interoperabilidade (aceito na forma).** Ela já saiu do ranking e virou restrição. A posição numérica fina é da UX.
- **Caio, lote pesa em aparelho simples (aceito).** O teste vira condição.
- **Rafael, vínculo resistente a injeção (aceito).** Entra em "faz", como exigência ao PSBio ou à AR onde a captura for deles. Fica de fora a premissa de que a captura é no app, que ainda é hipótese.
- **Rafael, lote não testado (aceito).** Igual ao ponto do Caio.
- **Rafael, o presencial não deve ficar excluído pelo formato (já aceito).** Está na nota: quando entrar, pela ISO 18013-5.
- **Marina, a ANPD que cito não abriu (aceito em parte).** Abri o PDF nesta rodada. Ele cita credenciais verificáveis e ZKP como exemplo, e não como obrigação [9]. Ele não diz "dados brutos"; diz que o serviço não receba "informações adicionais, como data de nascimento completa". Corrijo a frase da rodada 1.

## Defesa e negociação

### Inegociáveis

Os três da rodada 1 permanecem. Nenhum mudou. O primeiro ganhou uma fonte nova.

1. **O que é:** não correlação pelo desenho. O emissor não é consultado a cada uso (revogação por lista de status), e nenhum registro de onde a credencial foi usada fica fora do aparelho. **Permanece.**
    - **Por que:** quem é consultado em cada uso consegue montar o histórico do titular [5][18]. Na prova de idade, a vedação à rastreabilidade é garantia mínima prevista no art. 24 do Decreto, segundo a ANPD [9] (a ANPD trata o documento como orientação preliminar).
    - **Importância para o produto:** a diferença-chave é entregar uma prova, e não o titular [1]. Um registro central de uso faria da carteira a base de rastreio que ela promete evitar, e a deixaria fora da vedação legal da prova de idade.
2. **O que é:** nenhuma promessa de privacidade que o mecanismo escolhido não cumpra. Desvinculação forte e ZKP ficam como "ainda não", e "prova de idade" é divulgação seletiva de atributo assinado, e não ZKP. **Permanece.**
    - **Por que:** mdoc e SD-JWT não bastam para desvinculação forte [6], e o elemento seguro só assina com ECDSA P-256 [7]. A ANPD cita ZKP como exemplo, e não como obrigação [9].
    - **Importância para o produto:** o produto vende confiança a bancos e plataformas. Prometer o que a cripto não entrega vira risco perante a LGPD e o ECA Digital.
3. **O que é:** a prova se confere por padrões abertos até a AC Raiz da ICP-Brasil, sem formato ou protocolo proprietário. **Permanece.**
    - **Por que:** a presunção de veracidade vem da assinatura na ICP-Brasil [3], e o POTENTIAL só interoperou com padrões comuns aplicados com rigor [21]. O HAIP define esses formatos [4].
    - **Importância para o produto:** sem isso, o banco não aceita a prova como parte da verificação de identidade [10] ou integra carteira por carteira [12].

### Pontos em disputa

**1. Credencial em lote por verificador**

- **Ponto:** o lote entra, e para qual caso?
- **Minha resposta:** "faz", para a prova de idade; "ainda não", para a identidade no banco. O lote é condicionado a custo e a teste em aparelho simples.
- **Por que coloquei:** com SD-JWT, a assinatura e os identificadores de uma credencial reutilizada ligam os usos entre verificadores [6][18]. Uma credencial por verificador evita isso. O blueprint europeu usa prova de idade em lote e de uso único [22].
- **Importância para o produto:** a ANPD pede que a solução de idade não permita "a correlação entre acessos" [9]. Sem um mecanismo para isso, a prova de idade não cumpre a vedação, e é essa prova que a plataforma compra.
- **Resposta dos demais:** Marina: "ainda não" até haver custo e pagador. Rafael: "faz" só depois de teste em aparelho de até R$ 1.000. Caio: pede que se meça em celular simples.
- **Minha posição:** cedo em parte. Cedo o lote para a identidade no banco, o prazo e o custo (Marina), e aceito o teste como condição (Rafael, Caio). Não cedo que a prova de idade seja lançada sem mecanismo contra correlação (inegociáveis 1 e 2).
- **Proposta que eu assinaria:** "ainda não: lote para a identidade no banco". Para a prova de idade, o lote é o candidato a cumprir a vedação à rastreabilidade, e entra após estimativa de custo e teste em aparelho simples. Se o custo ou o teste o inviabilizarem, a prova de idade deixa de prometer "aceita pelo ECA Digital" sem parecer jurídico. A leitura de que a vedação alcança a correlação entre verificadores é minha, e o jurídico a confirma.

**2. Promessa de não rastreio**

- **Ponto:** o que a carteira promete sobre quem sabe onde ela foi usada.
- **Minha resposta:** "não é rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada" e "(ainda não) impede que emissor e serviços, juntos, rastreiem o titular".
- **Por que coloquei:** é o que o mecanismo cumpre [5][6][18].
- **Importância para o produto:** uma promessa falsa de privacidade é pior que nenhuma.
- **Resposta dos demais:** Marina mantém "ferramenta de rastreamento do titular" em "não é". Caio mantém "não deixa ninguém além do serviço saber". Rafael não trata.
- **Minha posição:** não cedo a promessa ampla (inegociáveis 1 e 2). Cedo a forma: aceito uma frase curta, desde que diga quem não rastreia.
- **Proposta que eu assinaria:** a frase da minha versão. Marina e Caio a adotam no lugar das deles.

**3. Histórico de compartilhamentos**

- **Ponto:** onde fica o histórico.
- **Minha resposta:** "faz", só no aparelho.
- **Por que coloquei:** histórico no aparelho dá controle ao titular. Histórico no servidor é registro de uso.
- **Importância para o produto:** protege o inegociável 1.
- **Resposta dos demais:** Caio: no aparelho. Rafael: no aparelho, atrás do desbloqueio. Marina adotou.
- **Minha posição:** acordo.
- **Proposta que eu assinaria:** a que está nas versões de Caio e Rafael.

**4. Verificador identificado**

- **Ponto:** "mostra quem pede" depende de saber quem é o verificador.
- **Minha resposta:** só aceita pedido de verificador identificado, com pedido assinado, e mostra quem pede.
- **Por que coloquei:** sem identificação, o nome na tela é falsificável (opinião da minha área). A pesquisa prévia lista o registro de verificadores no modelo europeu [24].
- **Importância para o produto:** fecha o golpe do pedido falso, que o Caio e o Rafael descrevem.
- **Resposta dos demais:** Rafael: mostra quem pede se estiver registrado, e avisa se não estiver. Caio: mostra quem pede. Marina: "transparente sobre quem pede".
- **Minha posição:** cedo em parte. Aceito o aviso para verificador não registrado. Peço que fique registrado que ainda não está definido quem governa a lista de verificadores no Brasil.
- **Proposta que eu assinaria:** a de Rafael. A questão de quem mantém o registro de verificadores fica anotada para a governança.

**5. Integridade do aparelho**

- **Ponto:** quando conferir a integridade do aparelho e do app.
- **Minha resposta:** no vínculo inicial e na renovação. Na apresentação, nenhuma chamada a terceiro.
- **Por que coloquei:** o token do Play Integrity é decifrado nos servidores do Google, e o backend envia o token a eles [19]. A cada apresentação, o Google saberia do uso.
- **Importância para o produto:** evita trocar a correlação pelo emissor pela correlação pelo fornecedor da plataforma (inegociável 1).
- **Resposta dos demais:** Rafael: "como sinal", sem dizer quando. Caio e Marina não tratam.
- **Minha posição:** cedo em parte. A checagem é da área do Rafael. Não cedo um terceiro no caminho de cada uso. A página do Google não descreve verificação só local [19], então não sei se a alternativa que propus existe. Isso é dele confirmar.
- **Proposta que eu assinaria:** checagem no vínculo e na renovação. Na apresentação, o Rafael diz se há checagem local; se não houver, registramos a decisão e o risco.

**6. Assinatura de documentos**

- **Ponto:** "ainda não" ou "não é"?
- **Minha resposta:** na rodada 1, cedi para "ainda não". Agora, a Marina decidiu "não é".
- **Por que coloquei:** assinatura qualificada é outro uso do certificado, com outras regras [16].
- **Importância para o produto:** baixa no começo.
- **Resposta dos demais:** Marina: "não é". Caio e Rafael não tratam.
- **Minha posição:** cedo. É escopo e decisão da PO.
- **Proposta que eu assinaria:** "Não é: assinador de documentos".

**7. Presencial sem internet**

- **Ponto:** entra agora?
- **Minha resposta:** "ainda não".
- **Por que coloquei:** os dois primeiros casos são remotos [20].
- **Importância para o produto:** concentra o esforço.
- **Resposta dos demais:** Marina e Rafael: "ainda não", sem fechar a porta. Caio cedeu a sequência.
- **Minha posição:** acordo.
- **Proposta que eu assinaria:** "Não faz (ainda não): apresentação presencial sem internet; quando entrar, pela ISO 18013-5".

**8. Inclusão e acessibilidade**

- **Ponto:** restrição fora do ranking, ou categoria no ranking.
- **Minha resposta:** restrição.
- **Por que coloquei:** é obrigação legal [17].
- **Importância para o produto:** ela nunca perde uma votação.
- **Resposta dos demais:** Marina: restrição. Caio: condição de lançamento, e a tabela também para o voto. Rafael: categoria em 8.
- **Minha posição:** cedo. É da UX e da PO. Não toca inegociável meu.
- **Proposta que eu assinaria:** a de Marina e Caio: restrição de lançamento, com o teste de cinco pessoas que o Caio propõe. Se a tabela precisar de um número para o voto, ele fica com o Caio.

**9. Objetivos de negócio**

- **Ponto:** quais são os três.
- **Minha resposta:** assino os da Marina.
- **Por que coloquei:** os três decorrem da diferença-chave [1].
- **Importância para o produto:** orientam a arquitetura.
- **Resposta dos demais:** Marina propõe (1) banco, (2) idade, (3) menos dado e controle do titular. Caio mantém a inclusão como objetivo. Rafael aceitou a versão da Marina e da minha para o 2.
- **Minha posição:** cedo.
- **Proposta que eu assinaria:** os de Marina, com uma precisão no objetivo 1: a assinatura sob a ICP-Brasil gera presunção de veracidade [3], mas quem decide se a prova cumpre a Res. CMN 4.753 é o banco [10]. A inclusão (Caio) fica como restrição de lançamento e métrica, como a Marina propõe.

**10. Ordem dos trade-offs**

- **Ponto:** privacidade além do mínimo contra interoperabilidade.
- **Minha resposta:** na rodada 1, privacidade 6 e interoperabilidade 5.
- **Por que coloquei:** prefiro aceitar menos formatos a adotar um que permita rastrear [6][18].
- **Importância para o produto:** a ordem diz o que perde numa colisão.
- **Resposta dos demais:** Marina: interoperabilidade 7, privacidade além do mínimo 5. Rafael: privacidade 7, interoperabilidade 4. Caio: privacidade 4, interoperabilidade 3.
- **Minha posição:** cedo. Com o mínimo de privacidade como restrição, o que resta em "privacidade além do mínimo" é a desvinculação forte, que já está em "ainda não". Subir esse item no ranking não compra nada agora. A interoperabilidade já decide a adoção.
- **Proposta que eu assinaria:** segurança 7, interoperabilidade 6, privacidade além do mínimo 5. O restante, como na minha versão.

### Pontos de acordo

- Carteira de identidade digital no celular, controlada pelo titular [1][2]. Ancorada na ICP-Brasil, verificável até a AC Raiz [3].
- Não é documento oficial nem substituto da CIN, não é emissora de identidade, não é base de biometria nem validação facial remota [2][11][15].
- Foto, selfie e biometria não saem do aparelho.
- Pedido separado em obrigatório e opcional, opcionais desmarcados, explicação em linguagem simples.
- Chave presa ao hardware, sem cópia, sem fallback por senha, SMS ou e-mail.
- Biometria forte ou, sem ela, bloqueio de tela de força mínima [14].
- O verificador não consulta o emissor a cada uso [5].
- Histórico só no aparelho.
- Resultado claro para o verificador.
- Presencial sem internet fica para depois.
- ZKP e desvinculação forte ficam para depois [6][7].
- Conformidade legal, acessibilidade e inclusão são restrições.

## Posição e convergência

- **Cedo:** "não é assinador"; presencial para depois; os objetivos da Marina; interoperabilidade acima de privacidade além do mínimo; inclusão como restrição; lote para a identidade no banco; opcionais desmarcados.
- **Cedo em parte:** verificador identificado, com aviso para não registrado; integridade do aparelho só no vínculo e na renovação, até o Rafael confirmar.
- **Não cedo:** a prova de idade sem mecanismo contra correlação (inegociáveis 1 e 2); promessa ampla de não rastreio; registro de uso fora do aparelho; formato proprietário.
- **O que mudou na versão:** "não é assinador"; lote só para a prova de idade, com condição; fallback fraco em "nunca"; linguagem simples e opcionais desmarcados; vínculo resistente a injeção; resultado claro com "válido" definido; objetivos da Marina; ordem dos trade-offs.

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho) [1]

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| Grupo | É | Não é | Faz | Não faz |
|---|---|---|---|---|
| Confiança e normas | Carteira de identidade digital no celular, de credenciais verificáveis (emissor, titular e verificador), controlada pelo titular [1][2]. Ancorada na cadeia da ICP-Brasil, que dá presunção de veracidade ao que é assinado [3]. Sem dependência de serviço de terceiro a cada uso: a apresentação não chama nenhum terceiro (ver nota) [19] | Emissora de identidade: quem confirma e emite é a AR, o PSBio e a AC [2]. Documento oficial de identificação, como a CIN, com a qual convive [15]. Assinador de documentos [16] | Recebe credenciais assinadas sob a cadeia ICP-Brasil [2]. Permite ao verificador conferir a assinatura até a AC Raiz e a revogação por lista de status [2][5]. Só aceita pedido de verificador identificado, mostra ao titular quem pede e avisa quando o verificador não está registrado [24]. Dá ao verificador remoto, inclusive sem equipe técnica, um resultado de válido ou inválido (ver nota) | **(nunca)** Avisa o emissor a cada apresentação [5] |
| Privacidade | Minimizadora de dados por padrão (privacy by design: a privacidade vem do desenho) [1][9][11] | Base biométrica: não guarda biometria fora do aparelho [2][11]. Validação facial remota [1]. Rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada [5] | Separa o pedido em obrigatório e opcional, deixa os opcionais desmarcados e explica em linguagem simples o que vai sair [2]. Entrega só o dado ou a prova pedida, por divulgação seletiva (revelar só alguns campos assinados) [8]. Prova um atributo, como "maior de 18", sem revelar a identidade [9]. Mostra ao titular o histórico de compartilhamentos, guardado só no aparelho. Para a prova de idade, emite credenciais em lote, uma por verificador, para dificultar o cruzamento entre verificadores [9][22] (condição: custo e teste em aparelho simples) | **(nunca)** Envia foto, scan facial ou biometria ao verificador [2]. **(nunca)** Guarda registro de uso fora do aparelho. **(ainda não)** Impede que emissor e serviços, juntos, rastreiem o titular (desvinculação forte): mdoc e SD-JWT não a garantem, e o elemento seguro limita a cripto de ZKP [6][7][18]. **(ainda não)** Emite credenciais em lote para a identidade no banco |
| Arquitetura e ciclo de vida | Baseada em padrões abertos de formato e apresentação (SD-JWT VC, mdoc, OpenID4VP) [4]. Independente de uma blockchain específica [13] | Solução proprietária que prende o verificador a um fornecedor [12]. Ledger de dados pessoais [13] | Destrava a chave presa ao hardware por biometria forte local ou, sem ela, por bloqueio de tela com força mínima [14]. Deixa a captura do vínculo inicial ao PSBio ou à AR; a proteção dessa captura é deles, com o Dev [23]. Refaz o vínculo inicial na renovação, na troca de aparelho e na recuperação [2] | **(nunca)** Copia a chave da credencial para a nuvem ou para outro aparelho [1][14]. **(nunca)** Aceita senha, SMS ou e-mail que pule a biometria ou o bloqueio de tela. **(nunca)** Compara o rosto com o cadastro fora do vínculo inicial e da renovação [2]. **(nunca)** Chama terceiro a cada apresentação [19]. **(ainda não)** Apresenta presencialmente sem internet; quando entrar, pela ISO 18013-5 [20] |

Notas:

- **Termo.** "Prova de idade" é divulgação seletiva de um atributo assinado, e não prova de conhecimento zero (ZKP) [6].
- **"Válido".** Quer dizer: a assinatura confere até a AC Raiz, a credencial não foi revogada e a prova está ligada à chave do aparelho. Não quer dizer que a pessoa diante do verificador é a descrita.
- **Credencial em lote.** O HAIP recomenda o lote quando o emissor o oferece, mas não exige uso único [4]. O uso único por verificador é hipótese minha, com custo de mais emissões e mais gestão de status, a estimar. A ANPD veda a rastreabilidade e a correlação entre acessos na aferição de idade [9]; a leitura de que isso alcança o cruzamento entre verificadores é minha, e o jurídico a confirma.
- **Terceiro a cada uso.** A consequência de arquitetura: nenhuma chamada a terceiro a cada apresentação, para que o fornecedor da plataforma não saiba de cada uso [19]. A checagem de integridade do aparelho, acessibilidade e compatibilidade com celular simples ficam com o PSBio, o Dev e a UX.
- **Restrições legais.** O uso dos dados do titular para outra finalidade e as demais restrições legais são definidos pela PO. A arquitetura sustenta só a minimização e a não correlação.
- **Verificador identificado.** Exige pedido assinado por verificador conhecido (opinião da minha área). Quem mantém o registro de verificadores no Brasil não está definido. O mecanismo será escolhido no perfil HAIP [4].
- **Ponte X.509 e credencial verificável.** Continua sem padrão definido. **Hipótese:** a AC credenciada emite a credencial com chave sob a cadeia ICP-Brasil.

### Objetivos

1. Dar ao banco uma prova de identidade assinada sob a ICP-Brasil, com presunção de veracidade [3]. A frase sobre a Res. CMN 4.753 fica com a PO. Medida a definir pela PO.
2. Dar às plataformas uma prova de idade aceita pelo ECA Digital, sem expor a identidade do usuário [9]. Medida a definir pela PO.
3. Fazer o verificador receber e guardar menos dado sensível, com o titular escolhendo o que entrega [9][11]. Medida a definir pela PO.

Descartados: "ser aceita por qualquer verificador por padrões abertos", "adotar ZKP" e "usar a ICP-Brasil" são meios. A inclusão é restrição de lançamento, definida pela PO e pela UX.

### Trade-offs

**Restrições, fora do ranking:** conformidade legal (valor jurídico ICP-Brasil, LGPD, ECA Digital, Res. CMN 4.753), que a PO define [3][9][10][11]; acessibilidade e inclusão, que a PO e a UX definem [17]; mínimo de privacidade, que a arquitetura sustenta: biometria não sai do aparelho, emissor não é consultado no uso, não há registro de uso fora do aparelho [2][5].

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança (da chave, do vínculo, da assinatura e contra pedido falso) | 7 |
| Interoperabilidade por padrões abertos [4][12][21] | 6 |
| Privacidade além do mínimo (desvinculação entre verificadores) [6][18] | 5 |
| Usabilidade | 4 |
| Compatibilidade com aparelhos simples | 3 |
| Escalabilidade | 2 |
| Funcionamento offline | 1 |

#### Por que essa ordem

- **Segurança em primeiro.** Se a chave vaza ou o vínculo falha, a prova não vale, e a privacidade também cai. Inclui a defesa contra o golpe: verificador identificado e pedido assinado.
- **Interoperabilidade antes de privacidade além do mínimo.** O mínimo já é restrição. O que sobra é a desvinculação forte, que fica em "ainda não" [6][7]. Sem verificadores, ninguém abre a carteira [12][21].
- **Usabilidade e compatibilidade.** Fora da minha área; a ordem fina fica com UX, Dev e PO.
- **Escalabilidade e offline por último.** A lista de status já tira o emissor do caminho de cada uso [5]. O presencial vem depois [20].
- **Fora do meu voto.** "Entrega rápida" (Marina) e "recuperação" (Rafael) não entram, por serem de outra área.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Categoria, diferença-chave, chave presa ao hardware | Inegociáveis, Versão remontada |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Vínculo com AR, PSBio e AC; obrigatório e opcional; biometria não circula; recuperação refaz o vínculo | Pontos de acordo, Versão remontada |
| 3 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Atividade 1 | Declarações assinadas na ICP-Brasil presumem-se verdadeiras | Inegociável 3, Ponto 9, Objetivos |
| 4 | [OpenID Foundation, HAIP 1.0 Final](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns; emissão em lote quando o emissor a oferece | Inegociável 3, Notas, Versão remontada |
| 5 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação por lista, sem consultar o emissor a cada uso | Inegociável 1, Versão remontada |
| 6 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Críticas, Inegociável 2, Pontos 1 e 2 |
| 7 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros só com ECDSA P-256 limitam ZKP | Inegociável 2, Ponto 10 |
| 8 | [IETF, RFC 9901 (SD-JWT)](https://rfc-editor.org/rfc/rfc9901.html) | 2025 | Pesquisa prévia | Divulgação seletiva com vínculo de chave | Versão remontada |
| 9 | [ANPD, Mecanismos confiáveis de aferição de idade: orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf), p. 16 a 18 | 2026 | Pesquisa prévia, aberta nesta rodada | Garantias mínimas do art. 24 do Decreto: minimização, uso secundário vedado, rastreabilidade vedada, sem "correlação entre acessos". Cita credenciais verificáveis e ZKP como exemplo, e não como obrigação. O documento é preliminar | Críticas, Inegociáveis 1 e 2, Pontos 1 e 9, Versão remontada |
| 10 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | Obrigação de verificar a identidade na abertura de conta; o banco responde | Inegociável 3, Ponto 9, Trade-offs |
| 11 | [ANPD, Nota Técnica 23/2025](https://www.gov.br/anpd/pt-br/acesso-a-informacao/participacao-social/outras-acoes/ts-01-2025/nota-tecnica-no-23-2025-con1-cgn-anpd.pdf) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível | Pontos de acordo, Versão remontada |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Inegociável 3, Trade-offs |
| 13 | [Biometric Update, Bhutan migra para Ethereum](https://www.biometricupdate.com/202510/bhutan-begins-migrating-self-sovereign-digital-id-to-ethereum) | 2025 | Pesquisa prévia | Troca de ledger; só provas vão para a cadeia | Versão remontada |
| 14 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Só biometria forte libera chaves; sem ela, vale o bloqueio de tela | Pontos de acordo, Versão remontada |
| 15 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | A CIN é o documento oficial | Pontos de acordo, Versão remontada |
| 16 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Regras da assinatura eletrônica qualificada, outro uso da ICP-Brasil | Ponto 6, Versão remontada |
| 17 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | Elogios, Ponto 8, Trade-offs |
| 18 | [RWC 2025, Cryptographers' feedback on the ARF](https://iacr.org/submit/files/slides/2025/rwc/rwc2025/95/95_slides.pdf) | 2025 | Pesquisa prévia | O ARF não garante desvinculação; risco de rastreio entre emissor e verificador | Críticas, Inegociável 1, Pontos 1 e 2 |
| 19 | [Android Developers, Play Integrity: standard requests](https://developer.android.com/google/play/integrity/standard) | 2026 | Pesquisa nova (rodada 1) e conferida de novo nesta rodada | O backend envia o token a um servidor do Google, que o decifra e verifica. A página não descreve verificação só local. Documento do fornecedor | Críticas, Ponto 5, Versão remontada |
| 20 | [NIST, Verifiable digital credential presentment](https://www.nist.gov/blogs/cybersecurity-insights/verifiable-digital-credential-presentment) e [ISO 18013-5](https://www.iso.org/standard/69084.html) | 2021-2025 | Pesquisa prévia | Apresentação presencial do mdoc por QR, BLE ou NFC | Ponto 7, Versão remontada |
| 21 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Interoperar exigiu padrões comuns aplicados com rigor | Inegociável 3, Trade-offs |
| 22 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia (seção 2) | Prova de idade em lote, de uso único, sem vincular uma transação a outra. Não reabri a página nesta rodada | Críticas, Ponto 1, Versão remontada |
| 23 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia (seção 4) | Ataque que injeta imagem ou vídeo no canal de captura; teste de anti-spoofing no vínculo inicial. Não abri o texto | Elogios (Rafael), Versão remontada |
| 24 | [EUR-Lex, Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng/pdf) | 2025 | Pesquisa prévia (seção 4) | Registro de partes verificadoras (relying parties) no modelo europeu. Não abri o texto; só a descrição da pesquisa prévia | Elogios (Rafael), Ponto 4, Versão remontada |
