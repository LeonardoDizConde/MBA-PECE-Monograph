# Atividade 4: Jornadas dos usuários, crítica da rodada 2 (Helena Vasconcelos Prado, Arquiteta de Soluções)

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- Trouxe o guia da ANPD de dezembro de 2026 e corrigiu o próprio calendário. Conferi: adaptação até 17 de março de 2027 e fiscalização a partir de 18 de março [14].
- A jornada da Gerente junta o passo do Caio (o que o "aprovado" conferiu) e a minha variação de auditoria. É a versão que eu assino.
- O passo "confere se a loja de apps manda um sinal de idade" põe na jornada um ator novo da cadeia de confiança, que nenhum de nós tinha [14].

**Críticas**

- O roubo fica "fora da prioridade do MVP" por estar em 3 de 9 no ranking. Mas o 3 é a **facilidade** da recuperação. Refazer o vínculo na recuperação e não ter caminho alternativo mais fraco estão no piso de segurança, que fica fora do ranking [2].
- A otimista da Bia ainda é a estimativa pelo uso. O guia chama isso de inferência por "consumo e preferências online" [14]. Ela não entrega o rosto, mas a plataforma analisa o comportamento dela (opinião da minha área).
- A anotação de que o sinal da loja "pode reduzir a necessidade de outra prova" não diz quem passa a ver o quê. A matéria não informa o que o sinal leva [14]. A loja pode saber quais apps pediram a idade (hipótese).

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- A Dona Cida ficou curta e centrada em quem confirma. Isso mostra melhor do que a minha variação que "o titular confirmou" pode ser falso.
- Na Gerente, o passo "a selfie só foi comparada ao documento" torna concreto o que o "aprovado" não garante.
- A seção sobre os limites das fontes segue boa: separa o que é indício do que é retrato do Brasil.

**Críticas**

- A fonte do INSS não diz o que a jornada atribui a ela [15]. A ajuda vem da filha e do genro, não da neta, e não há agendamento pelo 135: o texto cita o Balcão Gov.br. Ela também não sustenta a falha do rosto.
- A otimista da Lia usa a orientação por som de um app de reembolso de plano de saúde, sem dado de resultado (como o Rafael apontou). Ela serve como hipótese, e não como variação com fonte.
- O Edvaldo não diz para quem vão o rosto e o documento a cada nova tentativa. É o dado que o produto promete não espalhar [2].

### Rafael Takahashi (Desenvolvedor Mobile)

**Elogios**

- A variação do golpe do chip trocado mostra por que a recuperação não pode aceitar SMS. É a regra "nenhum caminho alternativo mais fraco" vista na prática [2].
- A precisão sobre o bloqueio de IMEI está certa, e a incorporei [9].
- Ele aceitou a Dona Cida do Caio e corrigiu as fontes dela.

**Críticas**

- A correção da fonte do INSS também está incompleta. A matéria fala de fraude, do "receio de clicar" e avisa que o INSS não faz contato por WhatsApp [15]. Ela trata de golpe.
- A Paula ainda usa o calendário de março de 2026 (sanções em novembro, fiscalização em janeiro), que o guia de dezembro substituiu [13][14].
- No Edvaldo, assim como no Caio, falta dizer quem recebe o rosto e o documento a cada tentativa e a cada banco [2].

## Resposta às críticas recebidas

- **Marina, falta a Paula:** aceito. Ela já entrou na versão remontada da rodada 1, e agora segue o guia de dezembro [14].
- **Marina, o roubo no mesmo nível dos dois casos:** aceito em parte. A jornada fica marcada como excepcional e vem depois dos dois casos. Rejeito tirá-la do MVP, pelo piso de segurança [2].
- **Marina, a Gerente não diz o que mede:** aceito. O objetivo atingido agora é a fraude cair sem queda da conversão, a medida do objetivo 1 [2].
- **Caio, a principal do Edvaldo passa de primeira:** aceito. A principal agora tem uma recusa sem explicação.
- **Caio, Dona Cida e Lia só como anotação:** aceito. A Lia entrou na rodada 1, e a Dona Cida ganha jornada própria.
- **Caio, "escolhe um dos métodos" esconde o que a Bia sente:** aceito. A hesitação vira passo.
- **Rafael, documento e selfie num só passo:** aceito. Agora são dois passos.
- **Rafael, falta a Lia:** já resolvido na rodada 1.
- **Rafael, Wi-Fi e bloqueio de IMEI:** aceito [9].

