# Atividade 2: O produto é, não é, faz e não faz (Marina Quintela Saraiva, PO, pilar de negócio)

## É, não é, faz e não faz

### Carteira virtual biométrica

Agrupei as características por tema, um tema por linha. No "não faz", marquei **(nunca)** o que é decisão permanente e **(ainda não)** o que fica para depois.

| Tema | É | Não é | Faz | Não faz |
|---|---|---|---|---|
| Natureza | Carteira de identidade digital no celular [1]; controlada pelo titular [2] | Documento oficial nem substituto da CIN [3]; carteira de pagamentos | Guarda credenciais assinadas por emissores da ICP-Brasil [2] | **(ainda não)** Assina documentos [4] |
| Confiança | Ancorada na ICP-Brasil [5]; baseada em padrões abertos [6] | Base central de biometria [7]; serviço de validação facial remota [8] | Permite ao verificador validar a prova até a AC Raiz [2]; permite conferir a revogação sem consultar o emissor a cada uso [9]; aceita o bloqueio de tela no celular sem biometria forte [1] | **(nunca)** Refaz a comparação facial a cada uso [2]; **(nunca)** recupera a carteira sem refazer o vínculo inicial [2] |
| Dados e privacidade | Transparente sobre o que cada serviço pede [2] | Ferramenta de rastreamento do titular [10] | Mostra o pedido separado em obrigatório e opcional [2]; entrega só o dado ou a prova pedida [2]; confirma o titular no próprio aparelho [1] | **(nunca)** Envia foto, selfie ou biometria ao verificador [2][7]; **(nunca)** compartilha um opcional sem a escolha do titular [2]; **(nunca)** usa os dados do titular para outra finalidade [11][12]; **(ainda não)** promete prova de conhecimento zero [10] |
| Mercado e escopo | Produto de três lados: titular, emissor e verificador [13]; gratuito para o titular (hipótese); acessível [14] | Fornecedor de KYC completo [15]; plataforma genérica sem verificador definido | Atende a abertura de conta como primeiro caso [15][16]; atende à prova de idade do ECA Digital [17][18] | **(nunca)** Decide pelo banco se a conta é aberta [15]; **(ainda não)** faz verificação presencial por QR ou NFC (hipótese de escopo) |

### Anotações para a discussão

- **Não é substituto da CIN.** A CIN é o documento oficial e já está na carteira gov.br [3]. Brigar com ela é perder. O nosso espaço é entregar ao verificador uma prova mínima e assinada, o que a CIN hoje não faz [1].
- **Não é fornecedor de KYC completo.** KYC (conhecer o cliente) inclui análise de risco e de lavagem, que a resolução deixa com o banco [15]. Entregamos a prova de identidade; a decisão e a responsabilidade continuam com ele.
- **Gratuito para o titular é hipótese.** Quem paga é quem tem a obrigação de verificar. O modelo de cobrança do verificador ainda está aberto.
- **Verificação presencial fica para depois.** Abertura de conta e prova de idade acontecem on-line. Começo pelo canal remoto e amplio depois.
- **Prova de conhecimento zero (ZKP).** Os formatos adotados na Europa ainda não garantem a desvinculação forte [10]. Não prometo o que não sei entregar; a viabilidade é do Arquiteto.

## Objetivos

1. Baratear e proteger a confirmação de identidade na abertura de conta, que concentra a fraude de documento [15][19]. Medida: conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual.
2. Dar às plataformas uma prova de idade aceita pelo ECA Digital, sem expor a identidade do usuário [17][20]. Medida: número de plataformas integradas no primeiro ano.
3. Fazer o verificador receber e guardar menos dado sensível, e com isso reduzir o risco dele perante a LGPD [7]. Medida: campos recebidos por verificação, comparados ao cadastro com documento e selfie.

**Descartados na releitura:**

- "Ganhar verificadores": é condição para os três objetivos e métrica, não objetivo.
- "Usar prova de conhecimento zero": é um meio técnico, não um resultado de negócio.
- "Ser a carteira oficial do cidadão": não é o produto (ver "não é").

## Trade-offs

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança contra fraude | 7 |
| Facilidade de integração para o verificador | 6 |
| Usabilidade | 5 |
| Privacidade além do mínimo legal | 4 |
| Entrega rápida (tempo até o mercado) | 3 |
| Interoperabilidade internacional | 2 |
| Escalabilidade | 1 |

### Por que esta ordem

