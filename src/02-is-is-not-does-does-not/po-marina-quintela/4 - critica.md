# Atividade 2: crítica, defesa e negociação, rodada 3 de 3 (Marina Quintela Saraiva, PO, pilar de negócio)

Objetivo central usado (o mesmo das rodadas anteriores): dar à atividade um produto com fronteira clara, que comece onde há quem pague e obrigação legal (banco e prova de idade), e que o titular, o verificador e o time entendam e consigam medir (objetivo da atividade mais a visão do produto [1]).

Nesta rodada não fiz pesquisa nova. Tentei reabrir o PDF da ANPD [4], mas o link devolveu uma página HTML, e não o texto. O que digo sobre ele vem da leitura da rodada 2.

## Elogios e críticas aos demais

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- Separar o critério de lançamento ("quem usa leitor de tela, celular de entrada ou tem pouco letramento completa o compartilhamento sozinho") da lei e do ranking dá ao público de inclusão um dono e uma medida barata: cinco pessoas de um CRAS.
- Ceder o objetivo próprio de inclusão e adotar os meus três objetivos, pedindo só a medida de compreensão no 3, fecha o ponto sem custo para o negócio.
- Pedir texto testado para o aviso "verificador não registrado" protege a adesão: aviso ignorado não protege ninguém.

**Críticas**