## Defesa e negociação

### Inegociáveis

Os três permanecem. Nenhum argumento novo mostrou que algum não se sustenta.

1. **O que é:** cada jornada de titular mostra para quem vão o rosto e o documento e quem pode cruzar esses dados.
    - **Por que:** a equipe decidiu que o verificador recebe menos dado sensível e que a biometria não sai do aparelho [2]. A ANPD pede cautela com a biometria facial [13], e o novo guia exige privacidade e coleta só do indispensável [14].
    - **Importância para o produto:** é onde a carteira tem de vencer o que existe hoje. Se a jornada não mostra isso, o MVP não sabe o que está substituindo.
2. **O que é:** a jornada de perda ou roubo do aparelho fica entre as priorizadas. Pode vir marcada como excepcional, depois dos dois casos.
    - **Por que:** a recuperação refaz o vínculo e nenhum caminho mais fraco a pula. Isso é piso de segurança, fora do ranking [2]. Foram cerca de 917 mil celulares roubados ou furtados em 2024 [10].
    - **Importância para o produto:** sem ela no MVP, alguém cria depois um atalho por SMS, justamente o que o golpe do chip explora. É também onde a revogação da credencial antiga precisa existir.
3. **O que é:** a jornada do verificador mostra o que o resultado da checagem garante e o que não garante.
    - **Por que:** "válido" quer dizer assinatura conferida até a AC Raiz, credencial não revogada e prova ligada à chave, e não que a pessoa diante do celular é a descrita [2]. Deepfake já engana a checagem facial [11].
    - **Importância para o produto:** um banco que espera da prova o que ela não garante gera requisito errado e fraude aprovada.

### Pontos em disputa

**1. Seleção e ordem das jornadas**

- **Ponto:** quais jornadas entram e em que ordem.
- **Minha resposta:** seis jornadas, com Dona Cida como variação do Edvaldo.
- **Por que coloquei:** concentrei a seleção nos pontos de confiança e deixei a Dona Cida para UX e PO decidirem.
- **Importância para o produto:** a seleção define o MVP.
- **Resposta dos demais:** Caio: Dona Cida com jornada própria (inegociável dele). Marina: Dona Cida pela versão do Caio, depois dos dois casos. Rafael: aceita a do Caio.
- **Minha posição:** cedo. UX e PO decidiram, e a área é deles.
- **Proposta que eu assinaria:** sete jornadas, nesta ordem: Edvaldo, Gerente, Bia (idade), Paula, Lia, Dona Cida e, por último, Bia (roubo), excepcional priorizada.

**2. Lugar do roubo no MVP**

- **Ponto:** o roubo entra como prioridade do MVP ou só como excepcional, por último?
- **Minha resposta:** priorizado.
- **Por que coloquei:** o ranking põe em 3 a **facilidade** de recuperar. A existência de uma recuperação por novo vínculo, sem atalho mais fraco, é piso fora do ranking [2].
- **Importância para o produto:** o MVP pode ter uma recuperação difícil, como ir à AR, mas não pode deixar de ter uma. Também não pode ter uma por SMS.
- **Resposta dos demais:** Rafael: excepcional priorizada (inegociável dele). Caio: entra. Marina: excepcional, por último e fora da prioridade do MVP.
- **Minha posição:** cedo em parte. Cedo na marca e na ordem (excepcional, por último). Não cedo em tirá-la do MVP (inegociável 2).
- **Proposta que eu assinaria:** a do Rafael, com uma precisão para a Marina. O MVP garante que a recuperação exista, refaça o vínculo e revogue a credencial antiga, mas não precisa ser fácil, e isso respeita o 3 de 9.

**3. Variação principal e objetivo do Edvaldo**

