# Atividade 1: Visão de produto, crítica rodada 2 (Marina Quintela Saraiva, PO, pilar de negócio)

Rodada 2 de no máximo 3. Versões lidas: a seção `## Versão remontada` de `uxr-caio-brandao/2 - critica-1.md`, `arq-helena-vasconcelos/2 - critica-1.md` e `dev-rafael-takahashi/2 - critica-1.md`. A minha versão atual é a `## Versão remontada` de `po-marina-quintela/2 - critica-1.md`. O prompt indica como versão atual o próprio arquivo de saída desta rodada (`3 - critica-2.md`), que ainda não existia. Li a versão da rodada 1, que é o que o método define como versão atual. Não alterei nenhuma das versões lidas.

## Elogios e críticas aos demais

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- Trocou a alternativa principal pela CIN digital, com a fonte do gov.br [17]. Passou a nomear o concorrente que o público já tem no bolso, que é o ponto que eu cobrei na rodada 1. Para o posicionamento, é a alternativa certa.
- Incluiu nas anotações o teste da minha hipótese de adesão do titular ("o que faria você instalar a carteira?"), no mesmo teste de cinco pessoas. É barato e responde à pergunta "quem precisa aderir, e por quê?" antes de gastar escopo.
- Trouxe a frase da Serasa de que os desbancarizados são as "vítimas principais" da fraude de documento. Conferi: a frase está lá, e o diretor a diz sobre a fraude na abertura de conta [5]. Para o negócio, isso diz que a fraude mais cara para o banco é também a que atinge quem o banco quer incluir.
- Corrigiu o caso do Butão pelo que a fonte diz. Dado conferido vale mais do que dado bonito.

**Críticas**

- A versão ainda não diz quem paga nem por qual caso de uso o caminho começa. "O verificador vai para as personas" adia a decisão que a atividade pede agora: a visão indica "por qual característica do produto o caminho inicial será trilhado e qual será a estratégia de posicionamento" (prompt da atividade). Sem um verificador que adote, a tela de consentimento que ele defende não é aberta por ninguém [11]. Opinião da minha área, com essa fonte de apoio.
- A diferença-chave da frase final ("mostra o que cada serviço pede, separa o obrigatório do opcional") não separa o produto das carteiras equivalentes, que já prometem o mesmo, como ele próprio registra na lacuna "que". Concordo com a crítica da Helena nesse ponto. Contra a CIN ela diferencia, mas a frase não diz por que um banco aceitaria a prova, e sem essa aceitação não há onde usá-la.
- O "Para" amplia o público para todo cidadão, inclusive quem tem celular simples ou deficiência. A obrigação de acessibilidade é restrição, e eu a aceito (LBI, art. 63, na pesquisa prévia, seção 4). Mas uma visão para "todos" não começa pequeno. Opinião da minha área: a inclusão entra como requisito do produto, e não como recorte do cliente final.
- O dado de compartilhamento excessivo em carteiras (cerca de 20% entregaram o documento oficial a sites de notícias) vem, como ele mesmo diz, só do resumo do artigo, sem o tamanho da amostra. O dado entra na lacuna "cujo" como fato. Na minha área, um número sem amostra conhecida não sustenta uma lacuna da visão: deveria ficar nas anotações, como indício. Não abri o artigo e não confiro o número, só a forma de uso.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- Conferi o RFC 9901, seção 10.1, que ela usa contra a minha versão. A fonte diz o que ela afirma: "colluding Verifiers and Issuers can know when they have seen the same credential no matter what fields have been disclosed, even when none have been disclosed", e a emissão em lote "help[s] with keeping Verifiers from linking different presentations, but cannot work for Issuer/Verifier unlinkability" [20]. A crítica é boa e eu a aceito (ver a resposta abaixo).
- Conferi também o art. 2º da Res. CMN 4.753: ele exige "procedimentos e controles que permitam verificar e validar a identidade [...] inclusive mediante confrontação dessas informações com as disponíveis em bancos de dados de caráter público ou privado" [1]. Ela tem razão de que a norma traz a obrigação de verificar, e não a dispensa de captura.
- A troca de "valor jurídico" por "presunção de veracidade", com o artigo da MP 2.200-2, deixa o argumento mais preciso. Se ele valer para o caso do banco, é o melhor argumento de venda que a equipe tem.
- Conferiu as minhas fontes do ECA Digital e da Serasa, e as duas correções procedem [2][4]. Uma versão que vai a quem paga não pode errar o tamanho da multa.