- O critério de lançamento entra na mesma linha das "restrições". Lei e critério de equipe não são a mesma coisa, e misturá-los apaga a diferença que o meu perfil exige entre obrigação e preferência.
- A categoria "Escalabilidade" em 2, acima do offline, é justificada como "fora da minha área". Sem razão, é voto sem argumento (opinião da minha área).
- "Cobrar do titular excluiria o público de baixa renda" é hipótese e está marcada como tal. Falta dizer quem então paga; a PO responde que quem tem a obrigação de verificar [9].

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- Definir "válido" (assinatura confere até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e dizer o que ele **não** quer dizer protege o banco de ler mais do que o resultado afirma.
- Condicionar o lote a custo e a teste, e separar o caso do banco do caso da prova de idade, dá ao lote uma razão e um prazo. Isso é o que eu cobrava.
- Abrir o PDF da ANPD e corrigir a própria frase da rodada 1 ("não diz dados brutos") é o tipo de conferência que sustenta uma posição.

**Críticas**

- "Sem parecer jurídico, a prova de idade deixa de prometer 'aceita pelo ECA Digital'" é a conclusão certa, mas o quadro dela ainda escreve "aceita pelo ECA Digital" no objetivo 2. A promessa e a ressalva estão em lugares diferentes.
- "Só aceita pedido de verificador identificado" continua sem dizer quem mantém o registro e quem paga. Ela mesma marca isso como aberto [21].
- A leitura de que a vedação da ANPD alcança o cruzamento entre verificadores é dela, e ela a marca como hipótese. Eu não consegui reabrir o texto para conferir a frase "correlação entre acessos".

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- "Nenhum caminho alternativo mais fraco" cobre o vínculo inicial e o fallback. É o ataque que protege o objetivo 1, a fraude cadastral.
- Perguntar quem ajuda a refazer o vínculo, em vez de inventar a resposta, aponta uma lacuna que é de negócio: cada recuperação tem custo.
- Marcar o que ele não abriu (Serasa, Freshfields, AEPD) e rebaixar o argumento a opinião é a conduta certa.

**Críticas**

- Ele põe "compatibilidade em celular simples" em 7, acima de privacidade e de usabilidade, sem dizer quanto isso custa em prazo. É voto, mas o MVP precisa de um limite (opinião da minha área).
- "Só aceita pedido assinado por verificador identificado" é mais forte que a minha versão. Ele diz que no MVP não há pequeno comércio sem registro; isso vale só se o registro existir e alguém o mantiver.
- "Funcionar em aparelho simples" exige teste em aparelho de até R$ 1.000. O número é dele, sem fonte (hipótese dele).

## Resposta às críticas recebidas

- **Aceito (Caio):** critério de lançamento de inclusão e de consentimento, mas em linha própria, separada da lei. Rejeito só a mistura com a lista de restrições legais.
- **Aceito (Helena):** o lote é o candidato a cumprir a vedação à rastreabilidade na prova de idade. O objetivo 2 deixa de prometer "atende ao ECA Digital" e passa a dizer "possa usar para cumprir, conforme parecer jurídico", como já faço com a Res. CMN 4.753 [3][4].
- **Aceito (Helena e Rafael):** "só aceita pedido assinado de verificador identificado", com condição de custo (ponto 2).
- **Aceito (Helena e Rafael):** "nunca copia a chave" e "nunca chama terceiro a cada apresentação" entram no quadro. Eu os tinha só nos pontos de acordo, e não na tabela. A escolha técnica é deles.
- **Aceito (Rafael):** o número "cerca de 60% das tentativas de fraude em bancos" [5] não foi reaberto por mim nesta rodada. Retiro o peso dele. A ordem não depende dele, porque os quatro põem a segurança no topo.
- **Rejeito (Rafael):** "falta a linha do aparelho sem biometria forte". Ela já está no "faz": bloqueio de tela quando não há biometria forte [1]. Acrescento que a chave continua no hardware.
- **Rejeito (Rafael e Helena):** a ordem fina de compatibilidade (7 e 3). É voto, e a ordem única sai da equalização. Não é inegociável.
- **Não avalio:** integridade do aparelho (Helena e Rafael já convergem: no vínculo e na renovação, e só checagem local na apresentação). É técnico. Mantenho o pedido de que não haja custo por uso para o emissor sem pagador.

## Defesa e negociação

### Inegociáveis

Os três da rodada 2 **permanecem**. Nenhum argumento novo mostrou que algum não se sustenta.

1. **O que é:** o MVP começa pelos dois casos em que há quem pague e obrigação legal com prazo: abertura de conta (banco) e prova de idade (plataforma sujeita ao ECA Digital), pelo canal remoto. **Permanece.**
    - **Por que:** produto de vários lados sem verificador pagante não decola. No Butão, os bancos foram os primeiros a adotar [8], e na Europa o custo de integração recai sobre quem verifica [6]. A obrigação legal cria a demanda [3][4].
    - **Importância para o produto:** sem um primeiro cliente que pague, não há carteira em uso, e o titular não tem onde usá-la.
2. **O que é:** obrigação legal é restrição, e não categoria de trade-off nem objetivo (LGPD, ECA Digital, Res. CMN 4.753, acessibilidade da LBI e o mínimo de privacidade). **Permanece.**
    - **Por que:** é princípio do meu perfil separar obrigação de preferência [3][4][10][12].
    - **Importância para o produto:** se a conformidade entra no ranking, ela pode perder a votação, e um produto fora da lei não é vendável a banco.
3. **O que é:** cada objetivo diz quem ganha e como se mede. **Permanece.**
    - **Por que:** sem medida, não sei se deu certo nem consigo priorizar o backlog (opinião da minha área, a partir do Scrum Guide: o Product Goal precisa ser mensurável na prática).
    - **Importância para o produto:** é o que mostra resultado ao banco e à plataforma que pagam.

### Pontos em disputa

**1. Credencial em lote por verificador**

- **Ponto:** o lote entra, e para qual caso?
- **Minha resposta:** "ainda não faz", com três condições para virar "faz" (teste em aparelho simples, estimativa de custo, quem paga).
- **Por que coloquei:** o custo de emissão em lote é recorrente e sem pagador definido [16].
- **Importância para o produto:** evitar custo para o emissor sem receita.
- **Resposta dos demais:** Helena: "faz" para a prova de idade, condicionado a custo e a teste; "ainda não" para o banco. Rafael: "ainda não", com protótipo em aparelho de até R$ 1.000 e dono do custo. Caio: pede medida em celular simples.
- **Minha posição:** cedo em parte. Aceito o argumento da Helena: a prova de idade precisa de um mecanismo contra o cruzamento de usos, e o lote é o candidato [4]. Não cedo o que a lei não cobre: lançar o lote antes de custo e de pagador. Não toca meu inegociável 1, porque a prova de idade segue no primeiro conjunto de casos; o que fica condicionado é a **promessa** "cumpre o ECA Digital".
- **Proposta que eu assinaria:** "(ainda não) lote por verificador: candidato para a prova de idade, não para a identidade no banco. Vira 'faz' após teste em aparelho simples, estimativa de custo e definição de quem paga". Se as condições falharem, vale a saída da Helena: a prova de idade não promete "cumpre o ECA Digital" sem parecer jurídico. **Fechado: os quatro convergem.** A leitura de que a vedação alcança o cruzamento entre verificadores é da Helena e fica com o jurídico.

**2. Verificador identificado e cadastro**

- **Ponto:** a carteira só aceita pedido de verificador identificado, ou mostra e avisa?
- **Minha resposta:** "mostra quem pede e avisa quando o verificador não está identificado", sem bloquear.
- **Por que coloquei:** o verificador pequeno que não está em cadastro nenhum ficaria de fora, e o cadastro tem custo sem pagador.
- **Importância para o produto:** o primeiro verificador precisa conseguir aderir (inegociável 1).
- **Resposta dos demais:** Helena e Rafael: "só aceita pedido assinado de verificador identificado". Caio: mostra quem pede e avisa, com texto testado.
- **Minha posição:** cedo. No MVP os verificadores são bancos e plataformas, que eu consigo identificar e levar a aderir; o pequeno comércio não é o primeiro verificador. Isso não fere o inegociável 1. Peço só uma condição de negócio: o mecanismo escolhido não pode criar um cadastro novo com custo sem pagador antes do primeiro verificador.
- **Proposta que eu assinaria:** "faz: só aceita pedido assinado por verificador identificado e mostra quem pede; quando recusa, avisa o titular em texto testado". O mecanismo é da Arquiteta e do Dev. "Quem mantém o registro e quem paga" fica como dúvida de governança. **Fechado: os quatro convergem, com a condição de custo.**

**3. Inclusão e critérios de lançamento**

- **Ponto:** como tratar leitor de tela, celular de entrada, pouco letramento e consentimento compreendido.
- **Minha resposta:** acessibilidade é restrição (lei); a inclusão além da lei é categoria do ranking.
- **Por que coloquei:** a lei cobre a acessibilidade [12], mas não o letramento nem o aparelho; isso é hipótese de adoção [17].
- **Importância para o produto:** quem não passa do primeiro passo derruba a conversão do banco.
- **Resposta dos demais:** Caio: critério de lançamento, fora do ranking, com teste de cinco pessoas; consentimento testado antes de valer. Helena e Rafael: restrição de lançamento; Rafael também quer o teste no aparelho de entrada.
- **Minha posição:** cedo. Aceito o critério de lançamento e a tela de consentimento testada, que são baratos e medidos. Mantenho a diferença: lei é uma coisa, critério de equipe é outra, em linhas separadas (inegociável 2). A categoria "Inclusão além da lei" some do ranking, porque o critério cobre o letramento e a categoria de aparelho simples (a de Caio e Rafael) cobre o aparelho.
- **Proposta que eu assinaria:** três blocos fora do ranking: restrições legais, garantias de desenho e critérios de lançamento (inclusão e consentimento). No ranking, a categoria única "Compatibilidade e desempenho em aparelho simples". **Fechado: os quatro convergem.**

**4. Ordem do ranking**

- **Ponto:** a ordem das categorias.
- **Minha resposta:** segurança 8, integração do verificador 7, usabilidade 6, compatibilidade em aparelho simples 5, privacidade além do mínimo 4, entrega rápida 3, offline 2, escalabilidade 1.
- **Por que coloquei:** o banco compra segurança; sem verificador, ninguém abre a carteira [6][8]; cada passo a mais derruba a conversão (experiência própria).
- **Importância para o produto:** diz o que perde quando duas coisas colidem.
- **Resposta dos demais:** os quatro põem a segurança no topo. Compatibilidade: Caio 5, Rafael 7, Helena 3. Privacidade além do mínimo: Helena 5, Rafael 6, Caio 4. Integração: Helena 6, Caio 3, Rafael 4.
- **Minha posição:** cedo. A diferença restante é de voto, e a ordem única é feita depois, não por mim. Nada aqui toca um inegociável.
- **Proposta que eu assinaria:** a ordem da versão remontada como o meu voto, com segurança no topo. **Fechado: sem impasse.** As divergências numéricas vão para a equalização.

**5. Redação dos objetivos de negócio**

- **Ponto:** o que cada objetivo promete sobre a lei.
- **Minha resposta:** os três objetivos, cada um com a medida.
- **Por que coloquei:** são os resultados que alguém paga para ter [3][4][10].
- **Importância para o produto:** orientam venda e backlog.
- **Resposta dos demais:** Helena e Rafael assinam os três. Helena e Rafael pedem a ressalva de que quem decide se cumpre a lei é o banco ou o jurídico. Caio: medida de compreensão no 3.
- **Minha posição:** cedo. O objetivo 2 passa a dizer "possa usar para cumprir o ECA Digital, conforme parecer jurídico", igual ao 1. As medidas ficam (inegociável 3).
- **Proposta que eu assinaria:** os três objetivos da versão remontada. **Fechado: os quatro convergem.**

**6. Integridade do aparelho e do app**

- **Ponto:** quando conferir a integridade, e com quem.
- **Minha resposta:** não tinha o item.
- **Por que coloquei:** não coloquei. É decisão técnica.
- **Importância para o produto:** só me importa que a solução não ponha custo por uso no emissor sem pagador.
- **Resposta dos demais:** Helena e Rafael: no vínculo e na renovação, e só checagem local na apresentação, sem chamar terceiro. Falta o protótipo do Rafael para saber se a checagem local basta.
- **Minha posição:** cedo. Fica fora da minha área.
- **Proposta que eu assinaria:** a de Helena e Rafael, com o protótipo como condição técnica. **Fechado.**

### Pontos de acordo

- Carteira de identidade digital no celular, controlada pelo titular, ancorada na ICP-Brasil e em padrões abertos.
- Não é documento oficial nem substituto da CIN; não é emissor de identidade, base central de biometria, validação facial remota nem assinador de documentos.
- Mostra o pedido em obrigatório e opcional, em linguagem simples, com os opcionais desmarcados, e entrega só o dado ou a prova necessária.
- Nunca envia foto ou biometria; nunca compara o rosto a cada uso; nunca recupera por SMS, e-mail ou senha; chave presa ao hardware, sem cópia.
- Sem biometria forte, vale o bloqueio de tela de força mínima.
- Revogação por lista, sem consultar o emissor a cada uso. Histórico só no aparelho, atrás do desbloqueio.
- Promessa de não rastreio na forma da Helena: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada.
- ZKP e desvinculação forte ficam para depois; "prova de idade" quer dizer divulgação seletiva.
- Presencial sem internet fica para depois, pela ISO 18013-5. Resultado claro de válido ou inválido para o verificador.
- Gratuito para o titular é hipótese (Marina e Caio).

## Posição e convergência

- **Cedo:** "só aceita pedido de verificador identificado", os critérios de lançamento do Caio (em linha separada da lei), o fim da categoria "Inclusão além da lei", a redação do objetivo 2 e as linhas técnicas do Dev e da Arquiteta no quadro.
- **Cedo em parte:** o lote, que vira candidato para a prova de idade com três condições.
- **Não cedo:** banco e prova de idade on-line primeiro (inegociável 1), obrigação legal fora do ranking e separada de critério de equipe (inegociável 2), objetivo sem medida não entra (inegociável 3).
- **Mudou na remontada:** o quadro ganha a chave presa ao hardware, o "só aceita pedido assinado" e o "nunca terceiro a cada apresentação". O objetivo 2 ganha a ressalva do parecer. O trade-off troca "Inclusão além da lei" por "Compatibilidade e desempenho em aparelho simples" e ganha a linha de critérios de lançamento.
- **Impasses:** nenhum. Os pontos 1 a 6 fecham. A ordem final do ranking depende da equalização, e não de impasse.

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho) [1]

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| Tema | É | Não é | Faz | Não faz |
|---|---|---|---|---|
| Natureza | Carteira de identidade digital no celular [1]; controlada pelo titular [2] | Documento oficial nem substituto da CIN [13]; emissor de identidade [2]; assinador de documentos [14]; carteira de pagamentos | Guarda credenciais assinadas por emissores da ICP-Brasil [2] | **(ainda não)** Faz verificação presencial sem internet; quando entrar, pela ISO 18013-5 [20] |
| Confiança | Ancorada na ICP-Brasil [18]; baseada em padrões abertos [20]; com a chave presa ao hardware do aparelho [1] | Base central de biometria [10]; serviço de validação facial remota [1]; rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada [19] | Permite ao verificador validar a prova até a AC Raiz [2]; confere a revogação sem consultar o emissor a cada uso [19]; destrava a chave pela biometria do aparelho ou, sem biometria forte, pelo bloqueio de tela [1]; detecta câmera virtual e vídeo injetado no vínculo inicial e na renovação, com exigência ao PSBio onde a captura for dele, testado com quem usa leitor de tela ou tem tremor antes de valer | **(nunca)** Refaz a comparação facial a cada uso [2]; **(nunca)** recupera a carteira sem refazer o vínculo inicial, nem por SMS ou e-mail [2]; **(nunca)** aceita senha, SMS ou e-mail no lugar da biometria ou do bloqueio de tela; **(nunca)** copia a chave para a nuvem ou para outro aparelho [1]; **(nunca)** consulta o emissor nem chama terceiro a cada apresentação (decisão técnica, com protótipo do Dev) [19] |
| Dados e privacidade | Transparente sobre quem pede e o que pede [2][21] | | Mostra o pedido separado em obrigatório e opcional, em linguagem simples [2]; deixa os opcionais desmarcados por padrão; entrega só o dado ou a prova pedida [2]; confirma o titular no próprio aparelho [1]; só aceita pedido assinado por verificador identificado, mostra quem pede e, quando recusa, avisa o titular em texto testado [21]; mostra ao titular, só no aparelho e atrás do desbloqueio, com quem compartilhou e quando [9] | **(nunca)** Envia foto, selfie ou biometria ao verificador [2][10]; **(nunca)** compartilha um opcional sem a escolha do titular [2]; **(nunca)** guarda registro de uso fora do aparelho; **(ainda não)** garante desvinculação forte [11]; **(ainda não)** emite credencial em lote por verificador, candidata para a prova de idade, que só vira "faz" após teste em aparelho simples, estimativa de custo e definição de quem paga [4][16] |
| Mercado e escopo | Produto de três lados: titular, emissor e verificador [6]; gratuito para o titular (hipótese, como na Europa [9]); acessível e compatível com celular simples [12][17] | Fornecedor de KYC completo [3]; plataforma genérica sem verificador definido | Atende a abertura de conta como primeiro caso [3][8]; atende à prova de idade do ECA Digital [4][16]; dá ao verificador, inclusive o leigo, um resultado claro de válido ou inválido | **(nunca)** Decide pelo banco se a conta é aberta [3] |

