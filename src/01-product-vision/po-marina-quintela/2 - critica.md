# Atividade 1: Visão de produto, crítica rodada 1 (Marina Quintela Saraiva, PO, pilar de negócio)

Rodada 1 de no máximo 3. Versões lidas: `uxr-caio-brandao/1 - individual.md`, `arq-helena-vasconcelos/1 - individual.md`, `dev-rafael-takahashi/1 - individual.md` e a minha, `po-marina-quintela/1 - individual.md`.

## Elogios e críticas aos demais

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- O problema do titular tem número e tem fonte. Conferi: os 32% de internautas com tentativa de golpe com dados pessoais e os 20% de vítimas aparecem no texto do Canaltech que ele cita, com base na pesquisa da Cetic.br de 2025 [18]. Para mim, é a melhor evidência que temos do motivo de o titular aderir, que na minha versão era só hipótese.
- Ele separa o que tem fonte do que é hipótese e propõe testes baratos, como perguntar a cinco titulares como provaram a identidade no último cadastro. É o jeito de começar pequeno que eu defendo: dado antes de escopo.
- Incluir quem tem pouco letramento digital ou deficiência tem base em obrigação legal, a LBI, art. 63 [20]. Uma obrigação legal entra como restrição, e não como preferência do time.

**Críticas**

- A versão não responde "quem paga por isso?". O cliente final é o cidadão, que usa e não paga. Num produto de vários lados, sem verificador a carteira é um app que ninguém abre. A Worldline mostra que, na Europa, é o lado do verificador que trava a adoção [11]. Opinião da minha área, com essa fonte de apoio.
- "Cidadão brasileiro" sem recorte não indica por qual característica o caminho inicial vai começar, que é parte do objetivo da atividade. Não há caso de uso de entrada nem métrica de resultado.
- A frase reunida citava a conta gov.br e a CIN digital como alternativa, mas a frase final as tira. É a alternativa mais forte: o gov.br tem 67,55 milhões de contas ouro, de 166 milhões de usuários ativos [9]. Tirá-la da frase esconde o concorrente que o público já usa.
- A alternativa "foto do documento e selfie a cada serviço" está marcada como hipótese sem fonte pública. Há fonte que ajuda: a Serasa Experian registra a fraude de documento concentrada na abertura de conta [5], o que mostra que esse fluxo existe e é atacado. Não prova que o titular o vê como "a alternativa", e isso continua para o teste que ele propõe.
- A fonte dos 32% é uma notícia, e não o relatório da Cetic.br. Na busca, os mesmos números aparecem em outras coberturas do lançamento, então o dado se sustenta. Ainda assim, vale citar o resumo executivo da própria Cetic.br. Opinião da minha área.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- A versão não promete o que ainda não se garante. Ela separa divulgação seletiva de desvinculação e tira a desvinculação da diferença-chave [15]. É o mesmo cuidado que tive com a ZKP: uma promessa que a equipe não cumpre vira risco de reputação e de conformidade.
- Conferi a fonte da CIN: a página do gov.br diz que a leitura parcial do QR "exibe CPF e data de nascimento" e "não permite confirmar a validade do documento", e que a leitura completa "requer conexão ativa com a internet e conta no gov.br" [17]. A afirmação está correta e reforça o meu argumento de negócio: hoje o verificador recebe mais dado do que precisa e, com isso, mais risco a guardar.
- Ela reconhece, nas notas, que o verificador paga o custo de integração com cada carteira [11]. Foi isso que a levou aos padrões abertos. A ligação entre a escolha técnica e o custo de quem paga é a que eu procuro.

**Críticas**

