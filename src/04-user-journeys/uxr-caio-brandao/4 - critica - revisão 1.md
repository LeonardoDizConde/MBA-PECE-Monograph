# Atividade 4: Jornadas dos usuários, crítica da rodada 3 (Caio Brandão Lemos, UX Researcher)

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- A estimativa de idade pelo uso virou excepcional, com a nota de que a Bia é observada sem saber. É a leitura de quem usa, e não de quem oferece o método.
- A Paula está completa: níveis de risco, sinal da loja e quem não tem documento [12][15]. Leio a minha versão sem ela como uma falha, e a adoto.
- A Dona Cida adotada está curta e termina em "por outra pessoa, que agora conhece a senha". O teste no CRAS sabe onde olhar.

**Críticas**

- A otimista da Paula ("o sinal da loja basta para o risco menor") não diz o que a pessoa vê. Pela fonte do Rafael, no Brasil a faixa de idade vai ao app de forma obrigatória, e as páginas não dizem se a pessoa é avisada [16]: a Bia sabe que o app recebeu a idade dela?
- No roubo, o golpista "recebe os códigos de redefinição". A fonte diz que ele **tenta** receber [14].
- A pessimista da Dona Cida termina "no balcão" sem fonte. A matéria do INSS cita o 135 para agendar e o Balcão Gov.br [4].

### Helena Vasconcelos (Arquiteta)

**Elogios**

- Cedeu na principal do Edvaldo: documento e selfie separados, com uma recusa. O ponto mais antigo entre nós está fechado.
- A precisão sobre o roubo serve a todos: o MVP garante que a recuperação exista e refaça o vínculo, mas não precisa ser fácil [2].
- Conferiu a matéria do INSS e corrigiu quem ajuda: a filha e o genro, e não a neta [4]. Procede.

**Críticas**

- Disse que a matéria do INSS não fala do 135. Conferi: ela cita o 135 como canal para agendar o atendimento presencial, ao lado do Balcão Gov.br [4].
- A otimista da Bia ("guarda o resultado") ficou como hipótese, mas a Ofcom mostra serviços que fazem isso [6].

### Rafael Takahashi (Desenvolvedor)

**Elogios**

- Trouxe a fonte da loja do Google, que me deixa perguntar o que a pessoa vê quando a loja informa a idade dela a um app [16]. O que a loja garante é da área dele.
- Na Lia, a pessimista mostra que a prova de vida mais rígida barra ainda mais quem é cego. É o conflito entre segurança e inclusão que o teste no CRAS precisa medir.
- Adotou a otimista "não repetir a prova" e a escolha entre os métodos na Bia.

**Críticas**

- Disse que a matéria do INSS "não trata de golpe". Ela fala de fraude, do receio de clicar e de que o INSS não contata por WhatsApp [4]. A correção dele foi além.
- "A idade pode ser só declarada, sem confirmação": nas páginas do Google que abri, isso não aparece. Elas não dizem de onde vem a idade [16].
- No roubo, repete "recebe os códigos... inclusive de bancos". A fonte diz que o golpista tenta receber e cita serviços bancários de modo genérico [14].

## Resposta às críticas recebidas

- **Aceito (Marina):** a versão sem a Paula fica incompleta lida sozinha. Entra a Paula, adotada da Marina, e acrescento o efeito para quem usa [13][16].
- **Aceito (Marina):** a Gerente ganha o passo da estimativa de integração. É onde o banco desiste (hipótese, área da PO).
- **Aceito em parte (Marina, Rafael, Helena) sobre a fonte do INSS:** conferi de novo [4]. Ela traz o aviso só pelo app a 9 milhões, a ajuda da filha e do genro, o receio de clicar, a fraude, o "não contatamos por WhatsApp", o 135 e o Balcão Gov.br. Não traz falha do rosto nem a neta, que vem das personas [1]. Ajustei cada passo.
- **Aceito (Helena):** a otimista da Lia vira hipótese. A fonte mostra a orientação por som, mas não o resultado [5].
- **Aceito (Helena):** a principal do Edvaldo diz para quem vão o rosto e o documento a cada tentativa.
- **Rejeito (Rafael):** "fotografa o documento pula a escolha". O passo 2 da Bia já mostra as opções [13].