- **Ponto:** a principal passa de primeira? O objetivo é "abrir conta" ou "receber na própria conta"?
- **Minha resposta:** passa de primeira, com o objetivo de abrir conta.
- **Por que coloquei:** deixei a falha na pessimista.
- **Importância para o produto:** a carteira precisa ganhar justamente no passo que falha.
- **Resposta dos demais:** Caio, Marina e Rafael põem a recusa na principal e separam documento e selfie. O objetivo da Marina foi aceito pelo Caio.
- **Minha posição:** cedo nos dois. Os colegas têm razão, e o tema não toca inegociável meu.
- **Proposta que eu assinaria:** o objetivo da Marina, documento e selfie em passos separados, uma recusa na principal e a anotação de quem recebe o rosto a cada tentativa (inegociável 1).

**4. A estimativa de idade pelo uso é otimista?**

- **Ponto:** é otimista a plataforma estimar a idade da Bia pelo comportamento dela?
- **Minha resposta:** sim, otimista.
- **Por que coloquei:** a Bia não envia nada [7].
- **Importância para o produto:** a carteira concorre com esse método, que não pede rosto mas analisa o comportamento [14].
- **Resposta dos demais:** Caio: não, é ser observada sem saber. Marina e Rafael: otimista.
- **Minha posição:** cedo no rótulo, porque é preferência. Mantenho a anotação de quem vê o quê (inegociável 1).
- **Proposta que eu assinaria:** a otimista é a plataforma guardar o resultado e não repetir a prova naquele serviço (Caio). A estimativa pelo uso entra como excepcional, anotando que a plataforma analisa o comportamento [14].

**5. Paula: prazo e sinal da loja**

- **Ponto:** qual calendário vale, e o sinal de idade da loja entra?
- **Minha resposta:** o calendário de março de 2026, sem sinal da loja.
- **Por que coloquei:** era a fonte que eu tinha.
- **Importância para o produto:** o prazo é a janela da Paula, e a loja de apps é um ator novo que pode receber ou repassar a idade.
- **Resposta dos demais:** Marina: o guia de dezembro de 2026 e o sinal da loja [14]. Rafael: o calendário antigo.
- **Minha posição:** cedo no prazo, porque a fonte confere. No sinal da loja, peço só a anotação de quem passa a ver o quê (inegociável 1).
- **Proposta que eu assinaria:** a Paula da Marina, com a excepcional "sem documento" priorizada (pedido do Caio) e a anotação sobre o sinal da loja.

### Pontos de acordo

- As jornadas descrevem como a pessoa faz hoje, sem a carteira.
- A Gerente tem o objetivo da Marina, o passo "o que o aprovado conferiu" e as variações de auditoria e de deepfake.
- A Paula entra, escrita pela PO.
- A Lia entra, e o objetivo atingido diz que outra pessoa fez a etapa de segurança.
- "Quem confirmou?": na Dona Cida e na Lia, o objetivo atingido diz quem fez (inegociável 2 do Caio).
- O reuso da idade entre plataformas parceiras é excepcional, com a nota de cruzamento.
- A Bia escolhe documento com foto, o método mais usado [8].

## Posição e convergência

Cedo na jornada própria da Dona Cida, na principal do Edvaldo com recusa e no objetivo dele, na otimista da Bia (o resultado guardado), no prazo do guia de dezembro e na ordem do roubo (excepcional, por último). Não cedo em tirar o roubo do MVP, na anotação de quem recebe o rosto e pode cruzar os dados, nem no passo sobre o que o "aprovado" garante. Mudou: de seis para sete jornadas (entra a Dona Cida), Edvaldo e Bia (idade) reescritos, Gerente e Paula na versão da Marina com as minhas anotações, e o roubo com o golpe do chip e o bloqueio de IMEI. Assino as propostas do Rafael (roubo) e da Marina (Gerente, Paula) com as precisões acima.

## Versão remontada

As jornadas descrevem como cada persona alcança o objetivo **hoje**, sem a carteira. Ordem: os dois primeiros casos, com titular e verificador (Edvaldo e Gerente, Bia e Paula). Depois, Lia e Dona Cida, que testam o critério de lançamento. Por último, o roubo do celular, como excepcional priorizada, porque a recuperação é piso de segurança [2]. O que não tem fonte é hipótese.

### Jornada: Edvaldo do bico e receber o pagamento dos bicos por Pix na própria conta