**Críticas**

- O cliente final continua sendo o titular, com o argumento de que "é a chave dele que assina cada apresentação". É um argumento de arquitetura de confiança, e não de quem adota nem de quem paga. As notas dela continuam dizendo que o custo de integração recai sobre o verificador [11]. Opinião da minha área.
- A presunção de veracidade, pelo trecho que ela cita, é "em relação aos signatários": o banco presume que a AC assinou o que está na credencial. Isso não responde se o banco cumpre o art. 2º da Res. CMN 4.753 ao aceitar essa prova sem outra conferência [1]. A versão põe a presunção na diferença-chave como fato de mercado. Para o negócio, a aceitação continua sendo **hipótese**, a levar ao jurídico de conformidade. Não abri a MP 2.200-2 nesta rodada (ver "Busca que falhou"), por isso a crítica se apoia no trecho que ela transcreve.
- "Carteiras estrangeiras ancoradas em marcos legais próprios" continuam na lacuna "diferentemente do". Nenhum banco nem plataforma no Brasil escolhe hoje entre a nossa carteira e a EUDI. A alternativa real é a conta gov.br, a CIN digital ou o fluxo próprio com fornecedor [9][17][5].
- A categoria "carteira de identidade digital de credenciais verificáveis, no modelo emissor, titular e verificador" segue com vocabulário técnico. O Caio trouxe o mesmo ponto pelo lado do titular. Opinião da minha área: para quem compra, a categoria diz pouco.

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- Trocou "a cada acesso" por "a cada cadastro ou validação" na lacuna "diferentemente do", porque a fonte não sustentava o "a cada acesso" [9]. Aceitou a crítica com base em dado.
- O ponto de que o Android não obriga o sensor biométrico, pela definição de compatibilidade que ele traz, muda o tamanho do público que a carteira alcança com biometria. Para o negócio, é o dado que eu queria saber cedo. Não abri essa fonte, e não confiro o número.
- A nota sobre engenharia social é um risco de negócio real: o golpe que convence a pessoa a desbloquear e compartilhar não passa pela biometria. Ele precisa entrar nos indicadores de fraude ao lado do ataque ao vínculo inicial.
- A nota sobre a atestação da chave responde a uma pergunta que o banco vai fazer antes de comprar: de onde vem a garantia de que a prova saiu de um aparelho íntegro. Aceito a crítica dele e levo a pergunta para as minhas incertezas.

**Críticas**

- A frase final contradiz a lacuna corrigida. A lacuna diz "a cada cadastro ou validação", mas a frase ainda diz "validação facial remota, que envia o rosto pela rede a cada verificação". A notícia do Serpro descreve a validação facial como a forma de mudar o nível da conta, que "muda automaticamente e de forma definitiva" [9]. A frase deveria seguir a lacuna.
- O "cujo" afirma como fato que o cidadão "entrega foto do documento e selfie a cada serviço". As fontes mostram que esse fluxo existe e é atacado, sobretudo na abertura de conta [5][16], e não com que frequência o cidadão o repete. O Caio apontou o mesmo, e a versão remontada manteve o texto. Deveria estar marcado como hipótese.
- A anotação ainda diz que o sistema "só repassa um token assinado". A Helena apontou, com a fonte, que esse token é autenticado por HMAC, e não assinado. A versão não tratou a crítica. É fora da minha área, mas um termo errado na visão vira requisito errado mais adiante.
- O cliente final continua o cidadão, e ele próprio deixa o posicionamento para o pilar de negócio. Mantenho a resposta da rodada 1: o verificador obrigado por lei.

## Resposta às críticas recebidas

**Aceito**