- O cliente final é o titular, mas as próprias notas mostram que quem tem o custo, e portanto quem paga, é o verificador [11]. A frase não fala com quem decide a compra. Opinião da minha área, com essa fonte de apoio.
- "Carteiras estrangeiras equivalentes (eIDAS, Lei NDI)" não são uma alternativa que um cliente no Brasil escolheria hoje. A lacuna "diferentemente do" pede o que o cliente usa no lugar do produto. No Brasil, isso é a conta gov.br, a CIN digital ou o fluxo próprio de cada empresa [9][10].
- "Ancora na ICP-Brasil, que já tem valor jurídico [6]" mistura duas coisas. A Lei 14.063/2020 trata dos níveis de assinatura eletrônica [19]. Ela não diz que uma credencial assinada sob a ICP-Brasil basta para o banco cumprir a identificação da Res. CMN 4.753/2019 [1] nem para a plataforma cumprir o ECA Digital [3]. A aceitação regulatória é **hipótese** e precisa do jurídico de conformidade. Ela é o argumento de venda mais forte, e não deveria aparecer na visão como fato.
- A categoria "credenciais verificáveis, no modelo emissor, titular e verificador" é vocabulário técnico. Para uma mensagem "clara e convincente para os clientes", diz pouco a quem compra. Opinião da minha área.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- A fraude por deepfake e por foto manipulada tem fonte, e a fonte diz o que ele afirma. O Canaltech cita que "com uma, duas fotos [...] o criminoso já consegue montar um vídeo bem verossímil", cita fotos impressas manipuladas e diz que a biometria "não deve ser utilizada de forma isolada" [16]. Para o banco, isso é perda direta, e reforça o meu "cujo".
- A anotação de que o caminho mais fraco continua no vínculo inicial [4] é, para o negócio, um risco de onde a fraude vai se concentrar. Ela precisa entrar nos indicadores de fraude desde o início. O caso do Butão, que só reforçou o liveness depois do lançamento, é a lição certa [12].
- Ele marca como hipótese a falta de biometria forte nos celulares de entrada e diz que não achou dado. Isso afeta o tamanho do público alcançável, e é melhor saber cedo.

**Críticas**

- A alternativa "validação facial remota a cada acesso ou cadastro [...] como nos níveis da conta gov.br" não se sustenta na fonte dele [3]. A notícia do Serpro descreve a validação facial como o procedimento para mudar o nível da conta, que "muda automaticamente e de forma definitiva" [9], e não como algo a cada acesso. O texto do Canaltech também não diz em que etapa a fraude acontece [16]. A comparação "envia o rosto pela rede a cada verificação" fica exagerada contra o gov.br.
- O cliente final é o cidadão, e a versão não diz quem paga. Ela própria deixa o posicionamento para o pilar de negócio, então registro a minha resposta: o verificador obrigado por lei.
- A diferença-chave descreve o mecanismo (TEE, Secure Enclave, chave presa ao hardware), e não o que o cliente ganha. O verificador não compra o hardware do celular de alguém: compra menos fraude, menos dado a guardar e menos atrito. O mecanismo é um bom argumento de viabilidade, mas cabe melhor fora da frase. Opinião da minha área.

## Posição sobre a minha versão

**Defendo a minha versão.**

O cliente final continua sendo o verificador obrigado por lei a confirmar a identidade ou a idade: o banco na abertura de conta [1] e a plataforma do ECA Digital [2][3]. Os três colegas escolheram o titular, mas nenhuma das versões responde quem paga, e duas delas, a da Helena e a do Rafael, reconhecem nas notas que esse lado tem um custo ou uma decisão que fica com o negócio. Concordo que o titular é quem usa e que, sem motivo para ele aderir, o produto não anda. Mas a visão é a mensagem para quem precisa comprar, e o caso europeu mostra que a adoção trava do lado do verificador [11]. Escolher o lado com obrigação legal, com prazo e com perda de dinheiro com fraude [4][5] dá o caminho inicial mais curto para provar valor. Não mudo o escopo só porque três versões pensam diferente: nenhuma trouxe um dado que mostre que o titular paga ou que o verificador entra sem motivo próprio.

O que mudou da versão atual para a versão remontada, sem mudar o escopo:

1. **"cujo": separei fato de hipótese.** "Custa caro e gera abandono no cadastro" não tinha fonte na minha versão. Busquei um dado público brasileiro de abandono no onboarding e não achei. Esse trecho passa a ser marcado como hipótese, a validar com o funil dos bancos.
2. **"cujo": a fraude ganhou fonte nova.** Pela fonte que o Rafael trouxe e que eu conferi [16], incluí que o fluxo de selfie já é atacado com deepfake e com foto manipulada. É perda de dinheiro do banco, e portanto da minha área.
3. **"diferentemente do": dimensionei o concorrente e o excesso de dado.** Incluí o tamanho da base ouro do gov.br [9] e, pela fonte da Helena que eu conferi, que a leitura do QR da CIN já entrega CPF e data de nascimento ao verificador [17]. As duas fontes reforçam que o concorrente é forte e que ele entrega mais dado do que o necessário.
4. **"O nosso produto": tornei explícito o ganho de integração.** O ponto da Helena sobre o custo de integrar emissor por emissor [11], que já estava na minha versão como lição europeia, foi para a diferença-chave em linguagem de negócio: o verificador confere qualquer emissor pela mesma cadeia até a AC Raiz [7]. Deixei de fora a escolha de padrões e de formatos, que não é da minha área.
5. **Anotações: o motivo do titular ganhou evidência.** O número da Cetic.br que o Caio trouxe e que eu conferi [18] mostra a dor do titular. A adesão continua sendo hipótese, mas agora tem uma dor medida por trás.
6. **Anotações: nova incerteza.** O "valor jurídico" da ICP-Brasil [19] não garante que a credencial seja aceita como prova para a Res. CMN 4.753 ou para o ECA Digital. Essa incerteza estava implícita na minha versão e agora está escrita.
7. **Anotações: novo risco a medir.** Incluí, entre as métricas, a fraude no vínculo inicial, a partir do ponto do Rafael [4][12].