| Passo | Descrição |
|---|---|
| Ponto de partida | Termina um conserto, e o cliente pergunta a chave Pix dele (hipótese) |
| 1 | Passa a chave de um parente, porque não tem conta própria (hipótese) [1] |
| 2 | À noite, no Wi-Fi do vizinho, pergunta qual banco "abre conta na hora" e baixa o app [1][3] |
| 3 | Apaga fotos e apps para o app caber no celular (hipótese) [1] |
| 4 | Digita CPF e dados e aceita os termos sem ler [4] |
| 5 | Fotografa o documento, que sai escuro, e repete (hipótese) [1] |
| 6 | Tira a selfie, que é recusada sem explicação (hipótese) [1] |
| 7 | Tenta de novo no dia seguinte, com mais luz, e espera a análise (hipótese) |
| 8 | Recebe a aprovação e cria a chave Pix |
| Objetivo atingido | Recebe o próximo bico na própria conta |

**Variações**

- **Principal:** a da tabela, com uma recusa e um dia de espera.
- **Pessimista, priorizada:** a selfie é recusada de novo. Ele tenta outro banco, entregando documento e selfie a mais uma empresa, ou desiste e segue com a chave do parente (hipótese).
- **Excepcional:** descobre que já existe uma conta no nome dele, aberta com documento fraudado [6].
- **Excepcional:** um parente faz o cadastro no celular dele e passa a saber a senha. O objetivo é atingido, mas quem confirmou não foi ele (hipótese) [1].

**Anotações (visão técnica)**

- A cada tentativa e a cada banco, o rosto e o documento dele vão para mais um fornecedor. Cada banco confere sozinho, e é aí que entra a foto sobreposta [6].
- Espaço, Wi-Fi e câmera são dependências que o vínculo inicial da carteira herda. Quando ele falhar, o caminho é a AR [2].

### Jornada: Gerente do funil e reduzir a fraude cadastral sem perder conversão

| Passo | Descrição |
|---|---|
| Ponto de partida | Na reunião semanal, vê subir no painel a fraude com foto sobreposta e deepfake [6][11] |
| 1 | Pede à prevenção à fraude os casos que passaram com "aprovado" do fornecedor (hipótese) |
| 2 | Pergunta o que o "aprovado" conferiu de fato e o que deixou de conferir (hipótese) |
| 3 | Pergunta ao jurídico se um novo método cumpre a Res. CMN 4.753 e quem responde pela conta fraudulenta [5] |
| 4 | Pede ao time técnico a estimativa de integração, que esbarra no custo de cada fornecedor novo [12] |
| 5 | Roda uma prova de conceito com uma fatia dos cadastros, contra o fluxo atual (hipótese) |
| 6 | Mede conversão e fraude e leva o resultado ao comitê com o jurídico e o compliance (hipótese) [2] |
| Objetivo atingido | Aprova a integração e vê a fraude cair sem queda da conversão |

**Variações**

- **Principal:** a da tabela. Leva meses, porque cada passo depende de outra área (hipótese).
- **Pessimista, priorizada:** o custo não fecha ou o jurídico não tem certeza da norma [5][12]. Ela aperta as regras do fornecedor atual, e a conversão cai (hipótese).
- **Excepcional:** um deepfake passa pelo fornecedor atual, e a prova de conceito vira urgência [11].
- **Excepcional:** o regulador pede ao banco o que ele conferiu e guardou de uma conta fraudulenta (hipótese) [5].

**Anotações (visão técnica)**

- O banco guarda documento e selfie porque é a única evidência de que conferiu [5]. Uma prova assinada só substitui isso se o banco puder guardá-la e conferi-la depois, com a assinatura até a AC Raiz e a revogação na data [2].
- "Válido" não quer dizer que a pessoa diante do celular é a descrita [2]. O passo 2 precisa de resposta antes da prova de conceito.

