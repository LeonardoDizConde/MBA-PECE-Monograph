# Atividade 2: crítica, defesa e negociação, rodada 1 (Marina Quintela Saraiva, PO, pilar de negócio)

## Elogios e críticas aos demais

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- O "histórico de com quem compartilhou e quando" é barato e dá ao titular um motivo concreto para confiar. A fonte dele confirma que, na Europa, o usuário tem de conseguir rastrear as próprias ações na carteira [9].
- Os testes rápidos com cinco pessoas de um CRAS transformam as hipóteses de inclusão em algo que se mede. É o tipo de evidência que eu peço antes de decidir.
- "Deixa os opcionais desmarcados por padrão" resolve melhor do que a minha versão o problema do "aceitar tudo" [1].

**Críticas**

- A segurança no nível 4, abaixo da usabilidade, tira do produto o que o banco compra. Os bancos concentram cerca de 60% das tentativas de fraude [5]: uma prova fraudável não tem comprador.
- Os três objetivos não dizem quem paga nem como medir. O objetivo 1 põe o pequeno comerciante como verificador, mas a fonte dele mostra que, na Europa, micro e pequenas empresas ficam isentas da obrigação de aceitar a carteira [9]: é o verificador com menos motivo para aderir.
- O objetivo 3 (adoção por quem tem pouco letramento ou deficiência) mistura uma obrigação legal, a acessibilidade [12], com uma hipótese de adoção. A obrigação é restrição; a hipótese é métrica.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- O objetivo 1 é o mais próximo do valor de negócio: prova com valor jurídico que cumpre a verificação exigida por norma, sem guardar documento e selfie [3][18].
- A separação entre "nunca" e "ainda não" na desvinculação forte é honesta e me ajuda a não prometer o que não sei entregar [11].
- O cuidado com o termo ("prova de idade" é divulgação seletiva, não ZKP) evita uma promessa de venda errada.

**Críticas**

- Põe a conformidade normativa como item de trade-off (nível 7). Lei não se troca por outra coisa: precisa sair do ranking e entrar como restrição [3][4][12].
- A credencial em lote por verificador entra em "faz" sem dono do custo. Mais emissões custam ao emissor, e ninguém disse quem paga (opinião da minha área).
- O objetivo 3 (aceita por qualquer verificador sem integração) é condição de adoção e não tem medida. Cabe como métrica do objetivo 1 e do objetivo 2.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- O "não faz" do fallback por SMS ou e-mail fecha o caminho mais fraco da fraude, que é o que o banco compraria [5].
- A compatibilidade com celular simples como categoria própria de trade-off é um ganho: sem ela, o funil do banco perde gente no primeiro passo [17].
- A divergência com a carteira italiana sobre backup fica registrada como pergunta, sem virar decisão. Esse é o tratamento certo.

**Críticas**

- A apresentação presencial sem internet vai em "faz" e vira o objetivo 3. Os dois primeiros casos pagos, abertura de conta e prova de idade, acontecem on-line [3][4]. O presencial é ampliação, não MVP.
- O objetivo 3 ("chegar a aparelhos de todos os preços, presencial e a distância") descreve alcance técnico, e não resultado de negócio. Falta saber quem ganha e como medir.
- A pergunta "a prova atende à Res. CMN 4.753 e ao ECA Digital?" é minha e está certa. A resposta: a resolução exige que o banco verifique e valide a identidade e deixa a responsabilidade com ele [3], e a prova de idade depende de uma orientação ainda preliminar [4][15].

## Defesa e negociação

### Inegociáveis

1. **O que é:** o MVP começa pelos dois casos em que há quem pague e obrigação legal com prazo: abertura de conta (banco) e prova de idade (plataforma sujeita ao ECA Digital), pelo canal remoto.
    - **Por que:** produto de vários lados sem verificador pagante não decola. No Butão, os bancos foram os primeiros a adotar [8], e na Europa o custo de integração recai sobre quem verifica [6]. A obrigação legal cria a demanda [3][4].
    - **Importância para o produto:** sem um primeiro cliente que pague, não há carteira em uso, e o titular não tem onde usá-la.
2. **O que é:** obrigação legal é restrição, e não categoria de trade-off nem objetivo. Isso vale para a LGPD, o ECA Digital, a Res. CMN 4.753 e a acessibilidade da LBI.
    - **Por que:** é princípio do meu perfil separar obrigação de preferência. O que a lei exige não se troca por usabilidade nem por velocidade [3][4][10][12].
    - **Importância para o produto:** se a conformidade entra no ranking, ela pode perder a votação, e um produto fora da lei não é vendável a banco.
