# Atividade 1: Visão de produto (Marina Quintela Saraiva, PO, pilar de negócio)

## Lacunas

| Lacuna | O que responder | Resposta |
|---|---|---|
| Para | Quem é o cliente final | Bancos e plataformas digitais que, por lei, precisam confirmar quem é o cliente ou a idade dele antes de atendê-lo: o banco na abertura de conta [1] e a plataforma obrigada a verificar idade pelo ECA Digital [2][3] |
| cujo | O problema que precisa ser resolvido | Verificar identidade custa caro, gera abandono no cadastro e ainda deixa passar fraude: o setor financeiro concentrou cerca de 60% das tentativas de fraude mapeadas no Brasil até setembro de 2025 [4], e a fraude de documento aparece sobretudo na abertura de conta [5]. Com o ECA Digital, a autodeclaração de idade deixou de valer, sob multa de até R$ 50 milhões [2][3], e quem verifica passa a guardar documento e selfie, que são dado sensível pela LGPD [6] |
| O | O nome do produto | Carteira virtual biométrica |
| é um | A categoria do produto | Carteira de identidade digital no celular, controlada pelo titular |
| que | O benefício-chave, a razão para adquiri-lo | Entrega ao verificador, em um único passo do cliente, uma prova já confirmada e assinada por emissor da ICP-Brasil, validável pela cadeia até a AC Raiz, com só o dado que ele pediu ou uma prova como "maior de 18" [7]. O banco confere a identidade sem refazer captura de documento [1], e a plataforma comprova a idade sem receber identidade [8] |
| diferentemente do | A alternativa da concorrência | Cada empresa montar o próprio fluxo de captura de documento e selfie com um fornecedor de verificação, ou depender da conta gov.br e da CIN digital, que o público já conhece [9][10]. Na Europa, a lição é que, se cada verificador precisa integrar carteira por carteira, a adoção não acontece [11] |
| O nosso produto | A diferença-chave | Separa a confirmação da identidade, feita uma única vez no vínculo inicial com a ICP-Brasil, do uso, que se repete sem que foto, scan facial ou dado desnecessário saiam do aparelho. O verificador recebe menos dado, e não mais, e por isso tem menos risco a guardar [6][7] |

### Anotações para a discussão

- **Por que escolhi o verificador como cliente final.** Neste produto, quem paga não é quem usa. O titular usa e não paga; quem paga é quem tem a obrigação de verificar. Sem verificadores, a carteira é um app que ninguém abre. O Butão mostra que o banco é o primeiro verificador a aderir [12], e o POTENTIAL testou abertura de conta em 13 países [13].
- **Caminho inicial.** Proponho começar pela abertura de conta, que é o caso em que o banco já tem obrigação clara [1], já perde dinheiro com fraude [4][5] e já paga por verificação. A prova de idade do ECA Digital vem logo depois: a obrigação já vale [2], mas a ANPD ainda está definindo os métodos aceitos [3][14].
- **Quem precisa aderir, e por quê.** O titular adere se a carteira o livrar de repetir cadastro e de "dar dados demais". O emissor da ICP-Brasil adere se ganhar um novo uso para o vínculo que já faz. Os dois motivos são **hipótese** e precisam de validação, que é da área do UX Researcher.
- **Incertezas que não decido aqui.**
  - A prova de conhecimento zero ainda não é garantida nos formatos adotados na Europa [15]. Por isso a frase fala em "prova" e "só o que foi pedido", sem prometer ZKP. A viabilidade fica com o Arquiteto.
  - A regra de dados biométricos da ANPD ainda está em andamento [14]. Trato como incerteza, não como base.
  - A ponte entre os certificados X.509 da ICP-Brasil e as credenciais verificáveis ainda não existe [7]. É pergunta técnica, não de negócio.
  - Se a Res. CMN 4.753/2019 aceita a prova da carteira como suficiente na abertura de conta sem coleta adicional é **hipótese**. Precisa de leitura do jurídico de conformidade.
