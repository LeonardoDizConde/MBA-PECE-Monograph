# Atividade 2: crítica, defesa e negociação, rodada 2 (Marina Quintela Saraiva, PO, pilar de negócio)

Objetivo central usado: dar à atividade um produto com fronteira clara, que comece onde há quem pague e obrigação legal (banco e prova de idade), e que o titular, o verificador e o time entendam e consigam medir (objetivo da atividade mais a visão do produto [1]).

## Elogios e críticas aos demais

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- "Explica em linguagem simples" e o teste de cinco pessoas de um CRAS dão medida ao que eu só chamava de "controle do titular". Vira métrica do meu objetivo 3.
- "Dá ao verificador um resultado claro, válido ou inválido" é barato e protege a conversão do banco: o verificador que não confia volta a pedir documento e selfie [2].
- Ceder a segurança de 4 para 6 e separar o que é preferência do que é inegociável facilita fechar a rodada.

**Críticas**

- O pequeno comércio como razão para trazer o presencial agora não tem pagador. Na Europa, micro e pequenas empresas são isentas da obrigação de aceitar a carteira [9].
- O objetivo 1 dele ("o serviço, inclusive o pequeno comerciante, confia na prova") não traz medida. Sem ela, não sei se deu certo.
- A "inclusão" dele mistura a acessibilidade, que é lei [12], com o letramento e o aparelho, que são hipótese. As duas precisam de tratamentos diferentes.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- Pôr "mínimo de privacidade" ao lado da conformidade, como restrição, é a melhor forma de resolver a minha disputa 5: o mínimo deixa de ser item de votação.
- Pedir que "não é rastreador" diga quem não rastreia é uma crítica correta. A promessa vaga que eu tinha não se sustenta.
- Aceitar os meus três objetivos e deixar a interoperabilidade como meio, e não como objetivo, fecha um ponto sem custo para o negócio.

**Críticas**

- A ANPD não "recomenda" credenciais verificáveis: o documento as cita, junto com a prova de conhecimento zero, como exemplos que "não constituem solução única ou obrigatória" [4]. A objetivo 2 dela precisa dizer "cita", e não "exige".
- "Só aceita pedido de verificador identificado" bloqueia o verificador que ainda não está em nenhum cadastro. Não existe cadastro de verificadores no Brasil que eu tenha encontrado, e ninguém disse quem o mantém nem quem paga (opinião da minha área).
- Pede que eu tire as métricas dos objetivos por serem "da minha área". Justamente por serem da minha área, elas ficam (inegociável 3).

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- Cede o presencial para "ainda não" e pede só que o formato não o impeça. É o que eu propus, e assino.
- O "faz" que detecta câmera virtual e vídeo injetado no vínculo inicial protege o objetivo de reduzir fraude cadastral, que é o que o banco compra [5][11 dele].
- "Avisa quando o verificador não está registrado", em vez de bloquear, protege o titular sem travar a adesão.

**Críticas**

- O objetivo 1 dele manda a dúvida "se a prova atende à Res. CMN 4.753 e ao ECA Digital" para o negócio, e a resposta já está registrada: o banco verifica e responde pela abertura [3]. Não cabe ao produto prometer "cumpre".
- A credencial em lote só no aparelho simples, sem custo de emissão nem pagador, continua sem dono. O teste dele cobre o aparelho, mas não o custo.
- Pôr acessibilidade como categoria votável (nível 8) mistura obrigação legal com preferência [12]. Não pode perder a votação.

## Resposta às críticas recebidas