3. **O que é:** cada objetivo diz quem ganha e como se mede.
    - **Por que:** sem medida, não sei se deu certo nem consigo priorizar o backlog (opinião da minha área, a partir do Scrum Guide: o Product Goal precisa ser mensurável na prática).
    - **Importância para o produto:** é o que permite mostrar resultado ao banco e à plataforma que pagam.

### Pontos em disputa

**1. Verificação presencial e offline**

- **Ponto:** o presencial sem internet (QR, BLE) entra agora ou depois?
- **Minha resposta:** "ainda não faz".
- **Por que coloquei:** os dois primeiros casos pagos são on-line [3][4]. Cada canal a mais atrasa a primeira entrega.
- **Importância para o produto:** provar valor cedo com quem paga.
- **Resposta dos demais:** Rafael: "faz" e objetivo 3, com custo baixo pelo padrão mdoc. Helena: offline por último (nível 1), "pode vir depois". Caio: verificador leigo no balcão, com resultado válido ou inválido.
- **Minha posição:** cedo em parte. Aceito que o formato escolhido não impeça o presencial depois. Não aceito o presencial no MVP nem como objetivo (inegociável 1).
- **Proposta que eu assinaria:** "ainda não faz: verificação presencial sem internet"; requisito técnico de que o formato a permita depois; offline como categoria baixa no trade-off.

**2. Objetivos de negócio**

- **Ponto:** quais são os três objetivos.
- **Minha resposta:** abertura de conta, prova de idade e menos dado sensível no verificador, cada um com medida.
- **Por que coloquei:** são os resultados que alguém paga para ter [3][4][10].
- **Importância para o produto:** orientam a venda e o backlog.
- **Resposta dos demais:** Caio: confiança do serviço, controle do titular e inclusão. Helena: prova com valor jurídico, menos dado pessoal e aceitação sem integração. Rafael: menos fraude, prova assinada sem guardar selfie e alcance em todos os aparelhos.
- **Minha posição:** cedo em parte. Junto o controle do titular (Caio) ao meu objetivo 3, e a aceitação sem integração (Helena) entra como medida. Mantenho medida e pagador em cada objetivo (inegociável 3), e a inclusão como restrição (inegociável 2).
- **Proposta que eu assinaria:** (1) prova de identidade que cumpre a Res. CMN 4.753 com menos fraude, para o banco; (2) prova de idade aceita pelo ECA Digital sem expor a identidade, para a plataforma; (3) menos dado sensível com o verificador e controle do titular sobre o que entrega.

**3. Conformidade e acessibilidade no trade-off**

- **Ponto:** entram no ranking ou ficam fora, como restrição?
- **Minha resposta:** fora, como restrição.
- **Por que coloquei:** obrigação com lei não é escolha [3][4][12].
- **Importância para o produto:** garante que a acessibilidade e a conformidade nunca percam uma votação.
- **Resposta dos demais:** Helena: conformidade 7 e acessibilidade 4. Caio: acessibilidade 7, no topo.
- **Minha posição:** não cedo (inegociável 2). A proposta dá a Caio e a Helena mais do que o ranking dá: as duas viram piso.
- **Proposta que eu assinaria:** a tabela ordena só o que é escolha; abaixo dela, a linha "Restrições, fora do ranking: LGPD, ECA Digital, Res. CMN 4.753 e acessibilidade (LBI)".

**4. Posição da segurança**

- **Ponto:** a segurança fica no topo?
- **Minha resposta:** topo.
- **Por que coloquei:** é o que o banco compra; os bancos concentram cerca de 60% das tentativas de fraude [5].
- **Importância para o produto:** prova fraudável não tem valor de venda.
- **Resposta dos demais:** Helena e Rafael: topo (8). Caio: 4, abaixo da usabilidade, porque o golpe chega pela pessoa.
- **Minha posição:** não cedo (inegociável 1: sem segurança, o banco não compra). Concordo com o Caio que o golpe por engenharia social é segurança também.
- **Proposta que eu assinaria:** segurança no topo, definida como "contra fraude, inclusive a que chega pela pessoa", com usabilidade logo abaixo da integração do verificador.

**5. Privacidade e compatibilidade com celular simples no ranking**