## Defesa e negociação

### Inegociáveis

Os três permanecem. Nenhum argumento novo os derrubou, e todos os colegas já os acolhem nas suas versões.

1. **O que é:** Lia e Dona Cida têm jornada própria entre as priorizadas.
   - **Por que:** o critério de lançamento é que quem usa leitor de tela, celular de entrada ou tem pouco letramento conclua sozinho, testado no CRAS [2]. Inclusão é prioridade do meu perfil.
   - **Importância para o produto:** sem jornada, o critério vira um teste no fim, sem hipótese de onde falha.
2. **O que é:** quando outra pessoa faz o passo, a jornada diz isso, e o objetivo não é contado como do titular.
   - **Por que:** a persona precisa que nada saia sem a confirmação dela [1]. O objetivo 3 se mede com "o que você acabou de compartilhar?" [2].
   - **Importância para o produto:** a chave do aparelho assina mesmo quando a neta confirma, e o "válido" chega ao banco sem que o titular tenha decidido nada.
3. **O que é:** a variação principal é a realista, com a quebra na captura, e o que não tem fonte fica marcado como hipótese.
   - **Por que:** 57% tiveram experiência ruim com selfie e documento, e 22,4% desistiram num cadastro simulado [3]. Tratar suposição como fato fere o meu perfil.
   - **Importância para o produto:** se a principal dá certo, o MVP otimiza o caminho que já funciona.

### Pontos em disputa

Última rodada: todos os pontos fecham por convergência.

**1. Lia e Dona Cida entre as jornadas**

- **Ponto:** as duas têm jornada própria?
- **Minha resposta:** sim.
- **Por que coloquei:** são quem mais fica de fora, e o lançamento depende delas [2].
- **Importância para o produto:** a jornada diz ao teste do CRAS onde olhar.
- **Resposta dos demais:** Marina, Helena e Rafael trazem as duas, depois dos dois primeiros casos.
- **Minha posição:** não cedo (inegociável 1). Fechado: os quatro assinam.
- **Proposta que eu assinaria:** as duas com jornada própria, depois dos dois primeiros casos.

**2. Quebra na captura na principal do Edvaldo**

- **Ponto:** a principal passa de primeira?
- **Minha resposta:** não: documento e selfie separados, com uma recusa [3].
- **Por que coloquei:** é onde as pessoas desistem hoje, e onde o vínculo da carteira vai falhar.
- **Importância para o produto:** é o passo que a carteira precisa ganhar.
- **Resposta dos demais:** Helena cedeu. Os quatro põem a recusa na principal.
- **Minha posição:** não cedo (inegociável 3). Fechado.
- **Proposta que eu assinaria:** dois passos, uma recusa e a nota de para quem vai o rosto a cada tentativa.

**3. Quem confirmou**

- **Ponto:** o objetivo atingido diz quem fez?
- **Minha resposta:** sim, em Dona Cida e Lia e na variação do Edvaldo.
- **Por que coloquei:** é como essas pessoas resolvem hoje [1][4].
- **Importância para o produto:** é onde "o titular confirmou" pode ser falso.
- **Resposta dos demais:** as quatro versões trazem isso.
- **Minha posição:** não cedo (inegociável 2). Fechado.
- **Proposta que eu assinaria:** a que já está nas quatro versões.

**4. Estimativa de idade pelo uso**