- **Aceito (Caio):** "explica em linguagem simples" entra em "faz". O resultado claro para o verificador entra em "faz". A tela de consentimento é testada com o público antes de valer, e o método fica com ele. Medida: percentual que responde certo a "o que você acabou de compartilhar?".
- **Aceito (Caio):** o objetivo 3 cobre controle e entendimento do titular, com a medida do teste.
- **Rejeito (Caio):** presencial no MVP e o pequeno comerciante como razão. Sem pagador e sem obrigação (inegociável 1) [9].
- **Aceito (Helena):** a redação "não é rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada", o "nunca" de registro de uso fora do aparelho e o "ainda não" de desvinculação forte. O mínimo de privacidade vai para a linha de restrições.
- **Aceito (Helena e Rafael):** o histórico guardado só no aparelho, atrás do desbloqueio.
- **Aceito (Helena):** a fonte Migalhas é opinião e não sustenta um "nunca". Retiro o item "nunca usa os dados para outra finalidade" do quadro. Ele reaparece apenas como restrição, a partir da ANPD, que cita o art. 13 do ECA Digital: o dado da aferição de idade só serve a essa finalidade [4].
- **Aceito (Rafael):** "nunca aceita senha, SMS ou e-mail no lugar da biometria ou do bloqueio de tela" e o "faz" anti-injeção no vínculo inicial, com exigência ao PSBio onde a captura for dele.
- **Aceito (Rafael):** "avisa quando o verificador não está identificado". **Rejeito (Helena):** "só aceita pedido de verificador identificado", até haver quem mantenha o cadastro e quem pague.
- **Aceito (Rafael e Caio):** unir compatibilidade e desempenho em celular simples numa categoria.
- **Aceito, contra mim:** o meu "cumpre a Res. CMN 4.753" prometia mais do que posso afirmar. O objetivo 1 passa a dizer "que o banco possa usar para cumprir", com a responsabilidade no banco [3].
- **Rejeito (Helena):** tirar as métricas dos objetivos. **Rejeito (Rafael):** acessibilidade votável (inegociável 2).
- **Não avalio:** integridade do aparelho a cada apresentação (Helena contra Rafael). É técnico e fica com os dois. Peço só que a solução não ponha custo por uso no emissor sem pagador.

## Defesa e negociação

### Inegociáveis

Os três da rodada 1 permanecem. Nenhum argumento novo mostrou que um deles não se sustenta.

1. **O que é:** o MVP começa pelos dois casos em que há quem pague e obrigação legal com prazo: abertura de conta (banco) e prova de idade (plataforma sujeita ao ECA Digital), pelo canal remoto. **Permanece.**
    - **Por que:** produto de vários lados sem verificador pagante não decola. No Butão, os bancos foram os primeiros a adotar [8], e na Europa o custo de integração recai sobre quem verifica [6]. A obrigação legal cria a demanda [3][4].
    - **Importância para o produto:** sem um primeiro cliente que pague, não há carteira em uso, e o titular não tem onde usá-la.
2. **O que é:** obrigação legal é restrição, e não categoria de trade-off nem objetivo (LGPD, ECA Digital, Res. CMN 4.753 e acessibilidade da LBI). **Permanece, com uma precisão:** a ANPD lista a vedação à rastreabilidade e ao uso secundário entre as garantias mínimas de privacidade do decreto do ECA Digital [4]. Isso reforça a linha de restrições, e não a muda.
    - **Por que:** é princípio do meu perfil separar obrigação de preferência [3][4][10][12].
    - **Importância para o produto:** se a conformidade entra no ranking, ela pode perder a votação, e um produto fora da lei não é vendável a banco.
3. **O que é:** cada objetivo diz quem ganha e como se mede. **Permanece.**
    - **Por que:** sem medida, não sei se deu certo nem consigo priorizar o backlog (opinião da minha área, a partir do Scrum Guide: o Product Goal precisa ser mensurável na prática).
    - **Importância para o produto:** é o que permite mostrar resultado ao banco e à plataforma que pagam.

### Pontos em disputa

**1. Verificação presencial e offline**