## Versão remontada

### Lacunas

| Lacuna | O que responder | Resposta |
|---|---|---|
| Para | Quem é o cliente final | Bancos e plataformas digitais que, por lei, precisam confirmar quem é o cliente ou a idade dele antes de atendê-lo: o banco na abertura de conta [1] e a plataforma obrigada a verificar idade pelo ECA Digital [2][3] |
| cujo | O problema que precisa ser resolvido | A verificação de identidade deixa passar fraude: o setor financeiro concentrou cerca de 60% das tentativas de fraude mapeadas no Brasil até setembro de 2025 [4], a fraude de documento aparece sobretudo na abertura de conta [5], e o fluxo de selfie já é atacado com deepfake e com foto manipulada [16]. Com o ECA Digital, a autodeclaração de idade deixou de valer, sob multa de até R$ 50 milhões [2][3]. E quem verifica passa a guardar documento e selfie, que são dado sensível pela LGPD [6]. **Hipótese:** a verificação também custa caro e gera abandono no cadastro, o que não encontrei em dado público brasileiro |
| O | O nome do produto | Carteira virtual biométrica |
| é um | A categoria do produto | Carteira de identidade digital no celular, controlada pelo titular |
| que | O benefício-chave, a razão para adquiri-lo | Entrega ao verificador, em um único passo do cliente, uma prova já confirmada e assinada por emissor da ICP-Brasil, validável pela cadeia até a AC Raiz, com só o dado pedido ou uma prova como "maior de 18" [7]. O banco confere a identidade sem refazer a captura de documento [1], e a plataforma comprova a idade sem receber a identidade [8] |
| diferentemente do | A alternativa da concorrência | Cada empresa montar o próprio fluxo de captura de documento e selfie com um fornecedor de verificação [5][16], ou depender da conta gov.br, que já tem 67,55 milhões de contas ouro [9], e da CIN digital, cuja leitura do QR já entrega ao verificador CPF e data de nascimento [10][17]. Na Europa, a lição é que, se cada verificador precisa integrar carteira por carteira, a adoção não acontece [11] |
| O nosso produto | A diferença-chave | Separa a confirmação da identidade, feita uma única vez no vínculo inicial com a ICP-Brasil, do uso, que se repete sem que foto, scan facial ou dado desnecessário saiam do aparelho. O verificador confere qualquer emissor pela mesma cadeia até a AC Raiz, sem integrar emissor por emissor, e recebe menos dado, e não mais, e por isso tem menos risco a guardar [6][7][11] |

#### Anotações para a discussão

- **Por que o verificador é o cliente final.** Neste produto, quem paga não é quem usa. O titular usa e não paga. Quem paga é quem tem a obrigação de verificar. Sem verificadores, a carteira é um app que ninguém abre. O Butão mostra que o banco é o primeiro verificador a aderir [12], e o POTENTIAL testou a abertura de conta em 13 países [13].
- **Caminho inicial.** Começar pela abertura de conta, o caso em que o banco já tem obrigação clara [1], já perde dinheiro com fraude [4][5][16] e já paga por verificação. A prova de idade do ECA Digital vem logo depois: a obrigação já vale [2], mas a ANPD ainda está definindo os métodos aceitos [3][14].
- **Quem precisa aderir, e por quê.**
  - **Titular:** adere se a carteira o livrar de repetir cadastro e de "dar dados demais". A dor existe: 32% dos internautas com 16 anos ou mais receberam tentativas de golpe com seus dados pessoais, e 20% foram vítimas [18]. Que essa dor leve à adesão é **hipótese**, a validar pelo UX Researcher.
  - **Emissor da ICP-Brasil:** adere se ganhar um novo uso para o vínculo que já faz. O certificado ICP-Brasil já é um dos caminhos para a conta ouro do gov.br [9], o que mostra que o vínculo tem valor fora da assinatura. Que o emissor queira emitir para a carteira é **hipótese**.