- **Ponto:** é otimista ou excepcional na Bia?
- **Minha resposta:** na rodada 2, cedi em parte e a pus como otimista com nota.
- **Por que coloquei:** a Bia não envia nada, mas é observada sem saber [13].
- **Importância para o produto:** a carteira não deve copiar uma facilidade que observa a pessoa.
- **Resposta dos demais:** Marina, Helena e Rafael a passaram para excepcional, e a otimista virou "não repetir a prova" [6].
- **Minha posição:** fechado. Volto à proposta que os três assinaram, que era a minha da rodada 1.
- **Proposta que eu assinaria:** otimista é não repetir a prova; a estimativa é excepcional, com a nota de que ela é observada sem saber.

**5. Lugar do roubo**

- **Ponto:** o roubo entra no MVP?
- **Minha resposta:** excepcional priorizada, por último.
- **Por que coloquei:** é dor da persona [1], e a facilidade de recuperar ficou em 3 de 9 [2].
- **Importância para o produto:** a recuperação não vira atalho depois.
- **Resposta dos demais:** os quatro assinam "excepcional priorizada, por último". Helena acrescenta que o MVP garante que a recuperação exista, não que seja fácil.
- **Minha posição:** cedo, fora da minha área. Fechado.
- **Proposta que eu assinaria:** a do Rafael, com a precisão da Helena.

**6. Paula: prazo e sinal da loja**

- **Ponto:** qual prazo vale e quanto o sinal da loja resolve?
- **Minha resposta:** prazo e regras são da Marina, e o sinal da loja é do Rafael. Adoto a Paula da Marina e acrescento o efeito para quem usa.
- **Por que coloquei:** é o que a minha área enxerga: onde a Bia passa a ser parada nos recursos de risco alto, e se ela sabe que a loja informou a idade dela [13][16].
- **Importância para o produto:** cada recurso de risco alto é um ponto onde a pessoa desiste ou entrega mais dados [6].
- **Resposta dos demais:** os quatro usam o guia de dezembro de 2026 [12]. Rafael limita o sinal da loja [16]; Helena pede a nota de quem passa a ver o quê.
- **Minha posição:** cedo, fora da minha área. Fechado.
- **Proposta que eu assinaria:** a Paula da Marina, com a otimista do sinal como hipótese, a pessimista do Rafael e a nota da Helena, mais a variação de quem não sabe que a loja informou a idade.

**7. Paula e custo de integração na minha versão**

- **Ponto:** a minha versão traz a Paula e o custo de integrar na Gerente?
- **Minha resposta:** não trazia.
- **Por que coloquei:** deixei para a PO.
- **Importância para o produto:** lida sozinha, a versão ficava sem quem paga na prova de idade.
- **Resposta dos demais:** Marina pediu as duas coisas.
- **Minha posição:** cedo. Fechado.
- **Proposta que eu assinaria:** a Paula da Marina e o passo da integração na Gerente.

**8. O que a fonte do INSS sustenta**

- **Ponto:** quais passos da Dona Cida a matéria do INSS sustenta?
- **Minha resposta:** conferi pela terceira vez [4].
- **Por que coloquei:** a matéria traz fraude, receio de clicar, "não contatamos por WhatsApp", ajuda da família, 135 e Balcão Gov.br. Não traz a neta nem falha do rosto.
- **Importância para o produto:** a jornada que testa o CRAS precisa separar fato de hipótese.
- **Resposta dos demais:** Rafael diz que não fala de golpe; Helena, que não fala do 135. Os dois acertam em parte.
- **Minha posição:** fechado com a conferência acima.
- **Proposta que eu assinaria:** a Dona Cida da minha versão remontada, com cada passo ligado ao que a fonte diz.

### Pontos de acordo

- Todas as jornadas descrevem o hoje, sem a carteira.
- Sete jornadas, nesta ordem: Edvaldo, Gerente, Bia (idade), Paula, Lia, Dona Cida e Bia (roubo), excepcional priorizada.
- Edvaldo: objetivo de receber na própria conta, recusa na principal, conta aberta por fraude e parente que sabe a senha como excepcionais.
- Gerente: passo sobre o que o "aprovado" conferiu antes do piloto, com as variações de auditoria e de deepfake.
- Bia (idade): documento com foto, otimista é não repetir a prova, estimativa e reaproveitamento entre parceiras como excepcionais.
- Cada jornada de titular diz para quem vão o rosto e o documento.
- Teste com cinco pessoas de um CRAS e cinco usuários de leitor de tela antes de desenhar o vínculo.