#### Anotações para a discussão

- **Não é substituto da CIN.** A CIN é o documento oficial [13]. O nosso espaço é a prova mínima e assinada, o que a CIN hoje não entrega [1].
- **Não é fornecedor de KYC completo.** A análise de risco e de lavagem fica com o banco, que responde pela abertura [3].
- **"Válido" (definição da Arquiteta).** Quer dizer: a assinatura confere até a AC Raiz, a credencial não foi revogada e a prova está ligada à chave do aparelho. Não quer dizer que a pessoa diante do verificador é a descrita. O banco continua responsável pela abertura [3].
- **Gratuito para o titular é hipótese.** Na Europa, a carteira tem de ser gratuita para as pessoas [9]. Quem paga é quem tem a obrigação de verificar; o modelo de cobrança segue aberto.
- **Presencial fica para depois.** Os dois primeiros casos são on-line. O formato não pode impedi-lo mais tarde (decisão técnica da Arquiteta e do Dev).
- **Lote por verificador.** A Arquiteta o vê como candidato a cumprir a vedação à rastreabilidade na prova de idade; a leitura de que ela alcança o cruzamento entre verificadores é dela, e o jurídico a confirma [4]. Sem o lote e sem parecer, a prova de idade não promete "cumpre o ECA Digital".
- **Cadastro de verificadores.** Dúvida de governança: quem mantém o registro e quem paga? O mecanismo não pode exigir cadastro novo com custo sem pagador antes do primeiro verificador.
- **Ajuda para refazer o vínculo.** Dúvida da UX e do Dev, sem resposta: quem ajuda a pessoa que perdeu o celular, e quem paga o custo de cada novo vínculo? Fica aberta; não é item do quadro.
- **Uso do dado da prova de idade.** A ANPD, em orientação preliminar, cita o art. 13 do ECA Digital: o dado só serve à aferição [4]. Tratado como restrição, não como item do quadro.