1. **Res. CMN 4.753 na lacuna "que" (Helena).** Li o art. 2º [1]. A norma obriga o banco a verificar e validar a identidade, e não diz que uma prova da carteira dispensa a captura de documento. A minha lacuna afirmava a dispensa, e a minha nota dizia que era hipótese. Agora a lacuna diz que o banco confere uma prova já confirmada, e a dispensa de nova captura fica marcada como **hipótese** na própria lacuna.
2. **"Menos dado, menos risco a guardar" (Helena).** Conferi o RFC 9901 [20]. O verificador recebe menos atributos, mas recebe a credencial com a assinatura do emissor, que permite reconhecer a mesma credencial, e verificador e emissor que cooperam podem cruzar o uso. Mudo para o que se sustenta e o que vale para o negócio: o verificador não recebe foto, selfie nem documento, e recebe só os atributos pedidos. A minimização de dado sensível continua sendo o argumento [6]. Não prometo que o titular não possa ser cruzado.
3. **ECA Digital (Helena).** Conferi a Agência Senado: a multa é de "até 10% de seu faturamento", e os R$ 50 milhões são o teto quando "não havendo faturamento". A fonte diz que, para o controle de acesso a conteúdo inadequado à idade, "não basta a autodeclaração" [2]. Corrigi o "cujo" para não ir além da fonte.
4. **Serasa (Helena e Rafael).** Conferi as duas páginas. Os 60% são de "bancos, emissores de cartões e instituições financeiras", e o total é de 10.886.982 tentativas de janeiro a setembro de 2025 [4]. A página da fraude de documento é de 4 de setembro de 2024, com dados de abril de 2023 a fevereiro de 2024 [5]. Corrigi o texto e a tabela.
5. **"Uma única vez" (Rafael).** A descrição do produto diz que a renovação e a recuperação, como após perder o aparelho, exigem refazer o vínculo inicial [7]. O "uma única vez" era exagero. Agora a frase fala em confirmar a identidade "no vínculo inicial", e a nota de métricas mede quantas vezes o cliente volta a ele.
6. **"Em um único passo do cliente" (Caio).** É promessa de usabilidade sem teste, e a tela de pedido é o passo que o titular precisa ler. Tirei da lacuna e da frase. A conversão do funil já era uma métrica e fica como o teste dessa promessa.
7. **"Controlada pelo titular" (Helena).** O termo era vago. A categoria agora diz o que o titular controla: guarda as próprias credenciais no aparelho e decide o que libera [7].
8. **Garantia do aparelho (Rafael).** Concordo que o banco vai perguntar de onde vem a garantia de que a prova saiu de um aparelho íntegro. Não é da minha área responder como. Entra como incerteza a resolver com o Desenvolvedor e a Arquiteta, porque é critério de compra.

**Rejeito**

1. **O titular como cliente final (Caio e Helena; o Rafael deixa a decisão com o negócio).** Os argumentos são que a descrição centra o produto na pessoa e que é a chave do titular que assina. Os dois são verdade e não mudam quem adota nem quem paga. A atividade pede a "essência do valor de negócio" e a estratégia de posicionamento, e a pesquisa prévia registra o que o banco valoriza: redução de fraude, custo de onboarding e conversão (seção 3). Nenhuma das versões trouxe dado de que o titular paga ou de que o verificador entra sem motivo próprio. O caso europeu continua mostrando que a adoção trava do lado do verificador [11]. O titular continua na frase como quem guarda as credenciais e decide o que libera.
2. **"Gera abandono e custa caro" sem fonte (Caio).** Não rejeito o mérito: já tinha marcado como hipótese na rodada 1, por não encontrar dado público brasileiro. A crítica vale para a versão individual, e não para a versão atual.

## Posição sobre a minha versão

**Defendo a minha versão.**

O escopo continua o mesmo: o cliente final é o verificador obrigado por lei a confirmar identidade ou idade, o caminho começa pela abertura de conta e o ganho é uma prova já confirmada pela ICP-Brasil, conferida pela mesma cadeia para qualquer emissor. As críticas desta rodada não mudaram para quem é a visão. Elas mostraram que eu prometia mais do que as fontes sustentam em três pontos: a dispensa de captura pela Res. CMN 4.753 [1], o "menos risco a guardar" [20] e o "uma única vez" [7]. Corrigi os três sem mudar o escopo. Uma promessa que o produto não cumpre é risco de reputação para quem vende.