## Posição e convergência

- **Cedo:** a Paula da Marina, com prazo e regras ditos por ela e o sinal da loja pelo Rafael; o custo de integração na Gerente; a otimista da Lia como hipótese; o roubo com a precisão da Helena.
- **Não cedo:** jornada própria de Lia e Dona Cida (inegociável 1), dizer quem confirmou (inegociável 2) e a quebra na principal (inegociável 3). Os três já estão nas quatro versões.
- **O que mudou:** entra a Paula, adotada da Marina, com o efeito para quem usa; a Gerente ganha a integração; a estimativa de idade volta a excepcional; a Dona Cida tem as fontes conferidas; o Edvaldo diz para quem vai o rosto.
- **Impasses:** nenhum. Todos os pontos fecham por convergência.

## Versão remontada

Ordem: os dois primeiros casos, abertura de conta e prova de idade, com o titular e o verificador (Edvaldo e Gerente, Bia e Paula) [2]. Depois Lia e Dona Cida, que testam o critério de lançamento [2]. Por fim, o roubo do celular, como excepcional priorizada. Todas descrevem como a pessoa faz **hoje**, sem a carteira.

### Jornada: Edvaldo do bico e receber o pagamento dos bicos por Pix na própria conta

| Passo | Descrição |
|---|---|
| Ponto de partida | Termina um conserto, e o cliente pergunta qual é a chave Pix dele (hipótese) |
| 1 | Passa a chave de um parente, porque não tem conta própria (hipótese) [1] |
| 2 | À noite, no Wi-Fi do vizinho, pergunta a um colega qual banco abre conta na hora [1] |
| 3 | Apaga fotos e apps para liberar espaço e baixa o app do banco [1] |
| 4 | Preenche nome, CPF e endereço e aceita os termos sem ler [1] |
| 5 | Fotografa o documento com a câmera trincada e repete por causa do reflexo [1][3] |
| 6 | Tira a selfie e recebe um pedido de nova foto, sem saber o que deu errado [1][3] |
| 7 | Tenta de novo no dia seguinte, com mais luz |
| 8 | Recebe a conta aprovada e cria a chave Pix |
| Objetivo atingido | Recebe o próximo bico na própria conta |

**Variações**

- **Principal:** a da tabela, com uma recusa e um dia de espera. A cada tentativa, documento e rosto vão ao banco e ao fornecedor que confere a selfie (hipótese).
- **Pessimista:** a selfie é recusada de novo, e ele desiste ou segue com a chave do parente. Num cadastro simulado em dez bancos digitais, 22,4% desistiram, e na vida real pode ser o dobro [3].
- **Pessimista:** tenta outro banco e deixa documento e selfie em mais uma empresa (hipótese) [1].
- **Excepcional:** descobre que já existe uma conta no nome dele, aberta com documento fraudado [1].
- **Excepcional:** quem mora com ele faz o cadastro no celular dele e passa a saber a senha (hipótese) [1].

### Jornada: Gerente do funil e reduzir a fraude cadastral sem perder conversão

| Passo | Descrição |
|---|---|
| Ponto de partida | A prevenção à fraude avisa que uma conta aprovada era de outra pessoa, e o painel mostra alta de documento falso (hipótese) [1] |
| 1 | Pede os casos que passaram com "aprovado" do fornecedor (hipótese) |
| 2 | Descobre que a selfie foi só comparada ao documento e que só as exceções vão a uma pessoa [7][8] |
| 3 | Pergunta se o "aprovado" garantia que era o dono do documento, já que deepfake engana a checagem [8] |
| 4 | Pergunta ao jurídico se um novo método cumpre a norma e quem responde pela conta fraudulenta [2] |
| 5 | Pede ao time técnico a estimativa de integrar um fornecedor novo e esbarra no custo (hipótese) |
| 6 | Roda um piloto com parte dos cadastros, contra o fluxo atual (hipótese) |
| 7 | Mede conversão e fraude e leva o resultado ao comitê (hipótese) [2] |
| Objetivo atingido | Aprova a mudança e vê a fraude cair sem queda da conversão (hipótese) |