### Objetivos

1. Dar ao banco uma prova de identidade assinada na ICP-Brasil, que a lei presume verdadeira em relação a quem assina [18], e que ele possa usar para cumprir a verificação da Res. CMN 4.753, sem guardar documento e selfie. A responsabilidade pela abertura segue com o banco [3]. Medida: conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual.
2. Dar às plataformas uma prova de idade que elas possam usar para cumprir o ECA Digital, conforme parecer jurídico, sem expor a identidade do usuário [4][15]. Medida: número de plataformas integradas no primeiro ano, sem integração carteira a carteira.
3. Fazer o verificador receber e guardar menos dado sensível, com o titular escolhendo e entendendo o que entrega [2][10]. Medida: campos recebidos por verificação, comparados ao cadastro atual; taxa de opcionais recusados; percentual de pessoas, inclusive de baixo letramento em celular simples, que respondem certo a "o que você acabou de compartilhar?".

**Descartados na releitura:**

- "Ganhar verificadores" e "ser aceita sem integração": são condições e métricas dos objetivos 1 e 2.
- "Ser adotada por quem tem pouco letramento ou deficiência": a acessibilidade é obrigação [12]; o uso por esse público é critério de lançamento e métrica do objetivo 3.
- "Usar prova de conhecimento zero", "funcionar offline" e "reduzir fraude de forma isolada": são meios ou efeitos.