- **Ponto:** o presencial sem internet entra agora ou depois?
- **Minha resposta:** "ainda não faz".
- **Por que coloquei:** os dois primeiros casos pagos são on-line [3][4].
- **Importância para o produto:** provar valor cedo com quem paga.
- **Resposta dos demais:** Rafael e Helena: "ainda não", com o formato que não feche a porta (ISO 18013-5). Caio: a sequência é do negócio e da técnica; quando entrar, a tela do verificador é testada.
- **Minha posição:** não cedo no MVP (inegociável 1). Cedo no resto: o formato permite o presencial depois, e a tela do verificador é testada quando ele entrar.
- **Proposta que eu assinaria:** "ainda não faz: apresentação presencial sem internet; quando entrar, pela ISO 18013-5 e com a tela do verificador testada". **Fechado: os quatro convergem.**

**2. Objetivos de negócio**

- **Ponto:** quais são os três objetivos.
- **Minha resposta:** banco, plataforma de idade e menos dado sensível com controle do titular, cada um com medida.
- **Por que coloquei:** são os resultados que alguém paga para ter [3][4][10].
- **Importância para o produto:** orientam a venda e o backlog.
- **Resposta dos demais:** Helena assina os meus três, com o valor jurídico explícito no 1. Rafael aceita o objetivo 2 dele como menos dado sensível. Caio quer controle e entendimento (objetivo 2 dele) e inclusão (objetivo 3 dele).
- **Minha posição:** cedo em parte. Aceito o valor jurídico da assinatura ICP-Brasil no objetivo 1 [18] e o entendimento do titular no objetivo 3, com a medida do teste. Não aceito um objetivo próprio de inclusão: é restrição (acessibilidade) mais métrica (inegociáveis 2 e 3).
- **Proposta que eu assinaria:** os três objetivos da versão remontada, com a inclusão medida dentro do objetivo 3.

**3. Conformidade e acessibilidade no trade-off**

- **Ponto:** entram no ranking ou ficam como restrição?
- **Minha resposta:** restrição, fora do ranking.
- **Por que coloquei:** obrigação com lei não é escolha [3][4][12].
- **Importância para o produto:** a conformidade e a acessibilidade nunca perdem uma votação.
- **Resposta dos demais:** Helena: assina, com o mínimo de privacidade ao lado. Caio: assina "fora da troca" e mantém a linha na tabela para o voto. Rafael: mantém acessibilidade em 8 no ranking.
- **Minha posição:** não cedo (inegociável 2). Cedo o que a lei não cobre: a inclusão por celular simples e pouco letramento vira categoria própria no ranking, que é o que Caio queria e a lei não garante [12].
- **Proposta que eu assinaria:** acessibilidade (LBI), conformidade e o mínimo de privacidade na linha de restrições. No ranking, "Inclusão além da lei (celular simples e pouco letramento)".

**4. Posição da segurança**

- **Ponto:** segurança no topo?
- **Minha resposta:** topo, "contra fraude, inclusive a que chega pela pessoa".
- **Por que coloquei:** é o que o banco compra; cerca de 60% das tentativas de fraude estão nos bancos [5].
- **Importância para o produto:** prova fraudável não tem valor de venda.
- **Resposta dos demais:** Caio cedeu para 6. Helena e Rafael: topo.
- **Minha posição:** não cedo (inegociável 1: sem segurança, o banco não compra). A discordância sobrante é de voto, e a ordem única é feita depois.
- **Proposta que eu assinaria:** segurança no topo no meu voto. Fechado com os quatro.

**5. Privacidade, inclusão e celular simples no ranking**

- **Ponto:** qual peso dar a cada uma.
- **Minha resposta:** privacidade além do mínimo em 5 e celular simples em 4.
- **Por que coloquei:** o mínimo já está nos "nunca" [2]; ir além tem custo técnico em aberto [11]. Perder titular no primeiro passo derruba a conversão do banco [17].
- **Importância para o produto:** não atrasar o MVP por uma promessa que ainda não se entrega, sem perder quem não passa do primeiro passo.
- **Resposta dos demais:** Helena: privacidade 6. Rafael: 7. Caio: 4, com inclusão no topo. Rafael põe compatibilidade em 6.
- **Minha posição:** cedo em parte. Junto "celular simples" e "pouco letramento" numa categoria e a subo para 5, acima da privacidade além do mínimo, que desce para 4 porque o mínimo virou restrição. Não é inegociável, é voto.
- **Proposta que eu assinaria:** a ordem da versão remontada.