- **Incertezas que não decido aqui.**
  - A prova de conhecimento zero ainda não é garantida nos formatos adotados na Europa [15]. Por isso a frase fala em "prova" e "só o dado pedido", sem prometer ZKP. A viabilidade fica com a Arquiteta.
  - A regra de dados biométricos da ANPD ainda está em andamento [14]. Trato como incerteza, e não como base.
  - A ponte entre os certificados X.509 da ICP-Brasil e as credenciais verificáveis ainda não existe [7]. É pergunta técnica, e não de negócio.
  - **Hipótese:** a Res. CMN 4.753/2019 aceita a prova da carteira como suficiente na abertura de conta, sem coleta adicional [1], e a ANPD aceita a prova de idade da carteira como mecanismo confiável [3]. O valor jurídico da assinatura ICP-Brasil [19] não responde a essa pergunta. Precisa de leitura do jurídico de conformidade, e é o argumento de venda mais forte se for confirmado.
- **Como mediríamos que deu certo (hipótese de métricas).**
  - Número de verificadores integrados no primeiro ano.
  - Conversão do funil de abertura de conta com a carteira, comparada ao fluxo atual.
  - Custo por verificação.
  - Tentativas de fraude no vínculo inicial, onde o ataque vai se concentrar [4][12].

### Frase da visão