**Variações**

- **Principal:** a da tabela. Leva meses, porque cada passo depende de outra área (hipótese).
- **Pessimista:** o custo não fecha, ela aperta as regras do cadastro, e clientes verdadeiros recusados sem motivo claro desistem (hipótese) [1].
- **Excepcional:** o regulador pede ao banco o que ele conferiu e guardou de uma conta fraudulenta (hipótese) [2].
- **Otimista:** o caso cai como exceção, e uma pessoa revisa antes da aprovação [7].

### Jornada: Bia do Pix e entrar numa plataforma que passou a pedir prova de idade

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus, abre o app de jogos para jogar com os amigos |
| 1 | Toca no chat, e a plataforma pede que prove ter mais de 18 [1][13] |
| 2 | Vê as opções: selfie, documento com foto ou cartão de crédito [13] |
| 3 | Hesita, pensando em quantas empresas já têm o rosto dela [1] |
| 4 | Fotografa o documento com foto, o método mais usado no Brasil [9] |
| 5 | Percebe que a checagem é feita por uma empresa que ela não conhece (hipótese) [9] |
| 6 | Faz a selfie, quando pedem junto, e aceita os termos sem ler [1][9] |
| Objetivo atingido | O chat é liberado e ela volta ao jogo |

**Variações**

- **Pessimista:** a foto é recusada ou ela não quer entregá-la, e desiste (hipótese). No Reino Unido, entre quem largou serviços pela prova de idade, 76% não queriam compartilhar dados e 71% não confiavam no terceiro [6].
- **Otimista:** a plataforma guarda o resultado, e ela não repete a prova naquele serviço [6].
- **Excepcional:** a plataforma estima a idade pela navegação, e ela não envia nada [13]. Funciona observando como ela usa o app, sem que ela saiba (opinião da minha área).
- **Excepcional:** outra plataforma pede tudo de novo, e ela entrega documento e selfie a mais um serviço [1].
- **Excepcional:** o fornecedor reaproveita a idade confirmada numa plataforma parceira [13]. É cômodo, mas ele passa a saber em quais plataformas ela verificou (hipótese).

### Jornada: Paula da plataforma e cumprir o ECA Digital sem perder usuários

Jornada adotada da versão da Marina (PO): prazo, regras e escolha do método são da área dela. O que acrescento é o efeito para quem usa.

| Passo | Descrição |
|---|---|
| Ponto de partida | O jurídico avisa que a ANPD divulgou o guia de aferição de idade e que a autodeclaração não basta [12] |
| 1 | Anota o prazo: adaptação até 17 de março de 2027, com fiscalização a partir do dia seguinte [12] |
| 2 | Classifica os recursos da plataforma nos três níveis de risco do guia [12]. Para a Bia, é onde ela passa a ser parada para provar a idade, como ao tocar no chat [13] |
| 3 | Confere se a loja de apps e o sistema do celular já mandam um sinal de idade [12][16] |
| 4 | Compara documento, selfie, cartão e estimativa pela navegação para os recursos de risco alto [9][13] |
| 5 | Contrata um fornecedor pronto, como 11 de 25 serviços já fazem [9] |
| 6 | Testa o efeito na conversão antes de liberar para todos (hipótese) |
| 7 | Libera a checagem e acompanha abandono e reclamações (hipótese) |
| Objetivo atingido | Mostra ao jurídico que cumpre a lei sem perda relevante de usuários (hipótese) |

**Variações**