- **Segurança (7).** É o que o banco compra. Os bancos concentram cerca de 60% das tentativas de fraude [19]; se a prova puder ser fraudada, não há valor para vender.
- **Integração do verificador (6).** Sem verificador, ninguém abre a carteira. Na Europa, o custo de integrar carteira por carteira trava a adoção [13], e o piloto POTENTIAL só funcionou com padrões comuns aplicados com rigor [21].
- **Usabilidade (5).** Cada passo a mais derruba a conversão do funil de onboarding, o número que o banco acompanha (experiência própria).
- **Privacidade além do mínimo (4).** O mínimo já está garantido pelos "nunca" do quadro. Ir além, com desvinculação forte, tem custo e risco técnico ainda em aberto [10].
- **Entrega rápida (3).** Quero provar valor cedo, mas não à custa de segurança ou integração.
- **Interoperabilidade internacional (2).** O eIDAS 2 é boa referência [11], mas o mercado inicial é o Brasil.
- **Escalabilidade (1).** Ninguém escala sem os primeiros verificadores. Vem depois.
- **Fora do ranking: conformidade legal e acessibilidade.** LGPD, ECA Digital, Res. CMN 4.753 e LBI são obrigações [7][14][15][17]. Entram como restrição, não como trade-off negociável.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Carteira no celular; bloqueio de tela sem biometria forte; CIN mostra mais do que o necessário | Natureza, Confiança, Dados, anotações |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Titular decide; obrigatório e opcional; validação até a AC Raiz; biometria só no vínculo; recuperação refaz o vínculo | Quadro (várias linhas) |
| 3 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | CIN como documento oficial, com versão na carteira gov.br | Natureza, anotações |
| 4 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Níveis e valor jurídico da assinatura eletrônica | Natureza |
| 5 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Pesquisa nova (via visão do produto) | Declarações assinadas na ICP-Brasil presumem-se verdadeiras | Confiança |
| 6 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | Confiança |
| 7 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado sensível (LGPD, art. 11), com minimização | Confiança, Dados, objetivo 3, trade-offs |
| 8 | [Serpro, recorde de usuários ouro no gov.br](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) | 2025 | Pesquisa prévia | Conta gov.br valida o rosto contra bases centrais | Confiança |
| 9 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Pesquisa nova (via visão do produto) | Revogação por lista, sem consultar o emissor a cada uso | Confiança |
| 10 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | Formatos atuais podem não garantir desvinculação; ZKP não é obrigatória | Dados, anotações, trade-offs |
| 11 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng) | 2024-2025 | Pesquisa prévia e pesquisa nova | Verificador registra o uso pretendido e não pode pedir além dele; proibição de uso secundário | Dados, trade-offs |
| 12 | [Migalhas, Idade e ECA Digital: compliance e proteção de dados](https://www.migalhas.com.br/depeso/452533/idade-e-eca-digital-compliance-protecao-integral-e-protecao-de-dados) | Não informado | Pesquisa nova | Dado coletado para aferir idade só serve a essa finalidade. Texto de opinião; o artigo da lei não foi conferido | Dados |
| 13 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | Custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Mercado, trade-offs |
| 14 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Obrigação de acessibilidade em apps de empresas no país | Mercado, trade-offs |
| 15 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) e [Res. BCB 5.218/2025](https://www.normasbrasil.com.br/norma/resolucao-5218-2025_478673.html) | 2019-2025 | Pesquisa prévia | O banco confere identidade e qualificação e responde pela abertura | Mercado, anotações, objetivo 1, trade-offs |
| 16 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Bancos como primeiros verificadores no Butão | Mercado |
| 17 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2025 | Pesquisa prévia | Demanda por prova de idade confiável; orientação ainda preliminar | Mercado, objetivo 2, trade-offs |
| 18 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Mercado |
| 19 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Pesquisa nova (via visão do produto) | Cerca de 60% das tentativas em bancos e financeiras | Objetivo 1, trade-offs |
| 20 | [MJ, Minuta de guia orientativo de aferição de idade](https://www.gov.br/mj/pt-br/assuntos/noticias/eca-digital-impulsiona-debate-sobre-credenciais-verificaveis-para-protecao-on-line-de-criancas-e-adolescentes/GuiaOrientativoMecanismosdeAferiodeIdade.pdf) | 2025 | Pesquisa prévia | Cita credenciais verificáveis como mecanismo de aferição | Objetivo 2 |
| 21 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta em 13 países, só com padrões comuns aplicados com rigor | Trade-offs |

Incerteza registrada: a vedação de uso dos dados de aferição de idade para outra finalidade veio de texto de opinião [12], que a atribui ao art. 13 da Lei 15.211/2025. Não conferi o texto da lei. Precisa de leitura do jurídico antes de virar argumento firme.