O que mudou da versão atual para a versão remontada, e por quê:

1. **"cujo":** corrigi a multa do ECA Digital e o alcance da autodeclaração [2], o grupo dos 60% e o total de tentativas da Serasa [4], e a data da fonte de fraude de documento [5].
2. **"é um":** troquei "controlada pelo titular" por "em que o titular guarda as próprias credenciais e decide o que libera", pela crítica da Helena [7].
3. **"que":** tirei "em um único passo do cliente", pela crítica do Caio. A conferência pelo banco ficou ligada à obrigação do art. 2º, e a dispensa de nova captura passou a ser hipótese na própria lacuna, pela crítica da Helena [1].
4. **"O nosso produto":** troquei "uma única vez" por "no vínculo inicial", pela crítica do Rafael [7], e "menos dado, e não mais, com menos risco a guardar" por "sem receber foto, selfie nem atributo além do pedido", pela crítica da Helena [6][20].
5. **"diferentemente do":** nenhuma mudança de conteúdo.
6. **Anotações:** nova incerteza sobre o cruzamento da credencial [20] e sobre a garantia do aparelho que o banco vai auditar. Nova métrica: quantas vezes o cliente volta ao vínculo inicial. Nova métrica de fraude por engenharia social, a partir da nota do Rafael. O risco dos desbancarizados entrou no "caminho inicial" [5].
7. **Frase da visão:** reescrita com as correções acima. O sentido é o mesmo.

## Versão remontada

### Lacunas

| Lacuna | O que responder | Resposta |
|---|---|---|
| Para | Quem é o cliente final | Bancos e plataformas digitais que, por lei, precisam confirmar quem é o cliente ou a idade dele antes de atendê-lo: o banco na abertura de conta [1] e a plataforma obrigada a verificar idade pelo ECA Digital [2][3] |
| cujo | O problema que precisa ser resolvido | A verificação de identidade deixa passar fraude: bancos, emissores de cartões e instituições financeiras concentraram 60% das 10,9 milhões de tentativas de fraude mapeadas no Brasil de janeiro a setembro de 2025 [4], a fraude de documento aparece sobretudo na abertura de conta [5], e o fluxo de selfie já é atacado com deepfake e com foto manipulada [16]. Com o ECA Digital, não basta a autodeclaração para controlar o acesso a conteúdo inadequado à idade, sob multa de até 10% do faturamento [2][3]. E quem verifica passa a guardar documento e selfie, que são dado sensível pela LGPD [6]. **Hipótese:** a verificação também custa caro e gera abandono no cadastro, o que não encontrei em dado público brasileiro |
| O | O nome do produto | Carteira virtual biométrica |
| é um | A categoria do produto | Carteira de identidade digital no celular, em que o titular guarda as próprias credenciais e decide o que libera [7] |
| que | O benefício-chave, a razão para adquiri-lo | Entrega ao verificador uma prova já confirmada e assinada por emissor da ICP-Brasil, validável pela cadeia até a AC Raiz, com só o dado pedido ou uma prova como "maior de 18" [7]. O banco cumpre a verificação da identidade com uma prova confirmada [1], e a plataforma comprova a idade sem receber a identidade [8]. **Hipótese:** a prova dispensa a nova captura de documento e selfie no banco, o que a norma não diz [1] |
| diferentemente do | A alternativa da concorrência | Cada empresa montar o próprio fluxo de captura de documento e selfie com um fornecedor de verificação [5][16], ou depender da conta gov.br, que já tem 67,55 milhões de contas ouro [9], e da CIN digital, cuja leitura do QR já entrega ao verificador CPF e data de nascimento [10][17]. Na Europa, a lição é que, se cada verificador precisa integrar carteira por carteira, a adoção não acontece [11] |
| O nosso produto | A diferença-chave | Separa a confirmação da identidade, feita no vínculo inicial com a ICP-Brasil e refeita só na renovação ou na troca do aparelho, do uso, que se repete sem que foto, scan facial ou dado desnecessário saiam do aparelho. O verificador confere qualquer emissor pela mesma cadeia até a AC Raiz, sem integrar emissor por emissor, e não recebe foto, selfie nem atributo além do pedido, o que reduz o dado sensível que ele precisa guardar [6][7][11] |