- **Principal:** cumpre com documento e selfie, mas o rosto fica com ela ou com o fornecedor, método com o qual a ANPD pediu cautela [15].
- **Pessimista:** os usuários desistem na checagem por não quererem entregar dados, e a conversão cai perto do prazo [6].
- **Pessimista:** a loja informa a faixa de idade ao app, e quem usa não sabe que isso aconteceu (hipótese). No Brasil o envio é obrigatório, e as páginas do Google que abri não dizem se a pessoa é avisada [16].
- **Excepcional:** quem não tem documento, como refugiados, fica de fora se o método for só documento, e ela mantém um segundo método [15].
- **Otimista:** o sinal da loja basta para os recursos de risco menor, e ela só afere os de risco alto (hipótese) [12]. A loja pode passar a saber quais apps pediram a idade da pessoa: as páginas não dizem, e é pergunta para o Rafael [16].

### Jornada: Lia do leitor de tela e abrir uma conta sozinha

| Passo | Descrição |
|---|---|
| Ponto de partida | Um contratante pede que ela receba numa conta no próprio nome (hipótese) |
| 1 | Pergunta a um grupo de pessoas cegas qual banco funciona com leitor de tela (hipótese) |
| 2 | Baixa o app e navega por gestos, voltando a campos lidos fora de ordem [1] |
| 3 | Fotografa o documento sem saber se ele está enquadrado (hipótese) |
| 4 | Chega à selfie, que pede "centralize o rosto", sem guia de voz [1] |
| 5 | Tenta várias vezes, girando o celular às cegas [1] |
| 6 | Pede a uma pessoa próxima que enquadre o rosto por ela [1] |
| Objetivo atingido | Abre a conta, mas dependeu de outra pessoa numa etapa de segurança |

**Variações**

- **Pessimista:** o app desconfia das várias tentativas e manda ela ir à agência, onde entrega o celular desbloqueado a um estranho (hipótese) [1].
- **Otimista:** o app orienta por som a posição e a distância do rosto, e ela termina sozinha (hipótese). Um plano de saúde já adotou essa orientação, sem dado de resultado [5].

O app tem de ser acessível por lei (LBI e WCAG), e quem é barrado precisa de vínculo assistido na AR [2].

### Jornada: Dona Cida do pré-pago e confirmar o cadastro que pediram, sem cair em golpe

| Passo | Descrição |
|---|---|
| Ponto de partida | Fica sabendo que o INSS mandou avisos só pelo aplicativo, a 9 milhões de segurados [4] |
| 1 | Recebe no WhatsApp uma mensagem parecida, tem receio de clicar e não clica [1][4] |
| 2 | Liga para a neta e espera ela ter tempo de ir até a casa dela (hipótese) [1] |
| 3 | Vê a neta recuperar a senha gov.br e digitar tudo por ela (hipótese) [1][4] |
| 4 | Segura o celular para a selfie, a mão treme, e repete algumas vezes (hipótese) [1] |
| 5 | Pergunta o que foi enviado e ouve "já foi, vó" (hipótese) |
| Objetivo atingido | O cadastro está confirmado, mas por outra pessoa, que agora conhece a senha |

**Variações**

- **Pessimista:** o rosto não é reconhecido (hipótese), e ela agenda atendimento pelo 135 ou procura um Balcão Gov.br [4].
- **Excepcional:** a mensagem era golpe, e ela clicou antes de falar com a neta [1]. O INSS diz que não faz contato por WhatsApp, SMS ou ligação [4].
- **Otimista:** recebe apoio presencial uma vez e depois faz sozinha [1].

### Jornada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular (excepcional priorizada)