- **Como mediríamos que deu certo (hipótese de métricas).** Número de verificadores integrados no primeiro ano, conversão do funil de abertura de conta com a carteira comparada ao fluxo atual, e custo por verificação.

## Frase da visão

Para bancos e plataformas digitais que, por lei, precisam confirmar quem é o cliente ou a idade dele, e que hoje pagam caro por isso, perdem clientes no cadastro e ainda sofrem com fraude, a Carteira virtual biométrica é uma carteira de identidade digital no celular, controlada pelo titular, que entrega em um único passo uma prova já confirmada pela ICP-Brasil, com só o dado pedido. Diferentemente de cada empresa capturar documento e selfie por conta própria, o nosso produto confirma a identidade uma única vez e, a cada uso, entrega ao verificador menos dado, e não mais, com menos risco a guardar.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) e [Res. BCB 5.218/2025](https://www.normasbrasil.com.br/norma/resolucao-5218-2025_478673.html) | 2019-2025 | Pesquisa prévia | Obrigação de o banco conferir identidade e qualificação na abertura de conta | Para, que, anotações |
| 2 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) e [Metrópoles](https://www.metropoles.com/minas-gerais/eca-digital-lei-entra-em-vigor-proteger-criancas-e-adolescentes) | 2026 | Pesquisa nova | Lei 15.211/2025 em vigor desde 17/03/2026, fim da autodeclaração, multa de até R$ 50 milhões | Para, cujo, anotações |
| 3 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) e [Olhar Digital](https://olhardigital.com.br/2026/03/17/internet-e-redes-sociais/eca-digital-entra-em-vigor-nesta-terca-saiba-o-que-muda-na-internet-brasileira/) | 2025-2026 | Pesquisa prévia e pesquisa nova | Demanda por prova de idade confiável; a ANPD define os métodos aceitos | Para, cujo, anotações |
| 4 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Pesquisa nova | Alta de 28,6% nas tentativas; bancos e financeiras com cerca de 60% delas. Indicador próprio da Serasa, de tentativas e não de perdas | cujo, anotações |
| 5 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2025 | Pesquisa nova | Fraude de documento concentrada na fase de abertura de conta | cujo, anotações |
| 6 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria como dado sensível (LGPD, art. 11) e minimização | cujo, diferença-chave |
| 7 | Descrição do produto (`src/00-preparation/descricao-produto.md`) e pesquisa prévia, seção 1 | 2026 | Pesquisa prévia | Vínculo inicial na ICP-Brasil, validação até a AC Raiz, envio do dado ou de prova; ponte X.509 e credenciais verificáveis em aberto | que, diferença-chave, anotações |
| 8 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | que |
| 9 | [Serpro, recorde de usuários ouro no gov.br](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) | 2025 | Pesquisa prévia | Conta gov.br com validação facial, já conhecida do público | diferentemente do |
| 10 | [Decreto 10.977/2022, CIN](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | CIN digital como concorrente ou emissor potencial | diferentemente do |
| 11 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | Custo de integração do verificador com cada carteira trava a adoção | diferentemente do |
| 12 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Três bancos como primeiros verificadores no Butão | anotações |
| 13 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta testada em 13 Estados-membros | anotações |
| 14 | [ANPD, Agenda Regulatória](https://www.gov.br/anpd/pt-br/assuntos/regulacao/agenda-regulatoria-1) | 2025 | Pesquisa prévia | Regra de biometria ainda em andamento | anotações |
| 15 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não garantir desvinculação forte; ZKP não obrigatória | anotações |

Divergência registrada: as fontes sobre o ECA Digital divergem sobre a data do decreto regulamentador (17 ou 18 de março de 2026) e indicam que a verificação etária será introduzida de forma progressiva [2][3]. Não muda a visão, mas reforça tratar a prova de idade como segundo passo.