**6. Verificador identificado e cadastro**

- **Ponto:** a carteira só aceita pedido de verificador identificado, ou mostra e avisa?
- **Minha resposta:** não tinha o item.
- **Por que coloquei:** não coloquei. Vejo risco de negócio: o verificador pequeno que não está em cadastro nenhum fica de fora, e o cadastro tem custo sem pagador.
- **Importância para o produto:** o primeiro verificador precisa conseguir aderir (inegociável 1).
- **Resposta dos demais:** Helena: "só aceita". Rafael: mostra quem pede se registrado e avisa se não. Caio: mostra quem pede.
- **Minha posição:** cedo em parte. Aceito mostrar quem pede e avisar quando não está identificado. Não aceito bloquear antes de saber quem mantém o cadastro e quem paga.
- **Proposta que eu assinaria:** "faz: mostra quem pede e avisa quando o verificador não está identificado". "Só aceita pedido de verificador identificado" fica como dúvida para a Arquiteta, com a pergunta "quem mantém o cadastro?".

**7. Credencial em lote por verificador**

- **Ponto:** entra em "faz"?
- **Minha resposta:** "ainda não", até haver custo e pagador.
- **Por que coloquei:** o custo de emissão em lote é recorrente e sem pagador definido [16].
- **Importância para o produto:** custo para o emissor sem receita.
- **Resposta dos demais:** Helena: "faz", como hipótese de custo a medir. Rafael: "faz" condicionado a teste em aparelho simples. Caio: pede que o efeito em celular simples seja medido.
- **Minha posição:** cedo em parte. A condição do Rafael e o teste do Caio são aceitos. Acrescento a estimativa de custo e de quem paga.
- **Proposta que eu assinaria:** "ainda não faz: emite credenciais em lote por verificador", com três condições para virar "faz": teste em aparelho simples (Rafael e Caio), estimativa de custo e definição de quem paga (minha). Se Helena já assina "condicionado", é a mesma coisa.

**8. Assinatura de documentos**

- **Ponto:** "ainda não" ou "não é"?
- **Minha resposta:** "não é assinador de documentos", cedido na rodada 1.
- **Por que coloquei:** não há pagador nem obrigação que justifique manter a porta aberta [14].
- **Importância para o produto:** escopo enxuto.
- **Resposta dos demais:** Helena: "não é" na versão dela e "ainda não" no "não faz". Ninguém mais trata.
- **Minha posição:** cedo (já cedido).
- **Proposta que eu assinaria:** "não é: assinador de documentos". Como Helena também aceita "ainda não", a redação é só forma.

### Pontos de acordo

- Carteira de identidade digital no celular, controlada pelo titular, ancorada na ICP-Brasil e em padrões abertos.
- Não é documento oficial nem substituto da CIN; não é emissor de identidade; não é base central de biometria nem validação facial remota.
- Mostra o pedido em obrigatório e opcional, entrega só o dado ou a prova necessária e deixa os opcionais desmarcados.
- Nunca envia foto ou biometria; nunca compara o rosto a cada uso; nunca recupera por SMS ou e-mail; chave presa ao hardware, sem cópia para a nuvem.
- O verificador confere a revogação sem consultar o emissor a cada uso, e o histórico fica só no aparelho do titular.
- ZKP e desvinculação forte ficam para depois; "prova de idade" quer dizer divulgação seletiva.
- O presencial sem internet fica para depois, em formato que o permita.
- Escalabilidade é a categoria de menor peso, ou quase, para os quatro.

## Posição e convergência