Para bancos e plataformas digitais que, por lei, precisam confirmar quem é o cliente ou a idade dele, e que hoje sofrem com fraude no cadastro e guardam mais dado sensível do que precisam, a Carteira virtual biométrica é uma carteira de identidade digital no celular, controlada pelo titular, que entrega em um único passo uma prova já confirmada pela ICP-Brasil, com só o dado pedido. Diferentemente de cada empresa capturar documento e selfie por conta própria, o nosso produto confirma a identidade uma única vez e, a cada uso, permite conferir qualquer emissor pela mesma cadeia de confiança, entregando ao verificador menos dado, e não mais, com menos risco a guardar.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) e [Res. BCB 5.218/2025](https://www.normasbrasil.com.br/norma/resolucao-5218-2025_478673.html) | 2019-2025 | Pesquisa prévia | Obrigação de o banco conferir identidade e qualificação na abertura de conta | Crítica (Helena), posição, versão remontada (Para, que, anotações) |
| 2 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) e [Metrópoles](https://www.metropoles.com/minas-gerais/eca-digital-lei-entra-em-vigor-proteger-criancas-e-adolescentes) | 2026 | Pesquisa nova (rodada individual) | Lei 15.211/2025 em vigor desde 17/03/2026, fim da autodeclaração, multa de até R$ 50 milhões | Posição, versão remontada (Para, cujo, anotações) |
| 3 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) e [Olhar Digital](https://olhardigital.com.br/2026/03/17/internet-e-redes-sociais/eca-digital-entra-em-vigor-nesta-terca-saiba-o-que-muda-na-internet-brasileira/) | 2025-2026 | Pesquisa prévia e pesquisa nova (rodada individual) | Demanda por prova de idade confiável. A ANPD define os métodos aceitos | Crítica (Helena), posição, versão remontada (Para, cujo, anotações) |
| 4 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Pesquisa nova (rodada individual) | Alta de 28,6% nas tentativas. Bancos e financeiras com cerca de 60% delas. É um indicador da própria Serasa, de tentativas e não de perdas | Elogio (Rafael), posição, versão remontada (cujo, anotações) |
| 5 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2025 | Pesquisa nova (rodada individual) | Fraude de documento concentrada na abertura de conta | Crítica (Caio), posição, versão remontada (cujo, diferentemente do, anotações) |
| 6 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria como dado sensível (LGPD, art. 11) e minimização | Versão remontada (cujo, O nosso produto) |
| 7 | Descrição do produto (`src/00-preparation/descricao-produto.md`) e pesquisa prévia, seção 1 | 2026 | Pesquisa prévia | Vínculo inicial na ICP-Brasil, validação até a AC Raiz, envio do dado ou da prova. A ponte entre X.509 e credenciais verificáveis está em aberto | Posição, versão remontada (que, O nosso produto, anotações) |
| 8 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Versão remontada (que) |
| 9 | [Serpro, Gov.br atinge nível inédito de proteção para usuários](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) | 2025 | Pesquisa prévia, relida nesta rodada | 67,55 milhões de contas ouro, de 166 milhões de usuários ativos. A validação facial (CNH para prata, Justiça Eleitoral para ouro) ou o certificado ICP-Brasil mudam o nível da conta "de forma definitiva". Não diz que a validação facial acontece a cada acesso | Críticas (Caio, Helena, Rafael), versão remontada (diferentemente do, anotações) |
| 10 | [Decreto 10.977/2022, CIN](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | CIN digital como concorrente ou emissor potencial | Crítica (Helena), versão remontada (diferentemente do) |
| 11 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar o verificador com cada carteira e cada emissor trava a adoção | Críticas (Caio, Helena), elogio (Helena), posição, versão remontada (diferentemente do, O nosso produto) |
| 12 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) e [Biometric Update 2025b, upgrade com liveness](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2025 | Pesquisa prévia | Três bancos como primeiros verificadores no Butão. Liveness reforçado depois do lançamento | Elogio (Rafael), posição, versão remontada (anotações) |
| 13 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta testada em 13 Estados-membros | Versão remontada (anotações) |
| 14 | [ANPD, Agenda Regulatória](https://www.gov.br/anpd/pt-br/assuntos/regulacao/agenda-regulatoria-1) | 2025 | Pesquisa prévia | A regra de biometria ainda está em andamento | Versão remontada (anotações) |
| 15 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não garantir desvinculação forte. A ZKP não é obrigatória | Elogio (Helena), versão remontada (anotações) |
| 16 | [Canaltech, Fraudes com imagens no Gov.br mostram por que biometria sozinha não basta](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Pesquisa nova (fonte trazida pelo Rafael e conferida nesta rodada) | Deepfake montado com uma ou duas fotos, fotos impressas manipuladas, e a frase de que a biometria "não deve ser utilizada de forma isolada". Não diz em que etapa a fraude ocorre | Elogio e crítica (Rafael), posição, versão remontada (cujo, diferentemente do, anotações) |
| 17 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Pesquisa nova (fonte trazida pela Helena e conferida nesta rodada) | A leitura parcial exibe CPF e data de nascimento e não confirma a validade. A leitura completa exige internet e conta gov.br | Elogio (Helena), versão remontada (diferentemente do) |
| 18 | [Canaltech, 45 milhões de brasileiros já sofreram tentativas de golpes digitais](https://canaltech.com.br/seguranca/45-milhoes-de-brasileiros-ja-sofreram-tentativas-de-golpes-digitais-veja-os-mais-comuns/) | 2026 | Pesquisa nova (fonte trazida pelo Caio e conferida nesta rodada) | Pesquisa Cetic.br 2025: 32% dos internautas com 16 anos ou mais receberam tentativas de golpe com seus dados pessoais, e 20% foram vítimas. Os números também aparecem em outras coberturas do lançamento | Elogio e crítica (Caio), versão remontada (anotações) |
| 19 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Níveis de assinatura eletrônica e o valor da assinatura qualificada ICP-Brasil. Não trata da aceitação de credencial como prova de identificação bancária ou de idade | Crítica (Helena), versão remontada (anotações) |
| 20 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 (pesquisa prévia, seção 4) | 2015-2025 | Pesquisa prévia | Obrigação de acessibilidade em sites e apps de empresas com sede no país | Elogio (Caio) |

**Busca sem resultado:** procurei uma pesquisa brasileira recente com a taxa de abandono no cadastro de abertura de conta digital. Encontrei só números de outros países e afirmações de fornecedores sem dado, que não abri como fonte. Por isso, "custa caro e gera abandono" ficou marcado como hipótese na versão remontada.

**Busca que falhou:** tentei abrir o guia do Tecnoblog sobre os níveis prata e ouro do gov.br, que retornou erro 403. Os caminhos para a conta ouro vieram só da notícia do Serpro [9].

**Divergência registrada:** as fontes sobre o ECA Digital divergem sobre a data do decreto regulamentador (17 ou 18 de março de 2026) e indicam que a verificação etária será introduzida de forma progressiva [2][3]. Isso não muda a visão, mas reforça tratar a prova de idade como segundo passo.