#### Anotações para a discussão

- **Por que o verificador é o cliente final.** Neste produto, quem paga não é quem usa. O titular usa e não paga. Quem paga é quem tem a obrigação de verificar e perde dinheiro com fraude. A pesquisa prévia registra que o banco valoriza redução de fraude, custo de onboarding e conversão, e teme o custo de integrar muitas carteiras (seção 3). Sem verificadores, a carteira é um app que ninguém abre. O Butão mostra que o banco é o primeiro verificador a aderir [12], e o POTENTIAL testou a abertura de conta em 13 países [13].
- **Caminho inicial.** Começar pela abertura de conta, o caso em que o banco já tem obrigação clara [1], já perde dinheiro com fraude [4][5][16] e já paga por verificação. Os desbancarizados são apontados pela Serasa como as vítimas principais da fraude de documento [5]: é o público que o banco quer incluir e que hoje mais sofre com o fluxo atual. A prova de idade do ECA Digital vem logo depois: a obrigação já vale [2], mas a ANPD ainda está definindo os métodos aceitos [3][14].
- **Quem precisa aderir, e por quê.**
  - **Titular:** adere se a carteira o livrar de repetir cadastro e de "dar dados demais". A dor existe: 32% dos internautas com 16 anos ou mais receberam tentativas de golpe com seus dados pessoais, e 20% foram vítimas [18]. Que essa dor leve à adesão é **hipótese**, a validar pelo UX Researcher.
  - **Emissor da ICP-Brasil:** adere se ganhar um novo uso para o vínculo que já faz. O certificado ICP-Brasil já é um dos caminhos para a conta ouro do gov.br [9], o que mostra que o vínculo tem valor fora da assinatura. Que o emissor queira emitir para a carteira é **hipótese**.
- **Incertezas que não decido aqui.**
  - **Hipótese:** a Res. CMN 4.753/2019 aceita a prova da carteira como verificação suficiente na abertura de conta, sem nova captura [1], e a ANPD aceita a prova de idade da carteira como mecanismo confiável [3]. O valor jurídico da assinatura ICP-Brasil [19] não responde a essa pergunta. Precisa de leitura do jurídico de conformidade, e é o argumento de venda mais forte se for confirmado.
  - A credencial apresentada pode ser reconhecida por verificadores e emissores que cooperam, mesmo sem atributo revelado. A emissão em lote evita o cruzamento entre verificadores, mas não entre emissor e verificador [20]. Por isso a frase promete menos dado, e não anonimato. A viabilidade fica com a Arquiteta.
  - A prova de conhecimento zero ainda não é garantida nos formatos adotados na Europa [15]. A frase fala em "prova" e "só o dado pedido", sem prometer ZKP.
  - O banco vai querer auditar de onde vem a garantia de que a prova saiu de um aparelho íntegro e de uma chave presa a ele. É critério de compra, e a resposta técnica fica com o Desenvolvedor e a Arquiteta.
  - A regra de dados biométricos da ANPD ainda está em andamento [14]. Trato como incerteza, e não como base.
  - A ponte entre os certificados X.509 da ICP-Brasil e as credenciais verificáveis ainda não existe [7]. É pergunta técnica, e não de negócio.
- **Como mediríamos que deu certo (hipótese de métricas).**
  - Número de verificadores integrados no primeiro ano.
  - Conversão do funil de abertura de conta com a carteira, comparada ao fluxo atual. É também o teste de que o uso é mais simples do que o fluxo atual.
  - Custo por verificação.
  - Tentativas de fraude no vínculo inicial, onde o ataque vai se concentrar [4][12], e quantas vezes o cliente volta a ele, por renovação ou troca de aparelho [7].
  - Fraude por engenharia social, em que o titular é convencido a desbloquear e compartilhar. A carteira não a fecha sozinha.