- **Cedo:** a redação de "rastreador de uso", o histórico no aparelho, o "faz" de linguagem simples, o resultado claro para o verificador, o anti-injeção no vínculo e a categoria única de inclusão além da lei. Retiro o "nunca outra finalidade" da tabela por falta de fonte própria.
- **Cedo em parte:** o aviso de verificador não identificado (sem bloquear), o objetivo 3 (controle e entendimento do titular) e a credencial em lote (ainda não, com três condições).
- **Não cedo:** banco e prova de idade on-line primeiro (inegociável 1), obrigação legal fora do ranking (inegociável 2), objetivo sem medida não entra (inegociável 3).
- **Mudou na remontada:** o quadro ganha seis itens dos colegas e perde um. Os objetivos 1 e 3 mudam de redação. O trade-off passa a oito categorias, com a inclusão nova.

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho) [1]

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| Tema | É | Não é | Faz | Não faz |
|---|---|---|---|---|
| Natureza | Carteira de identidade digital no celular [1]; controlada pelo titular [2] | Documento oficial nem substituto da CIN [13]; emissor de identidade [2]; assinador de documentos [14]; carteira de pagamentos | Guarda credenciais assinadas por emissores da ICP-Brasil [2] | **(ainda não)** Faz verificação presencial sem internet; quando entrar, pela ISO 18013-5 [20] |
| Confiança | Ancorada na ICP-Brasil [18]; baseada em padrões abertos [20] | Base central de biometria [10]; serviço de validação facial remota [1]; rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada [19] | Permite ao verificador validar a prova até a AC Raiz [2]; confere a revogação sem consultar o emissor a cada uso [19]; aceita o bloqueio de tela no celular sem biometria forte [1]; detecta câmera virtual e vídeo injetado no vínculo inicial, com exigência ao PSBio onde a captura for dele (hipótese a confirmar com a Arquiteta) | **(nunca)** Refaz a comparação facial a cada uso [2]; **(nunca)** recupera a carteira sem refazer o vínculo inicial, nem por SMS ou e-mail [2]; **(nunca)** aceita senha, SMS ou e-mail no lugar da biometria ou do bloqueio de tela |
| Dados e privacidade | Transparente sobre quem pede e o que pede [2][21] | | Mostra o pedido separado em obrigatório e opcional, em linguagem simples [2]; deixa os opcionais desmarcados por padrão; entrega só o dado ou a prova pedida [2]; confirma o titular no próprio aparelho [1]; mostra quem pede e avisa quando o verificador não está identificado [21]; mostra ao titular, só no aparelho e atrás do desbloqueio, com quem compartilhou e quando [9] | **(nunca)** Envia foto, selfie ou biometria ao verificador [2][10]; **(nunca)** compartilha um opcional sem a escolha do titular [2]; **(nunca)** guarda registro de uso fora do aparelho; **(ainda não)** garante desvinculação forte [11] ou emite credencial em lote por verificador, que só vira "faz" após teste em aparelho simples, estimativa de custo e definição de quem paga [16] |
| Mercado e escopo | Produto de três lados: titular, emissor e verificador [6]; gratuito para o titular (hipótese, como na Europa [9]); acessível e compatível com celular simples [12][17] | Fornecedor de KYC completo [3]; plataforma genérica sem verificador definido | Atende a abertura de conta como primeiro caso [3][8]; atende à prova de idade do ECA Digital [4][16]; dá ao verificador, inclusive o leigo, um resultado claro de válido ou inválido | **(nunca)** Decide pelo banco se a conta é aberta [3] |

#### Anotações para a discussão

- **Não é substituto da CIN.** A CIN é o documento oficial [13]. O nosso espaço é a prova mínima e assinada, o que a CIN hoje não entrega [1].
- **Não é fornecedor de KYC completo.** A análise de risco e de lavagem fica com o banco, que responde pela abertura [3].
- **Gratuito para o titular é hipótese.** Na Europa, a carteira tem de ser gratuita para as pessoas [9]. Quem paga é quem tem a obrigação de verificar; o modelo de cobrança segue aberto.
- **Presencial fica para depois.** Os dois primeiros casos são on-line. O formato escolhido não pode impedi-lo mais tarde (decisão técnica da Arquiteta e do Dev).
- **Lote por verificador.** Fica em "ainda não" até haver teste, custo estimado e pagador [16].
- **Cadastro de verificadores.** Dúvida para a Arquiteta: quem o mantém e quem paga? Até lá, a carteira avisa, e não bloqueia.
- **Uso do dado da prova de idade.** A ANPD, em orientação preliminar, cita o art. 13 do ECA Digital: o dado só serve à aferição [4]. Tratado como restrição, não como item do quadro.