### Trade-offs

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança contra fraude, inclusive a que chega pela pessoa | 8 |
| Integração do verificador por padrões abertos [6][7][20] | 7 |
| Usabilidade (inclui entender o que se compartilha) | 6 |
| Compatibilidade e desempenho em aparelho simples [17] | 5 |
| Privacidade além do mínimo [11] | 4 |
| Entrega rápida (tempo até o mercado) | 3 |
| Funcionamento offline na apresentação presencial | 2 |
| Escalabilidade | 1 |

**Fora do ranking, em três blocos:**

- **Restrições legais:** LGPD, ECA Digital (com a vedação à rastreabilidade e ao uso secundário [4]), Res. CMN 4.753 e acessibilidade (LBI) [3][4][10][12]. São obrigações, e não trocas.
- **Garantias de desenho:** a biometria não sai do aparelho, o emissor não é consultado no uso e não há registro de uso fora do aparelho [4][10].
- **Critérios de lançamento (decisão da equipe, não lei):** quem usa leitor de tela, celular de entrada ou tem pouco letramento completa o compartilhamento sozinho, medido com cinco pessoas de um CRAS (Centro de Referência de Assistência Social); a tela de consentimento é testada com público de baixo letramento antes de valer [17].

#### Por que esta ordem

- **Segurança (8).** É o que o banco compra: uma prova fraudável não tem valor de venda. Os quatro membros a põem no topo.
- **Integração do verificador (7).** Sem verificador, ninguém abre a carteira; integrar carteira por carteira trava a adoção [6][7].
- **Usabilidade (6).** Cada passo a mais derruba a conversão do funil do banco (experiência própria).
- **Aparelho simples (5).** Quem não roda o app no celular que tem sai do funil no primeiro passo [17].
- **Privacidade além do mínimo (4).** O mínimo virou restrição; ir além tem custo técnico em aberto [11].
- **Entrega rápida (3).** Provar valor cedo, mas não à custa do que vem acima.
- **Offline (2) e escalabilidade (1).** Vêm depois dos primeiros verificadores on-line.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Carteira no celular; chave presa ao hardware; bloqueio de tela sem biometria forte; CIN mostra mais do que o necessário | Objetivo central, quadro, anotações |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Titular decide; obrigatório e opcional; biometria só no vínculo; recuperação refaz o vínculo | Quadro, objetivo 3 |
| 3 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) e [Res. BCB 5.218/2025](https://www.normasbrasil.com.br/norma/resolucao-5218-2025_478673.html) | 2019-2025 | Pesquisa prévia | O banco verifica a identidade e responde pela abertura | Inegociáveis, quadro, objetivo 1, restrições |
| 4 | [ANPD, Mecanismos confiáveis de aferição de idade, orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia (lida na rodada 2; nesta rodada o link devolveu HTML e não reabri) | Cita credenciais verificáveis e ZKP como exemplos, "não solução única ou obrigatória"; o decreto prevê vedação à rastreabilidade e ao uso secundário; o art. 13 limita o dado à aferição. Documento preliminar | Disputa 1, inegociáveis, quadro, objetivo 2, restrições |
| 5 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Pesquisa nova (via visão do produto; não reaberta nesta rodada) | Cerca de 60% das tentativas em bancos e financeiras | Respostas às críticas (peso retirado) |
| 6 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Inegociável 1, disputa 4, trade-offs |
| 7 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta em 13 países, só com padrões comuns aplicados com rigor | Trade-offs |
| 8 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Bancos foram os primeiros verificadores no Butão | Inegociável 1, disputa 4, quadro |
| 9 | [Freshfields, The EUDI Wallet is coming](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/the-eudi-wallet-is-coming-what-businesses-need-to-know-102mvuy) | 2026 | Pesquisa nova (rodada 1; não reaberta) | Carteira gratuita para as pessoas; o usuário rastreia as próprias ações; micro e pequenas empresas isentas da obrigação de aceitar | Críticas ao Caio, quadro, anotações |
| 10 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado sensível (LGPD, art. 11) | Quadro, objetivo 3, restrições |
| 11 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | Formatos atuais podem não garantir desvinculação | Quadro, trade-offs |
| 12 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | Inegociável 2, disputa 3, quadro, restrições |
| 13 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | CIN como documento oficial | Quadro, anotações |
| 14 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Assinatura eletrônica é outro uso e outro mercado | Quadro |
| 15 | [MJ, Minuta de guia orientativo de aferição de idade](https://www.gov.br/mj/pt-br/assuntos/noticias/eca-digital-impulsiona-debate-sobre-credenciais-verificaveis-para-protecao-on-line-de-criancas-e-adolescentes/GuiaOrientativoMecanismosdeAferiodeIdade.pdf) | 2025 | Pesquisa prévia | Cita credenciais verificáveis; ainda é minuta | Objetivo 2 |
| 16 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade; provas de uso único criam custo de emissão em lote | Disputa 1, quadro |
| 17 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidades digitais acompanham a escolaridade e o aparelho | Disputa 3, quadro, trade-offs |
| 18 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Pesquisa nova (via visão do produto) | Declarações assinadas na ICP-Brasil presumem-se verdadeiras em relação a quem assina | Objetivo 1, quadro |
| 19 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Pesquisa nova (via visão do produto) | Revogação por lista, sem consultar o emissor a cada uso | Quadro |
| 20 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) e [ISO 18013-5](https://www.iso.org/standard/69084.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação; presencial pela ISO 18013-5 | Quadro, trade-offs |
| 21 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng) | 2024-2025 | Pesquisa prévia e pesquisa nova | O verificador se identifica, registra o uso pretendido e não pede além dele | Disputa 2, quadro |

Incertezas registradas:

- Não reabri o PDF da ANPD [4] nesta rodada: o link devolveu uma página HTML. A frase "correlação entre acessos", citada pela Helena, não foi conferida por mim. Segue como orientação preliminar e incerteza regulatória.
- Não reabri a nota da Serasa [5] nem o Freshfields [9]. O argumento da segurança no topo não depende do número da Serasa.
- Não abri o texto do HAIP sobre emissão em lote, nem as fontes técnicas que só o Rafael e a Helena citam (Play Integrity, CEN/TS 18099, AOSP, RWC 2025).
- Não encontrei, nas fontes da equipe, um cadastro brasileiro de verificadores. "Quem mantém e quem paga" segue aberto.