### Jornada: Bia do Pix e provar que tem mais de 18 anos para usar um recurso de uma plataforma

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus, abre o app de jogos para jogar com os amigos (hipótese) [1] |
| 1 | Toca no chat ou na live, e a plataforma pede que confirme a idade, como quase todas fazem depois do cadastro [7][8] |
| 2 | Vê as opções: selfie, documento com foto ou cartão de crédito [7] |
| 3 | Hesita, pensando em quantas empresas já têm o rosto dela [1] |
| 4 | Fotografa o documento com foto, o método mais usado [8] |
| 5 | Tira a selfie quando pedem junto e aceita os termos do fornecedor sem ler [4][8] |
| 6 | Espera o resultado (hipótese) |
| Objetivo atingido | Usa o recurso liberado |

**Variações**

- **Pessimista, priorizada:** a checagem reprova ou ela não quer entregar o rosto, e desiste ou troca de plataforma (hipótese).
- **Otimista:** a plataforma guarda o resultado, e ela não repete a prova naquele serviço (hipótese).
- **Excepcional:** a plataforma estima a idade pela navegação, e ela não envia nada [7]. O guia da ANPD chama isso de inferência por consumo e preferências [14].
- **Excepcional:** o fornecedor reaproveita a idade já confirmada em outra plataforma parceira [7].

**Anotações (visão técnica)**

- No passo 5, o que ela envia pode ir para um terceiro: 11 de 25 serviços terceirizam [8]. Um fornecedor que atende várias plataformas pode saber em quais delas ela verificou a idade (hipótese).
- O reuso entre parceiras é cômodo, mas é o cruzamento que a desvinculação forte evitaria, e que o produto ainda não garante [2].
- A estimativa pela navegação não pede o rosto, mas a plataforma analisa o comportamento dela (opinião da minha área). A selfie pode ser enganada por deepfake [7][11].

### Jornada: Paula da plataforma e cumprir o ECA Digital sem perder usuários

| Passo | Descrição |
|---|---|
| Ponto de partida | O jurídico avisa que a ANPD divulgou o guia de aferição de idade e que a autodeclaração não basta para o risco alto [14] |
| 1 | Anota o prazo: adaptação até 17 de março de 2027 e fiscalização a partir do dia 18 [14] |
| 2 | Classifica os recursos da plataforma nos três níveis de risco do guia [14] |
| 3 | Confere se a loja de apps e o sistema do celular já mandam um sinal de idade [14] |
| 4 | Compara documento, selfie, cartão e estimativa pela navegação para os recursos de risco alto [7][8] |
| 5 | Contrata um fornecedor pronto, como 11 de 25 serviços já fazem [8] |
| 6 | Testa o efeito na conversão antes de liberar para todos (hipótese) |
| 7 | Libera a checagem e acompanha abandono e reclamações (hipótese) |
| Objetivo atingido | Mostra ao jurídico que cumpre a lei sem perda relevante de usuários (hipótese) |

**Variações**

- **Principal:** cumpre com documento e selfie, mas o rosto fica com ela ou com o fornecedor, e a ANPD já pediu cautela com a biometria facial [13].
- **Pessimista, priorizada:** os usuários desistem na checagem perto do prazo, e a conversão cai (hipótese).
- **Excepcional, priorizada:** quem não tem documento, como refugiados, fica de fora se o método for só documento, e ela precisa de um segundo método [13].
- **Otimista:** o sinal da loja basta para os recursos de risco moderado, e ela só afere os de risco alto (hipótese) [14].

**Anotações (visão técnica)**

- No passo 5, o fornecedor recebe o rosto ou o documento de usuários de várias plataformas e pode cruzá-los (hipótese) [8].
- No passo 3, a loja ou o sistema vira ponto central da cadeia de confiança e pode saber quais apps pediram a idade (hipótese). A matéria não diz o que o sinal leva [14].
- A plataforma precisa receber só o "maior de 18", sem a identidade, e conferir assinatura e revogação sem consultar o emissor a cada uso [2]. O guia cita credenciais verificáveis e exige interoperabilidade [14].

### Jornada: Lia do leitor de tela e abrir uma conta sozinha