| Passo | Descrição |
|---|---|
| Ponto de partida | Levam o celular dela no ônibus, como cerca de 917 mil em 2024 [1] |
| 1 | Pede um celular emprestado e liga para a operadora para bloquear a linha [10] |
| 2 | Entra no gov.br por outro aparelho e emite o alerta no Celular Seguro [10][11] |
| 3 | Bloqueia o aparelho pela conta Google ou Apple [10] |
| 4 | Registra o boletim de ocorrência online e troca as senhas [10] |
| 5 | Compra outro celular, pega um chip novo e reinstala os apps (hipótese) |
| 6 | Em cada banco, refaz a validação do aparelho novo com selfie (hipótese) [1] |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal:** a da tabela. Tudo o que o ladrão faz até o passo 2 vale como se fosse ela, e o bloqueio do Android só pega quando o aparelho volta à internet [10].
- **Pessimista:** sem outro aparelho, ela depende de uma pessoa de confiança cadastrada antes para emitir o alerta [10][11].
- **Excepcional:** a confirmação em duas etapas chega no próprio celular roubado, e ela não consegue entrar (hipótese).
- **Excepcional:** um golpista pede um chip novo passando-se por ela e tenta receber os códigos de redefinição de senha [14].

### Notas para a discussão

- **Onde quebra:** nos titulares, na captura do rosto ou do documento, e a saída é pedir ajuda ou ir ao balcão [1][3][4]. Na Bia e na Paula, na desconfiança de entregar dados [6]. Na Gerente, no que o "aprovado" não garante.
- **Quem confirmou:** Dona Cida, Lia e, na variação, Edvaldo chegam ao objetivo com outra pessoa no controle [1]. O titular confirmou ou quem segurava o celular?
- **Para onde vai o rosto:** cada tentativa ou serviço novo deixa rosto e documento em mais uma empresa, às vezes um fornecedor que atende várias plataformas [9][13].
- **Recuperação no MVP:** precisa existir e refazer o vínculo, sem atalho mais fraco, mas não precisa ser fácil [2].
- **Como testar rápido:** acompanhar cinco pessoas de um CRAS e cinco usuários de leitor de tela abrindo uma conta real no próprio celular e anotar onde pedem ajuda (hipótese de método) [2]. No banco, pedir a cinco pessoas que expliquem o que o último "aprovado" garantiu (hipótese de método).
- **Limites das fontes:** a desistência é de 2019, em cadastro simulado [3]. O abandono na prova de idade é do Reino Unido [6]. O que se diz do "aprovado" vem de fornecedores [7][8]. Não confirmei se o guia da ANPD é a versão final [12]. Não achei se a pessoa é avisada quando a loja informa a idade dela, nem se a loja guarda quais apps pediram [16].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Personas (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Perfis, dores e hipóteses; medo de golpe; neta que conhece a senha; 917 mil celulares | Inegociáveis, todas as jornadas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Critério de lançamento no CRAS, LBI e WCAG, vínculo assistido, objetivos e medidas, recuperação em 3 de 9 e piso de segurança | Inegociáveis, pontos 1 e 5, Gerente, Lia, notas |
| 3 | [Baguete, usuário acha cadastro de bancos digitais ruim](https://www.baguete.com.br/public/noticias/usuario-acha-cadastro-de-bancos-digitais-ruim) | 2019 | Pesquisa nova | 57% com experiência ruim na captura; 22,4% desistiram em cadastro simulado; o real pode ser o dobro | Inegociável 3, ponto 2, Edvaldo, notas |
| 4 | [Folha PE (Agência O Globo), idosos enfrentam barreiras digitais no INSS](https://www.folhape.com.br/noticias/idosos-enfrentam-barreiras-digitais-para-acessar-servicos-do-inss/414927/) | 2025 | Pesquisa nova (conferida de novo nesta rodada) | Aviso só pelo app a 9 milhões; ajuda da filha e do genro; fraude e receio de clicar; não contata por WhatsApp; 135 e Balcão Gov.br. Não fala de falha do rosto nem de neta | Críticas a Marina, Helena e Rafael, resposta às críticas, ponto 8, Dona Cida |
| 5 | [Baguete, Bradesco Saúde adapta biometria facial para cegos](https://www.baguete.com.br/noticias/bradesco-saude-adapta-biometria-facial-para-cegos) | 2025 | Pesquisa nova | Orientação sonora de posição e distância do rosto, sem dado de resultado | Lia |
| 6 | [Ofcom, Report on the use of age assurance](https://assets.publishing.service.gov.uk/media/6a5770ae6d6d5c7e2845c9d0/Web-_accessible_Report_on_the_use_of_age_assurance_1.pdf) | 2026 | Pesquisa nova | Serviços guardam o resultado; 76% não queriam compartilhar dados e 71% desconfiam do terceiro | Crítica à Helena, pontos 4 e 6, Bia (idade), Paula |
| 7 | [Serasa Experian, Onboarding digital](https://www.serasaexperian.com.br/conteudos/onboarding-digital-mais-aprovacao-e-eficiencia/) | 2026 | Pesquisa nova | Aprovação automática; só exceções vão a revisão. Texto de fornecedor | Gerente |
| 8 | [Startupi, onboarding além da selfie](https://startupi.com.br/cadastro-inteligente-por-que-o-onboarding-financeiro-precisa-evoluir-alem-da-selfie/) | 2026 | Pesquisa nova | A selfie compara rosto e documento; deepfake reduz a eficácia. Opinião de fornecedor | Gerente |
| 9 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Pesquisa nova | Documento com foto é o mais usado; 11 de 25 terceirizam | Bia (idade), Paula, notas |
| 10 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova | Bloqueio remoto, Celular Seguro, operadora, boletim e senhas; pessoa de confiança; Android só com internet | Bia (roubo) |
| 11 | [Canaltech, Celular Seguro](https://canaltech.com.br/smartphone/celular-seguro-como-bloquear-celular-com-app-do-governo/) | 2023 | Pesquisa nova | Alerta pela conta gov.br; pessoas de confiança. Pode estar desatualizada | Bia (roubo) |
| 12 | [Mobile Time, ANPD divulga guia de aferição de idade](https://mobiletime.com.br/noticias/09/12/2026/anpd-guia-afericao-idade-2) | 2026 | Pesquisa nova (fonte da Marina) | Guia de 9/12/2026: adaptação até 17/03/2027; três níveis de risco; sinal de idade da loja e do sistema. Não diz se é versão final | Elogio à Marina, ponto 6, Paula, notas |
| 13 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova | Selfie, cartão ou documento; estimativa pela navegação; pedido ao usar o chat; reaproveitamento em redes parceiras | Resposta às críticas, pontos 4 e 6, Bia (idade), Paula, notas |
| 14 | [Serasa Experian, golpe do SIM swap](https://www.serasaexperian.com.br/conteudos/golpe-sim-swap/) | 2024 | Pesquisa nova | O golpista pede chip novo e tenta receber códigos de redefinição; cita bancos de modo genérico | Críticas à Marina e ao Rafael, Bia (roubo) |
| 15 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova (fonte da Marina, conferida nesta rodada) | ANPD pede cautela com biometria facial; risco a refugiados sem documento. Calendário de março de 2026, superado pelo [12] | Elogio à Marina, Paula |
| 16 | [Android Developers, Play Age Signals API](https://developer.android.com/google/play/age-signals/use-age-signals-api?hl=pt), [visão geral](https://developer.android.com/google/play/age-signals/overview) e [proteções regionais](https://developer.android.com/distribute/age-appropriate-experiences/regional-protections) | 2026 | Pesquisa nova (fonte do Rafael, conferida de novo nesta revisão) | O app recebe a faixa de idade; fora do Brasil, se o usuário escolhe compartilhar, e no Brasil, de forma obrigatória a partir de janeiro de 2027. Não dizem de onde vem a idade, se a pessoa é avisada nem se a loja registra quais apps pediram | Críticas à Marina e ao Rafael, elogio ao Rafael, resposta às críticas, ponto 6, Paula, notas |