### Objetivos

1. Dar ao banco uma prova de identidade assinada na ICP-Brasil, que a lei presume verdadeira em relação a quem assina [18], e que ele possa usar para cumprir a verificação da Res. CMN 4.753, sem guardar documento e selfie. A responsabilidade pela abertura segue com o banco [3]. Medida: conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual.
2. Dar às plataformas uma prova de idade que atenda ao ECA Digital, sem expor a identidade do usuário [4][15]. Medida: número de plataformas integradas no primeiro ano, sem integração carteira a carteira.
3. Fazer o verificador receber e guardar menos dado sensível, com o titular escolhendo e entendendo o que entrega [2][10]. Medida: campos recebidos por verificação, comparados ao cadastro atual; taxa de opcionais recusados; percentual de pessoas, inclusive de baixo letramento em celular simples, que respondem certo a "o que você acabou de compartilhar?".

**Descartados na releitura:**

- "Ganhar verificadores" e "ser aceita sem integração": são condições e métricas dos objetivos 1 e 2.
- "Ser adotada por quem tem pouco letramento ou deficiência": a acessibilidade é obrigação [12]; a adoção nesse público é métrica do objetivo 3.
- "Usar prova de conhecimento zero", "funcionar offline" e "reduzir fraude de forma isolada": são meios ou efeitos.

### Trade-offs

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança contra fraude, inclusive a que chega pela pessoa [5] | 8 |
| Integração do verificador por padrões abertos [6][7][20] | 7 |
| Usabilidade (inclui entender o que se compartilha) | 6 |
| Inclusão além da lei (celular simples e pouco letramento) [17] | 5 |
| Privacidade além do mínimo [11] | 4 |
| Entrega rápida (tempo até o mercado) | 3 |
| Funcionamento offline na apresentação presencial | 2 |
| Escalabilidade | 1 |

**Restrições, fora do ranking:** LGPD, ECA Digital (com a vedação à rastreabilidade e ao uso secundário [4]), Res. CMN 4.753, acessibilidade (LBI) e o mínimo de privacidade: biometria não sai do aparelho, o emissor não é consultado no uso e não há registro de uso fora do aparelho [3][4][10][12]. São obrigações e garantias de desenho, e não trocas.

#### Por que esta ordem