- **Ponto:** qual peso dar à privacidade e ao celular simples.
- **Minha resposta:** privacidade além do mínimo em 4; celular simples não estava na lista.
- **Por que coloquei:** o mínimo de privacidade já está nos "nunca" do quadro [2]; ir além tem custo técnico em aberto [11].
- **Importância para o produto:** não atrasar o MVP por uma promessa que ainda não se entrega.
- **Resposta dos demais:** privacidade 5 (Caio), 6 (Helena) e 7 (Rafael). Celular simples: 6 (Rafael), "usável em celular simples" (Caio).
- **Minha posição:** cedo. Subo a privacidade para 5 e incluo a compatibilidade com celular simples em 4: perder titular no primeiro passo derruba a conversão que o banco mede [17].
- **Proposta que eu assinaria:** a ordem da minha versão remontada.

**6. Interoperabilidade e integração do verificador**

- **Ponto:** "facilidade de integração para o verificador" (eu) ou "interoperabilidade por padrões abertos" (Helena, Rafael, Caio)?
- **Minha resposta:** integração do verificador em 6, mais interoperabilidade internacional em 2.
- **Por que coloquei:** o custo de integrar carteira por carteira trava a adoção [6][7].
- **Importância para o produto:** sem verificador, ninguém abre a carteira.
- **Resposta dos demais:** os três falam em padrões abertos, que é o meio técnico para o mesmo fim [20].
- **Minha posição:** cedo no nome. Junto as duas e tiro a internacional, que só eu tinha.
- **Proposta que eu assinaria:** "Integração do verificador por padrões abertos", no segundo nível mais alto.

**7. Assinatura de documentos**

- **Ponto:** "ainda não faz" (eu) ou "não é assinador" (Helena)?
- **Minha resposta:** ainda não assina.
- **Por que coloquei:** queria deixar a porta aberta para outro mercado [14].
- **Importância para o produto:** baixa no MVP.
- **Resposta dos demais:** Helena: não é assinador, é outro uso da ICP-Brasil [14].
- **Minha posição:** cedo. Não há pagador nem obrigação que justifique a porta aberta agora.
- **Proposta que eu assinaria:** "não é: assinador de documentos".

**8. Credencial em lote por verificador**

- **Ponto:** entra em "faz"?
- **Minha resposta:** não estava na versão.
- **Por que coloquei:** a viabilidade é técnica, mas o custo de emissão em lote é de negócio [16].
- **Importância para o produto:** custo recorrente para o emissor, sem pagador definido.
- **Resposta dos demais:** Helena: "faz", como proposta dela. Caio: "não deixa ninguém além do serviço saber onde a pessoa usou a carteira".
- **Minha posição:** cedo em parte. A técnica é da Helena. Peço que fique em "ainda não" até haver estimativa de custo e de quem o paga.
- **Proposta que eu assinaria:** "ainda não faz: emite credenciais em lote para uso único por verificador".

### Pontos de acordo

- Carteira de identidade digital no celular, controlada pelo titular, ancorada na ICP-Brasil e em padrões abertos.
- Não é documento oficial nem substituto da CIN; não é emissor de identidade; não é base central de biometria nem validação facial remota.
- Mostra o pedido em obrigatório e opcional e entrega só o dado ou a prova necessária.
- Nunca envia foto ou biometria; nunca compara o rosto a cada uso; nunca recupera por SMS ou e-mail sem refazer o vínculo inicial.
- O verificador confere a revogação sem consultar o emissor a cada uso.
- ZKP desvinculável fica para depois, e o termo "prova de idade" quer dizer divulgação seletiva.
- Escalabilidade é a categoria de menor peso para os quatro.

## Posição e convergência