| Passo | Descrição |
|---|---|
| Ponto de partida | Um contratante pede que ela receba numa conta no próprio nome (hipótese) |
| 1 | Baixa o app do banco e confere com o leitor de tela se os botões têm nome [1] |
| 2 | Preenche os dados, voltando a campos lidos fora de ordem [1] |
| 3 | Fotografa o documento sem saber se ficou enquadrado (hipótese) |
| 4 | Chega à selfie, que pede "centralize o rosto", sem guia de voz [1] |
| 5 | Tenta várias vezes, e o app manda ela ir a uma agência [1] |
| 6 | Pede a uma pessoa próxima que enquadre o rosto por ela [1] |
| Objetivo atingido | Abre a conta, mas outra pessoa fez a etapa de segurança [1] |

**Variações**

- **Principal:** a da tabela, com final só em parte feliz.
- **Pessimista:** na agência, entrega o celular desbloqueado a um estranho para validar e expõe os dados [1].
- **Otimista:** o app orienta por som a posição e a distância do rosto, e ela termina sozinha (hipótese).

**Anotações (visão técnica)**

- A proteção contra vídeo injetado no vínculo é necessária, mas pode barrar quem é legítimo. Por isso a equipe decidiu testá-la com quem usa leitor de tela e manter o vínculo assistido na AR [2].

### Jornada: Dona Cida do pré-pago e confirmar um cadastro que pediram, sem cair em golpe

| Passo | Descrição |
|---|---|
| Ponto de partida | Recebe um aviso de que precisa confirmar dados pelo aplicativo, como o INSS fez só pelo app com 9 milhões de segurados [15] |
| 1 | Não sabe se o aviso é do banco ou golpe, e não clica [1][15] |
| 2 | Liga para a neta e espera ela ter tempo de ir até a casa dela (hipótese) [1] |
| 3 | Vê a neta recuperar a senha gov.br, que ela acha difícil, e digitar tudo [15] |
| 4 | Segura o celular para a selfie, a mão treme, e repete (hipótese) [1] |
| 5 | Pergunta o que foi enviado e ouve "já foi, vó" (hipótese) |
| Objetivo atingido | O cadastro está confirmado, mas pela neta, que agora conhece a senha e o PIN [1] |

**Variações**

- **Pessimista:** o rosto não é reconhecido, e ela procura um Balcão Gov.br para recuperar o acesso (hipótese) [15].
- **Excepcional:** o aviso era golpe, e ela clicou antes de falar com a neta [1].
- **Otimista:** recebe apoio presencial uma vez e depois faz sozinha [1].

**Anotações (visão técnica)**

- Quem conhece o PIN age como a titular, e "a titular confirmou" pode ser outra pessoa. O ponto vai para a modelagem de ameaças [1].
- O passo 1 é o problema de saber quem pede. O INSS avisa que não faz contato por WhatsApp [15], e a carteira só mostra um nome como confirmado quando o pedido vem assinado por um verificador identificado [2].

### Jornada excepcional priorizada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular

| Passo | Descrição |
|---|---|
| Ponto de partida | Voltando do trabalho, tem o celular roubado, como cerca de 917 mil pessoas em 2024 [10] |
| 1 | Pede emprestado o celular ou o computador de alguém [9] |
| 2 | Entra no gov.br e emite o alerta no Celular Seguro, que avisa a operadora e os bancos [9] |
| 3 | Bloqueia o aparelho pela conta Google ou Apple; no Android, ele só trava quando volta à internet [9] |
| 4 | Liga para a operadora, bloqueia a linha e registra o boletim de ocorrência online [9] |
| 5 | Troca as senhas de e-mail, redes e banco em outro aparelho [9] |
| 6 | Compra outro celular e recupera o número com um chip novo (hipótese) |
| 7 | Reinstala os apps e refaz a validação em cada banco, um por um (hipótese) |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal:** a da tabela.
- **Pessimista:** sem outro aparelho e sem entrar no gov.br, ela depende de uma pessoa de confiança já cadastrada [9]. Até lá, quem roubou e conhece o bloqueio de tela usa os apps (hipótese).
- **Excepcional:** com só o IMEI bloqueado, quem roubou liga o aparelho num Wi-Fi e ainda abre apps [9].
- **Excepcional:** o código de confirmação do gov.br ou do banco chega no próprio celular roubado, e ela vai à agência (hipótese).
- **Excepcional:** um golpista pede um chip novo em nome dela e recebe os códigos de redefinição de senha (hipótese).
- **Otimista:** a pessoa de confiança já cadastrada emite o alerta na hora [9].