- **Segurança (8).** É o que o banco compra; cerca de 60% das tentativas de fraude estão nos bancos [5].
- **Integração do verificador (7).** Sem verificador, ninguém abre a carteira; integrar carteira por carteira trava a adoção [6][7].
- **Usabilidade (6).** Cada passo a mais derruba a conversão do funil do banco (experiência própria).
- **Inclusão além da lei (5).** Quem não consegue instalar ou entender sai do funil no primeiro passo [17].
- **Privacidade além do mínimo (4).** O mínimo virou restrição; ir além tem custo técnico em aberto [11].
- **Entrega rápida (3).** Provar valor cedo, mas não à custa do que vem acima.
- **Offline (2) e escalabilidade (1).** Vêm depois dos primeiros verificadores on-line.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Carteira no celular; bloqueio de tela sem biometria forte; CIN mostra mais do que o necessário | Objetivo central, quadro, anotações |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Titular decide; obrigatório e opcional; biometria só no vínculo; recuperação refaz o vínculo | Críticas, quadro, objetivo 3 |
| 3 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) e [Res. BCB 5.218/2025](https://www.normasbrasil.com.br/norma/resolucao-5218-2025_478673.html) | 2019-2025 | Pesquisa prévia | O banco verifica a identidade e responde pela abertura | Críticas, inegociáveis, quadro, objetivo 1, restrições |
| 4 | [ANPD, Mecanismos confiáveis de aferição de idade, orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia (aberta nesta rodada com extração de texto) | Cita credenciais verificáveis e ZKP como exemplos, "não solução única ou obrigatória"; o provedor recebe só a confirmação da condição etária; o decreto prevê vedação à rastreabilidade e ao uso secundário; o art. 13 limita o dado à aferição. Documento preliminar | Críticas à Helena, inegociável 2, quadro, objetivo 2, restrições |
| 5 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Pesquisa nova (via visão do produto) | Cerca de 60% das tentativas em bancos e financeiras | Disputa 4, objetivo 1, trade-offs |
| 6 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Inegociável 1, quadro, trade-offs |
| 7 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta em 13 países, só com padrões comuns aplicados com rigor | Trade-offs |
| 8 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Bancos foram os primeiros verificadores no Butão | Inegociável 1, quadro |
| 9 | [Freshfields, The EUDI Wallet is coming](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/the-eudi-wallet-is-coming-what-businesses-need-to-know-102mvuy) | 2026 | Pesquisa nova | Carteira gratuita para as pessoas; o usuário rastreia as próprias ações; micro e pequenas empresas isentas da obrigação de aceitar | Críticas ao Caio, quadro, anotações |
| 10 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado sensível (LGPD, art. 11) | Quadro, objetivo 3, restrições |
| 11 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | Formatos atuais podem não garantir desvinculação | Quadro, trade-offs |
| 12 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | Críticas, inegociável 2, quadro, restrições |
| 13 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | CIN como documento oficial | Quadro, anotações |
| 14 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Assinatura eletrônica é outro uso e outro mercado | Disputa 8, quadro |
| 15 | [MJ, Minuta de guia orientativo de aferição de idade](https://www.gov.br/mj/pt-br/assuntos/noticias/eca-digital-impulsiona-debate-sobre-credenciais-verificaveis-para-protecao-on-line-de-criancas-e-adolescentes/GuiaOrientativoMecanismosdeAferiodeIdade.pdf) | 2025 | Pesquisa prévia | Cita credenciais verificáveis; ainda é minuta | Objetivo 2 |
| 16 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade; provas de uso único criam custo de emissão em lote | Disputa 7, quadro, anotações |
| 17 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidades digitais acompanham a escolaridade e o aparelho | Disputa 5, quadro, trade-offs |
| 18 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Pesquisa nova (via visão do produto) | Declarações assinadas na ICP-Brasil presumem-se verdadeiras em relação a quem assina | Objetivo 1, quadro |
| 19 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Pesquisa nova (via visão do produto) | Revogação por lista, sem consultar o emissor a cada uso | Quadro |
| 20 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) e [ISO 18013-5](https://www.iso.org/standard/69084.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação; presencial pela ISO 18013-5 | Disputa 1, quadro, trade-offs |
| 21 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng) | 2024-2025 | Pesquisa prévia e pesquisa nova | O verificador se identifica, registra o uso pretendido e não pede além dele | Disputa 6, quadro |

Incertezas registradas:

- Conferi o PDF da ANPD [4] nesta rodada. Ele cita credenciais verificáveis e ZKP como exemplos e diz que não são solução única nem obrigatória. A Helena afirmou que ele "recomenda"; isso foi mais do que o texto diz. Continua sendo orientação preliminar, e eu a trato como incerteza regulatória.
- O Migalhas, usado na rodada 1, foi retirado: é texto de opinião e o artigo da lei não foi conferido pela fonte.
- Não abri o texto do HAIP sobre emissão em lote, citado pela Helena e pelo Rafael. Continua como hipótese.
- Não encontrei, nas fontes da equipe, um cadastro brasileiro de verificadores. A pergunta "quem mantém e quem paga" segue aberta.