- **Cedo:** histórico de compartilhamentos e opcionais desmarcados (Caio); "não é assinador" e "não é emissor" (Helena e Caio); celular simples no ranking e privacidade acima (Rafael e Helena); interoperabilidade como "integração por padrões abertos".
- **Cedo em parte:** o presencial sai do MVP, mas o formato não pode impedi-lo; a credencial em lote fica em "ainda não" até haver custo estimado.
- **Não cedo:** o MVP começa por banco e por prova de idade on-line (inegociável 1); obrigação legal fica fora do ranking (inegociável 2); objetivo sem medida não entra (inegociável 3).
- **Mudou na remontada:** o quadro ganha seis itens dos colegas; o objetivo 3 inclui o controle do titular; o trade-off passa a ter oito categorias, com a internacional retirada.

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho) [1]

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| Tema | É | Não é | Faz | Não faz |
|---|---|---|---|---|
| Natureza | Carteira de identidade digital no celular [1]; controlada pelo titular [2] | Documento oficial nem substituto da CIN [13]; emissor de identidade [2]; assinador de documentos [14]; carteira de pagamentos | Guarda credenciais assinadas por emissores da ICP-Brasil [2] | **(ainda não)** Faz verificação presencial sem internet, por QR ou BLE (hipótese de escopo) |
| Confiança | Ancorada na ICP-Brasil [18]; baseada em padrões abertos [20] | Base central de biometria [10]; serviço de validação facial remota [1] | Permite ao verificador validar a prova até a AC Raiz [2]; permite conferir a revogação sem consultar o emissor a cada uso [19]; aceita o bloqueio de tela no celular sem biometria forte [1] | **(nunca)** Refaz a comparação facial a cada uso [2]; **(nunca)** recupera a carteira sem refazer o vínculo inicial, nem por SMS ou e-mail [2] |
| Dados e privacidade | Transparente sobre quem pede e o que pede [2][21] | Ferramenta de rastreamento do titular [11] | Mostra o pedido separado em obrigatório e opcional [2]; deixa os opcionais desmarcados por padrão; entrega só o dado ou a prova pedida [2]; confirma o titular no próprio aparelho [1]; mostra ao titular com quem compartilhou e quando [9] | **(nunca)** Envia foto, selfie ou biometria ao verificador [2][10]; **(nunca)** compartilha um opcional sem a escolha do titular [2]; **(nunca)** usa os dados do titular para outra finalidade [21][22]; **(ainda não)** garante desvinculação forte nem emite credencial em lote por verificador [11][16] |
| Mercado e escopo | Produto de três lados: titular, emissor e verificador [6]; gratuito para o titular (hipótese, como na Europa [9]); acessível e compatível com celular simples [12][17] | Fornecedor de KYC completo [3]; plataforma genérica sem verificador definido | Atende a abertura de conta como primeiro caso [3][8]; atende à prova de idade do ECA Digital [4][16] | **(nunca)** Decide pelo banco se a conta é aberta [3] |

#### Anotações para a discussão

- **Não é substituto da CIN.** A CIN é o documento oficial [13]. O nosso espaço é a prova mínima e assinada, o que a CIN hoje não entrega [1].
- **Não é fornecedor de KYC completo.** A análise de risco e de lavagem fica com o banco, que responde pela abertura [3].
- **Gratuito para o titular é hipótese.** Na Europa, a carteira tem de ser gratuita para as pessoas [9]. Quem paga é quem tem a obrigação de verificar; o modelo de cobrança segue aberto.
- **Presencial fica para depois.** Os dois primeiros casos são on-line. O formato escolhido não pode impedir o presencial mais tarde (decisão técnica da Arquiteta e do Dev).
- **Lote por verificador.** Fica em "ainda não" até haver estimativa do custo de emissão e de quem o paga [16].

### Objetivos

1. Dar ao banco uma prova de identidade que cumpre a Res. CMN 4.753 com menos fraude e menos custo do que o cadastro com documento e selfie [3][5]. Medida: conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual.
2. Dar às plataformas uma prova de idade aceita pelo ECA Digital, sem expor a identidade do usuário [4][15]. Medida: número de plataformas integradas no primeiro ano, sem integração carteira a carteira.
3. Fazer o verificador receber e guardar menos dado sensível, com o titular escolhendo o que entrega [2][10]. Medida: campos recebidos por verificação, comparados ao cadastro atual, e taxa de opcionais recusados.

**Descartados na releitura:**

- "Ganhar verificadores" e "ser aceita sem integração": são condições e métricas dos objetivos 1 e 2.
- "Ser adotada por quem tem pouco letramento ou deficiência": a acessibilidade é obrigação [12]; a adoção nesse público é métrica a testar.
- "Usar prova de conhecimento zero" e "funcionar offline": são meios técnicos.

### Trade-offs

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança contra fraude, inclusive a que chega pela pessoa [5] | 8 |
| Integração do verificador por padrões abertos [6][7][20] | 7 |
| Usabilidade (inclui entender o que se compartilha) | 6 |
| Privacidade além do mínimo legal [11] | 5 |
| Compatibilidade com celular simples [17] | 4 |
| Entrega rápida (tempo até o mercado) | 3 |
| Funcionamento offline na apresentação presencial | 2 |
| Escalabilidade | 1 |

**Restrições, fora do ranking:** LGPD, ECA Digital, Res. CMN 4.753 e acessibilidade (LBI) [3][4][10][12]. São obrigações legais, e não trocas.

#### Por que esta ordem