### Frase da visão

Para bancos e plataformas digitais que, por lei, precisam confirmar quem é o cliente ou a idade dele, e que hoje sofrem com fraude no cadastro e guardam mais dado sensível do que precisam, a Carteira virtual biométrica é uma carteira de identidade digital no celular, em que o titular guarda as próprias credenciais e decide o que libera, e que entrega ao verificador uma prova já confirmada pela ICP-Brasil, com só o dado pedido. Diferentemente de cada empresa capturar documento e selfie por conta própria, o nosso produto confirma a identidade no vínculo inicial e, a cada uso, permite conferir qualquer emissor pela mesma cadeia de confiança, sem que o verificador receba foto, selfie nem dado além do pedido.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf), art. 2º, e [Res. BCB 5.218/2025](https://www.normasbrasil.com.br/norma/resolucao-5218-2025_478673.html) | 2019-2025 | Pesquisa prévia; art. 2º lido nesta rodada (texto extraído do PDF) | Obrigação de "verificar e validar a identidade", "inclusive mediante confrontação" com bancos de dados públicos ou privados. Não traz dispensa de captura | Elogio e crítica (Helena), resposta, posição, versão remontada (Para, que, caminho inicial, incertezas) |
| 2 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Pesquisa nova (rodada individual), conferida nesta rodada | Em vigor desde 17/03/2026. Multa de "até 10% de seu faturamento"; sem faturamento, teto de R$ 50 milhões. Para o controle de acesso a conteúdo inadequado à idade, "não basta a autodeclaração". É notícia, e não o texto da lei | Elogio (Helena), resposta, versão remontada (Para, cujo, caminho inicial) |
| 3 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) e [Olhar Digital](https://olhardigital.com.br/2026/03/17/internet-e-redes-sociais/eca-digital-entra-em-vigor-nesta-terca-saiba-o-que-muda-na-internet-brasileira/) | 2025-2026 | Pesquisa prévia e pesquisa nova (rodada individual) | Demanda por prova de idade confiável. A ANPD define os métodos aceitos | Versão remontada (Para, cujo, caminho inicial, incertezas) |
| 4 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 (publicada em 22/12/2025) | Pesquisa nova (rodada individual), conferida nesta rodada | 10.886.982 tentativas de janeiro a setembro de 2025, alta de 28,6%. "Bancos, emissores de cartões e instituições financeiras" com 60% (52,3% bancos e cartões; 7,7% financeiras). Indicador de tentativas, e não de perdas | Elogio (Helena), resposta, versão remontada (cujo, caminho inicial, métricas) |
| 5 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 (publicada em 04/09/2024; dados de abr. 2023 a fev. 2024) | Pesquisa nova (rodada individual), conferida nesta rodada | Fraude de documento "majoritariamente, na fase de abertura de conta". O diretor chama os desbancarizados de "vítimas principais" (declaração, sem percentual) | Elogio (Caio), críticas (Helena, Rafael), resposta, versão remontada (cujo, diferentemente do, caminho inicial) |
| 6 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria como dado sensível (LGPD, art. 11) e minimização | Resposta, versão remontada (cujo, O nosso produto) |
| 7 | Descrição do produto (`src/00-preparation/descricao-produto.md`) e pesquisa prévia, seções 1 e 3 | 2026 | Decisão da equipe e pesquisa prévia | Vínculo inicial na ICP-Brasil, refeito na renovação e na recuperação; o titular guarda as credenciais e decide o que libera; validação até a AC Raiz. Ponte X.509 e credencial verificável em aberto. O banco valoriza redução de fraude, custo e conversão | Resposta, posição, versão remontada (é um, que, O nosso produto, anotações) |
| 8 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Versão remontada (que) |
| 9 | [Serpro, Gov.br atinge nível inédito de proteção para usuários](https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br) | 2025 | Pesquisa prévia, relida na rodada 1 | 67,55 milhões de contas ouro, de 166 milhões de usuários ativos. A validação facial ou o certificado ICP-Brasil mudam o nível da conta "de forma definitiva" | Críticas (Helena, Rafael), elogio (Rafael), versão remontada (diferentemente do, anotações) |
| 10 | [Decreto 10.977/2022, CIN](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | CIN digital como concorrente ou emissor potencial | Versão remontada (diferentemente do) |
| 11 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar o verificador com cada carteira e cada emissor trava a adoção. Texto de fornecedor, sem dados de adoção | Críticas (Caio, Helena), resposta, versão remontada (diferentemente do, O nosso produto) |
| 12 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) e [Biometric Update 2025b, upgrade com liveness](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2025 | Pesquisa prévia | Três bancos como primeiros verificadores no Butão. Liveness reforçado depois do lançamento | Versão remontada (anotações, métricas) |
| 13 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta testada em 13 Estados-membros | Versão remontada (anotações) |
| 14 | [ANPD, Agenda Regulatória](https://www.gov.br/anpd/pt-br/assuntos/regulacao/agenda-regulatoria-1) | 2025 | Pesquisa prévia | A regra de biometria ainda está em andamento | Versão remontada (caminho inicial, incertezas) |
| 15 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não garantir desvinculação forte. A ZKP não é obrigatória | Versão remontada (incertezas) |
| 16 | [Canaltech, Fraudes com imagens no Gov.br mostram por que biometria sozinha não basta](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Pesquisa nova (conferida na rodada 1) | Deepfake montado com uma ou duas fotos, fotos impressas manipuladas. Não diz em que etapa nem com que frequência a fraude ocorre | Crítica (Rafael), versão remontada (cujo, diferentemente do, caminho inicial) |
| 17 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Pesquisa nova (conferida na rodada 1) | A leitura parcial exibe CPF e data de nascimento e não confirma a validade. A leitura completa exige internet e conta gov.br | Elogio (Caio), crítica (Helena), versão remontada (diferentemente do) |
| 18 | [Canaltech, 45 milhões de brasileiros já sofreram tentativas de golpes digitais](https://canaltech.com.br/seguranca/45-milhoes-de-brasileiros-ja-sofreram-tentativas-de-golpes-digitais-veja-os-mais-comuns/) | 2026 | Pesquisa nova (conferida na rodada 1) | Pesquisa Cetic.br 2025: 32% dos internautas com 16 anos ou mais receberam tentativas de golpe com seus dados pessoais, e 20% foram vítimas | Versão remontada (anotações) |
| 19 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Níveis de assinatura eletrônica e o valor da assinatura qualificada ICP-Brasil. Não trata da aceitação de credencial como prova de identificação bancária ou de idade | Versão remontada (incertezas) |
| 20 | [IETF RFC 9901, SD-JWT](https://www.rfc-editor.org/rfc/rfc9901.html), seção 10.1 | 2025 | Pesquisa prévia (link); seção lida nesta rodada | "Colluding Verifiers and Issuers can know when they have seen the same credential no matter what fields have been disclosed, even when none have been disclosed." A emissão em lote, com chaves e sais novos, evita o cruzamento entre verificadores, mas "cannot work for Issuer/Verifier unlinkability". Vale também para mdoc | Elogio (Helena), resposta, posição, versão remontada (O nosso produto, incertezas) |

**Busca que falhou:** tentei abrir o Regulamento (UE) 2024/1183 no EUR-Lex, para conferir se a carteira europeia é gratuita para o cidadão e o que cabe ao verificador, que seria um argumento sobre quem paga. As duas páginas voltaram vazias. Não usei o argumento. Tentei também abrir a MP 2.200-2/2001 no Planalto, para conferir o art. 10 citado pela Helena, e não obtive a página. A crítica a esse ponto se apoia só no trecho que ela transcreve.

**Fontes dos colegas não conferidas:** não abri o artigo de Zingg et al. citado pelo Caio nem a definição de compatibilidade do Android citada pelo Rafael. Não uso os números delas como argumento meu: comento só a forma como entram nas versões.