**Anotações (visão técnica)**

- O passo crítico é o intervalo entre o roubo e o passo 2: tudo o que o ladrão faz nesse tempo vale como se fosse ela [9].
- A recuperação na carteira refaz o vínculo, e nenhum caminho por SMS ou e-mail pula esse passo [2]. A variação do chip mostra por quê. Fica a pergunta de como a credencial antiga é revogada nesse intervalo, e quem pode pedir isso por ela.

### Dúvidas e premissas

- Não há fonte pública recente com o abandono por etapa na abertura de conta pelo app no Brasil. Os passos 5 a 7 do Edvaldo são hipóteses para pesquisa.
- Não confirmei se o guia da ANPD de dezembro de 2026 é a versão final, nem o que o sinal de idade da loja leva [14].
- Para a pesquisa com usuários: a Bia percebe que a estimativa pela navegação analisa o que ela faz?

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Personas (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Comportamentos, dores e hipóteses de Edvaldo, Bia, Lia, Dona Cida, Gerente e Paula | Todas as jornadas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Piso de segurança fora do ranking; recuperação refaz o vínculo; facilidade de recuperação em 3 de 9; significado de "válido"; desvinculação "ainda não" | Críticas, inegociáveis, pontos 2 e 3, anotações |
| 3 | [Cetic.br, TIC Domicílios 2024, principais resultados](https://cetic.br/media/analises/tic_domicilios_2024_principais_resultados.pdf) | 2024 | Atividade 3 | 37% das classes DE usam só o Wi-Fi | Edvaldo |
| 4 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Edvaldo, Bia (idade) |
| 5 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Gerente |
| 6 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Foto sobreposta; desbancarizados são o alvo principal | Edvaldo, Gerente |
| 7 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova | Selfie, documento ou cartão; estimativa pela navegação; reuso de idade entre parceiras; deepfake | Bia (idade), Paula, ponto 4 |
| 8 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Atividade 3 | Documento com foto é o mais usado; a maioria afere depois do cadastro; 11 de 25 terceirizam | Bia (idade), Paula |
| 9 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova | Celular Seguro, operadora, boletim, senhas; pessoa de confiança; bloqueio do Android ao reconectar; Wi-Fi ainda abre apps com só o IMEI bloqueado | Bia (roubo), elogio ao Rafael |
| 10 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Atividade 3 | Cerca de 917 mil celulares roubados ou furtados em 2024 | Bia (roubo), inegociável 2 |
| 11 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Gerente, Bia (idade), inegociável 3 |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar recai sobre quem verifica. Texto de fornecedor | Gerente |
| 13 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova | Calendário de março de 2026, já superado; cautela da ANPD com a biometria facial; risco de excluir quem não tem documento | Paula, inegociável 1, crítica ao Rafael |
| 14 | [Mobile Time, ANPD divulga guia sobre aferição de idade](https://mobiletime.com.br/noticias/09/12/2026/anpd-guia-afericao-idade-2) | 2026 | Pesquisa nova (fonte da Marina, conferida) | Adaptação até 17/03/2027 e fiscalização a partir de 18/03; três níveis de risco; loja e sistema mandam sinal de idade, sem dizer o que ele leva; inferência por consumo e preferências; cita credenciais verificáveis e exige interoperabilidade. Não diz se é versão final nem cita ZKP | Elogios e críticas à Marina, Paula, Bia (idade), pontos 4 e 5 |
| 15 | [Folha PE (Agência O Globo), idosos enfrentam barreiras digitais para acessar serviços do INSS](https://www.folhape.com.br/noticias/idosos-enfrentam-barreiras-digitais-para-acessar-servicos-do-inss/414927/) | 2025 | Pesquisa nova (fonte do Caio e do Rafael, conferida) | Notificação só pelo app a 9 milhões; senha gov.br difícil; ajuda da filha e do genro; Balcão Gov.br; receio de clicar; INSS não contata por WhatsApp. Não fala de agendamento pelo 135 nem de falha do rosto | Críticas ao Caio e ao Rafael, Dona Cida |