- **Segurança (8).** É o que o banco compra; os bancos concentram cerca de 60% das tentativas de fraude [5].
- **Integração do verificador (7).** Sem verificador, ninguém abre a carteira; integrar carteira por carteira trava a adoção [6][7].
- **Usabilidade (6).** Cada passo a mais derruba a conversão do funil do banco (experiência própria).
- **Privacidade além do mínimo (5).** O mínimo já está nos "nunca"; ir além tem custo técnico em aberto [11].
- **Celular simples (4).** Quem não consegue instalar sai do funil no primeiro passo [17].
- **Entrega rápida (3).** Provar valor cedo, mas não à custa do que vem acima.
- **Offline (2) e escalabilidade (1).** Vêm depois dos primeiros verificadores on-line.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Carteira no celular; bloqueio de tela sem biometria forte; CIN mostra mais do que o necessário | Quadro, anotações |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Titular decide; obrigatório e opcional; biometria só no vínculo; recuperação refaz o vínculo | Disputas, quadro, objetivo 3 |
| 3 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) e [Res. BCB 5.218/2025](https://www.normasbrasil.com.br/norma/resolucao-5218-2025_478673.html) | 2019-2025 | Pesquisa prévia | O banco verifica a identidade e responde pela abertura | Críticas, inegociáveis, quadro, objetivo 1, restrições |
| 4 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Demanda por prova de idade confiável; orientação preliminar. Nesta rodada o PDF não abriu, então não conferi o que a Helena atribui a ele | Inegociáveis, quadro, objetivo 2, restrições |
| 5 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Pesquisa nova (via visão do produto) | Cerca de 60% das tentativas em bancos e financeiras | Críticas, disputa 4, objetivo 1, trade-offs |
| 6 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Inegociáveis, disputa 6, quadro, trade-offs |
| 7 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta em 13 países, só com padrões comuns aplicados com rigor | Disputa 6, trade-offs |
| 8 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Bancos foram os primeiros verificadores no Butão | Inegociáveis, quadro |
| 9 | [Freshfields, The EUDI Wallet is coming](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/the-eudi-wallet-is-coming-what-businesses-need-to-know-102mvuy) | 2026 | Pesquisa nova (conferi a fonte do Caio) | Carteira gratuita para as pessoas; o usuário rastreia as próprias ações; micro e pequenas empresas isentas da obrigação de aceitar. Não fala em painel de histórico nem em custo para o verificador | Críticas ao Caio, quadro, anotações |
| 10 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado sensível (LGPD, art. 11) | Inegociáveis, quadro, objetivo 3, restrições |
| 11 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | Formatos atuais podem não garantir desvinculação | Elogios à Helena, disputa 5, quadro, trade-offs |
| 12 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | Críticas, inegociáveis, quadro, restrições |
| 13 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | CIN como documento oficial | Quadro, anotações |
| 14 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Assinatura eletrônica é outro uso e outro mercado | Disputa 7, quadro |
| 15 | [MJ, Minuta de guia orientativo de aferição de idade](https://www.gov.br/mj/pt-br/assuntos/noticias/eca-digital-impulsiona-debate-sobre-credenciais-verificaveis-para-protecao-on-line-de-criancas-e-adolescentes/GuiaOrientativoMecanismosdeAferiodeIdade.pdf) | 2025 | Pesquisa prévia | Cita credenciais verificáveis; ainda é minuta | Críticas ao Rafael, objetivo 2 |
| 16 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade; provas de uso único criam custo de emissão em lote | Disputa 8, quadro, anotações |
| 17 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidades digitais acompanham a escolaridade e o aparelho | Elogios ao Rafael, disputa 5, quadro, trade-offs |
| 18 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Pesquisa nova (via visão do produto) | Declarações assinadas na ICP-Brasil presumem-se verdadeiras | Elogios à Helena, quadro |
| 19 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Pesquisa nova (via visão do produto) | Revogação por lista, sem consultar o emissor a cada uso | Quadro |
| 20 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | Disputa 6, quadro, trade-offs |
| 21 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng) | 2024-2025 | Pesquisa prévia e pesquisa nova | O verificador se identifica, registra o uso pretendido e não pede além dele | Quadro |
| 22 | [Migalhas, Idade e ECA Digital: compliance e proteção de dados](https://www.migalhas.com.br/depeso/452533/idade-e-eca-digital-compliance-protecao-integral-e-protecao-de-dados) | Não informado | Pesquisa nova | Dado da aferição de idade só serve a essa finalidade. Texto de opinião; o artigo da lei não foi conferido | Quadro |

Incertezas registradas:

- O PDF da ANPD [4] não abriu nesta rodada. Por isso não confirmei o que a Helena diz que ele traz: que recomenda credenciais verificáveis e arquiteturas em que o verificador não recebe dados brutos.
- O Rafael diz que o presencial "custa pouco" com o mdoc. Isso é estimativa da área dele: o que ele registra da fonte [8 dele] fala do padrão, e não do custo. Pesa na disputa 1 como opinião técnica.
