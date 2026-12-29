# Atividade 4: Jornadas dos usuários, crítica da rodada 3 (Helena Vasconcelos Prado, Arquiteta de Soluções)

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- Assinou o roubo como excepcional priorizada, com o golpe do chip e a pergunta sobre quem revoga a credencial [2]. O ponto 2 da rodada passada se fecha.
- Trouxe para as jornadas de titular a anotação de quem recebe o rosto e o documento, como na Bia (idade reaproveitada) e no Edvaldo (mais uma empresa).
- O ponto de partida da Gerente ("uma conta aprovada era de outra pessoa") abre a jornada no que o "aprovado" não garantiu. Fica melhor do que o meu painel.

**Críticas**

- A otimista da Paula ("o sinal da loja basta para o risco menor") supõe uma garantia que a fonte não dá. A API do Google devolve só uma faixa de idade, está em beta e só é obrigatória no Brasil a partir de janeiro de 2027 [16].
- A anotação "concorrente novo" ainda não diz quem passa a ver o quê quando a loja afere a idade. A loja vira ponto central da cadeia de confiança, e a documentação não diz o que ela registra sobre o app que pergunta [16].
- No roubo, falta o bloqueio dos apps bancários pelo Celular Seguro, que é o que fecha o intervalo depois do alerta [9].

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- As notas "para onde vai o rosto" e "quem confirmou" resumem em duas linhas o que o produto precisa vencer.
- O passo "a selfie foi só comparada ao documento" na Gerente segue o melhor retrato do que o "aprovado" conferiu [8 dele].
- No roubo, a variação do golpista que pede um chip novo em nome dela mostra por que a recuperação não pode passar pelo SMS. É o argumento do inegociável 2.

**Críticas**

- A estimativa pela navegação ficou como otimista, contra a proposta que ele mesmo fez na rodada 1 e que Marina e Rafael adotaram. Três versões a põem como excepcional.
- A otimista da Lia cita o app de reembolso como fato, sem dado de resultado, como já apontado. Cabe como indício ou hipótese.
- A Gerente não tem o passo em que o banco escolhe entre conferir a prova sozinho ou contratar um intermediário. Um intermediário que confere a prova pelo banco é mais um ator que pode ver e cruzar dados (opinião da minha área); o peso do custo nessa escolha fica com a PO [12].

### Rafael Takahashi (Desenvolvedor Mobile)

**Elogios**

- A pessimista da Paula ("o sinal da loja não chega para parte dos usuários") mostra a dependência de plataforma que a otimista da Marina esconde [16].
- "O Celular Seguro congela os apps financeiros" confere com a fonte [9]. Incorporo.
- A nota de que a ANPD veda o rastreio está na atividade 2, na fonte preliminar da ANPD [2]. É o argumento técnico contra a estimativa pela navegação.

**Críticas**

- "A idade pode ser só declarada, sem confirmação do Google" não aparece nas duas páginas que ele cita [16]. Elas falam de o usuário "escolher compartilhar a faixa". Pode estar em outra página da documentação, e convém dar o link.
- A Dona Cida cita "agendar atendimento presencial pelo 135" como o caminho da pessimista. A fonte cita o 135 como canal de agendamento, mas não diz nada sobre falha do rosto [15]. A ligação é hipótese.
- A Gerente não diz por quanto tempo o banco guarda, ao mesmo tempo, documento e selfie e a prova assinada, nem quem governa essa transição. A variação do regulador pede isso: enquanto os dois convivem, o banco guarda o dado sensível que a prova deveria dispensar (opinião da minha área) [5].

## Resposta às críticas recebidas

- **Rafael, Caio e Marina, a captura do Edvaldo em um passo, sem falha:** já corrigido na rodada 2. A versão atual tem dois passos e a recusa na principal.
- **Rafael, a Lia sem o passo do documento e sem a otimista por som:** já corrigido na rodada 2.
- **Marina e Caio, o calendário antigo da Paula:** já corrigido na rodada 2 [14].
- **Correção minha:** na rodada 2, escrevi que a matéria do INSS não fala de agendamento pelo 135. Errei: ela cita o 135 como canal para agendar o atendimento presencial [15]. Rafael e Caio estavam certos nesse ponto.
- **Mantenho:** a matéria do INSS cita a filha e o genro, e não a neta [15]. A neta vem das personas [1].

## Defesa e negociação

### Inegociáveis

Os três permanecem. Nenhum colega os contestou nesta rodada, e os três já estão nas versões dos demais.

1. **O que é:** cada jornada de titular mostra para quem vão o rosto e o documento e quem pode cruzar esses dados.
    - **Por que:** a equipe decidiu que o verificador recebe menos dado sensível, que a biometria não sai do aparelho e que o rastreio é vedado [2]. O guia da ANPD exige coleta só do indispensável [14].
    - **Importância para o produto:** é onde a carteira tem de vencer o que existe hoje.
2. **O que é:** a jornada de perda ou roubo do aparelho fica entre as priorizadas, como excepcional, por último.
    - **Por que:** a recuperação refaz o vínculo e nenhum caminho mais fraco a pula. É piso de segurança, fora do ranking [2]. Cerca de 917 mil celulares roubados ou furtados em 2024 [10].
    - **Importância para o produto:** sem ela no MVP, alguém cria depois um atalho por SMS, que o golpe do chip explora.
3. **O que é:** a jornada do verificador mostra o que o resultado da checagem garante e o que não garante.
    - **Por que:** "válido" quer dizer assinatura conferida até a AC Raiz (a autoridade certificadora no topo da cadeia), credencial não revogada e prova ligada à chave, e não que a pessoa diante do celular é a descrita [2]. Deepfake já engana a checagem facial [11].
    - **Importância para o produto:** um banco ou uma plataforma que espera da prova o que ela não garante gera requisito errado e fraude aprovada.

### Pontos em disputa

Rodada final: cada ponto fecha em proposta assinada ou em impasse.

**1. Lugar do roubo no MVP**

- **Ponto:** o roubo entra como prioridade do MVP?
- **Minha resposta:** sim, como excepcional priorizada, por último.
- **Por que coloquei:** a existência de uma recuperação por novo vínculo é piso; só a facilidade dela está em 3 de 9 [2].
- **Importância para o produto:** o MVP pode ter uma recuperação difícil, mas não uma por SMS.
- **Resposta dos demais:** Marina, Caio e Rafael assinam "excepcional priorizada, por último".
- **Minha posição:** fechado. Assino.
- **Proposta que eu assinaria:** a do Rafael, com o golpe do chip, o código no celular roubado e o bloqueio dos apps bancários pelo Celular Seguro [9].

**2. A estimativa de idade pela navegação**

- **Ponto:** otimista ou excepcional na Bia?
- **Minha resposta:** excepcional, com a nota de que a plataforma analisa o comportamento dela.
- **Por que coloquei:** ela não pede o rosto, mas observa a pessoa, e a equipe decidiu que o rastreio é vedado [2][14].
- **Importância para o produto:** a carteira não deve copiar uma facilidade que observa a pessoa sem ela saber.
- **Resposta dos demais:** Marina e Rafael: excepcional, com a nota. Caio: otimista, com a nota.
- **Minha posição:** cedo no rótulo, se for preciso: é preferência. A nota é o que importa (inegociável 1), e as quatro versões a têm.
- **Proposta que eu assinaria:** a da Marina e do Rafael: otimista é a plataforma guardar o resultado; estimativa pela navegação como excepcional, com a nota. O Caio não tem inegociável nesse ponto e já cedeu em parte.

**3. O sinal de idade da loja na Paula**

- **Ponto:** o sinal da loja entra como otimista ("basta para o risco menor") ou como dependência com risco?
- **Minha resposta:** passo da jornada, com a anotação de quem passa a ver o quê.
- **Por que coloquei:** a loja vira um ator novo na cadeia de confiança. A API devolve uma faixa de idade, está em beta e só é obrigatória no Brasil a partir de janeiro de 2027 [16]. A documentação não diz como a idade foi obtida nem o que a loja registra sobre o app que pergunta [16].
- **Importância para o produto:** se a Paula aceita uma faixa sem saber o que ela garante, repete o erro do "aprovado" na Gerente.
- **Resposta dos demais:** Marina: otimista "basta para o risco menor". Rafael: pessimista "não chega ou é só declarado". Caio: segue a PO.
- **Minha posição:** cedo em parte. Se o sinal basta para o risco moderado é questão regulatória, da PO. Não cedo em a jornada dizer o que o sinal garante (inegociável 3).
- **Proposta que eu assinaria:** a otimista da Marina, marcada como hipótese, e a pessimista do Rafael, sem a parte do "só declarado" até ele dar a fonte. A anotação diz que a faixa não informa como foi obtida.

**4. Fontes da Dona Cida**

- **Ponto:** o que a matéria do INSS sustenta.
- **Minha resposta:** aviso só pelo app, senha gov.br difícil, receio de clicar, INSS sem contato por WhatsApp, 135 e Balcão Gov.br para o presencial [15].
- **Por que coloquei:** conferi de novo a fonte. A neta e o medo de golpe vêm das personas [1].
- **Importância para o produto:** o passo 1 (saber quem pede) é onde a carteira mostra um verificador identificado [2]. Ele precisa de base certa.
- **Resposta dos demais:** Rafael e Caio citam o 135; Marina tira a fonte e marca como hipótese.
- **Minha posição:** cedo no 135, porque eu estava errada. Não toca inegociável.
- **Proposta que eu assinaria:** a jornada do Caio, com a neta das personas [1], o 135 e o Balcão Gov.br como canais do atendimento presencial [15] e a falha do rosto como hipótese.

### Pontos de acordo

- Sete jornadas, nesta ordem: Edvaldo, Gerente, Bia (idade), Paula, Lia, Dona Cida e Bia (roubo), esta como excepcional priorizada.
- As jornadas descrevem como a pessoa faz hoje, sem a carteira.
- Edvaldo: objetivo de receber na própria conta, documento e selfie em passos separados, recusa na principal.
- Gerente: objetivo de reduzir a fraude sem perder conversão, passo do "aprovado" antes da prova de conceito, variação da auditoria.
- Paula: prazo do guia da ANPD, adaptação até 17 de março de 2027 [14].
- Quem confirmou: Lia, Dona Cida e a variação do Edvaldo dizem que outra pessoa fez a etapa.
- Para onde vão o rosto e o documento: anotado nas jornadas de titular das quatro versões.
- Reuso da idade entre parceiras como excepcional, com a nota de cruzamento.

## Posição e convergência

Cedo no rótulo da estimativa de idade, no 135 da Dona Cida (eu errei a leitura da fonte) e na otimista da Paula como hipótese da PO. Não cedo em a Paula dizer o que o sinal da loja garante, nem nos três inegociáveis, que já estão nas quatro versões. Mudou da rodada 2: Gerente com o ponto de partida da Marina; Paula com a pessimista do Rafael e a anotação sobre a faixa de idade [16]; Dona Cida com as fontes corrigidas [15]; roubo com o congelamento dos apps bancários [9].

**Impasses:** nenhum. Todos os pontos fecham com proposta assinada. Fica para o facilitador só a escolha de rótulo da estimativa de idade (otimista, para o Caio, ou excepcional, para os outros três), que não toca inegociável de ninguém.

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
| Ponto de partida | A prevenção à fraude avisa que uma conta aprovada era de outra pessoa, e o painel mostra alta de foto sobreposta e deepfake [6][11] |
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
- **Excepcional:** a plataforma estima a idade pela navegação, e ela não envia nada [7]. A plataforma analisa o comportamento dela, o que o guia da ANPD chama de inferência por consumo e preferências [14].
- **Excepcional:** o fornecedor reaproveita a idade já confirmada em outra plataforma parceira [7].

**Anotações (visão técnica)**

- No passo 5, o que ela envia pode ir para um terceiro: 11 de 25 serviços terceirizam [8]. Um fornecedor que atende várias plataformas pode saber em quais delas ela verificou a idade (hipótese).
- O reuso entre parceiras é cômodo, mas é o cruzamento que a desvinculação forte evitaria, e que o produto ainda não garante [2].
- A estimativa pela navegação esbarra na vedação ao rastreio que a equipe registrou [2]. A selfie pode ser enganada por deepfake [7][11].

### Jornada: Paula da plataforma e cumprir o ECA Digital sem perder usuários

| Passo | Descrição |
|---|---|
| Ponto de partida | O jurídico avisa que a ANPD divulgou o guia de aferição de idade e que a autodeclaração não basta para o risco alto [14] |
| 1 | Anota o prazo: adaptação até 17 de março de 2027 e fiscalização a partir do dia 18 [14] |
| 2 | Classifica os recursos da plataforma nos três níveis de risco do guia [14] |
| 3 | Confere se a loja de apps e o sistema do celular já mandam um sinal de idade [14][16] |
| 4 | Compara documento, selfie, cartão e estimativa pela navegação para os recursos de risco alto [7][8] |
| 5 | Contrata um fornecedor pronto, como 11 de 25 serviços já fazem [8] |
| 6 | Testa o efeito na conversão antes de liberar para todos (hipótese) |
| 7 | Libera a checagem e acompanha abandono e reclamações (hipótese) |
| Objetivo atingido | Mostra ao jurídico que cumpre a lei sem perda relevante de usuários (hipótese) |

**Variações**

- **Principal:** cumpre com documento e selfie, mas o rosto fica com ela ou com o fornecedor, e a ANPD já pediu cautela com a biometria facial [13].
- **Pessimista, priorizada:** os usuários desistem na checagem perto do prazo, e a conversão cai (hipótese).
- **Pessimista:** o sinal da loja ainda é beta e só é obrigatório no Brasil a partir de janeiro de 2027, e não chega para parte dos usuários [16]. Ela precisa aferir de novo quem ficou sem ele.
- **Excepcional, priorizada:** quem não tem documento, como refugiados, fica de fora se o método for só documento, e ela precisa de um segundo método [13].
- **Otimista:** o sinal da loja basta para os recursos de risco moderado, e ela só afere os de risco alto (hipótese) [14].

**Anotações (visão técnica)**

- No passo 5, o fornecedor recebe o rosto ou o documento de usuários de várias plataformas e pode cruzá-los (hipótese) [8].
- No passo 3, o sinal é só uma faixa de idade, sem dizer como foi obtida [16]. A loja vira ponto central da cadeia de confiança e pode saber quais apps pediram a idade (hipótese): a documentação não diz o que ela registra [16].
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
| Ponto de partida | Recebe um aviso de que precisa confirmar dados pelo aplicativo, como o INSS passou a fazer só pelo app [15] |
| 1 | Não sabe se o aviso é do banco ou golpe, e tem receio de clicar [1][15] |
| 2 | Liga para a neta e espera ela ter tempo de ir até a casa dela (hipótese) [1] |
| 3 | Vê a neta recuperar a senha gov.br, que ela acha difícil, e digitar tudo [1][15] |
| 4 | Segura o celular para a selfie, a mão treme, e repete (hipótese) [1] |
| 5 | Pergunta o que foi enviado e ouve "já foi, vó" (hipótese) |
| Objetivo atingido | O cadastro está confirmado, mas pela neta, que agora conhece a senha e o PIN [1] |

**Variações**

- **Pessimista:** o rosto não é reconhecido, e ela agenda atendimento presencial pelo 135 ou procura um Balcão Gov.br (hipótese) [15].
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
| 2 | Entra no gov.br e emite o alerta no Celular Seguro, que avisa operadora e bancos e congela os apps bancários [9] |
| 3 | Bloqueia o aparelho pela conta Google ou Apple [9] |
| 4 | Liga para a operadora, bloqueia a linha e registra o boletim de ocorrência online [9] |
| 5 | Troca as senhas de e-mail, redes e banco em outro aparelho [9] |
| 6 | Compra outro celular e recupera o número com um chip novo (hipótese) |
| 7 | Reinstala os apps e refaz a validação em cada banco, um por um (hipótese) |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal:** a da tabela.
- **Pessimista:** sem outro aparelho e sem entrar no gov.br, ela depende de uma pessoa de confiança já cadastrada [9]. Até lá, quem roubou e conhece o bloqueio de tela usa os apps (hipótese).
- **Excepcional:** ela pede só o bloqueio do IMEI à operadora e não bloqueia o aparelho pela conta Google ou Apple [9].
- **Excepcional:** o código de confirmação do gov.br ou do banco chega no próprio celular roubado, e ela vai à agência (hipótese).
- **Excepcional:** um golpista pede um chip novo em nome dela e recebe os códigos de redefinição de senha (hipótese).
- **Otimista:** a pessoa de confiança já cadastrada emite o alerta na hora [9].

**Anotações (visão técnica)**

- O passo crítico é o intervalo entre o roubo e os bloqueios dos passos 2 e 3. Nesse intervalo, a credencial ainda pode ser apresentada? Quem pede a revogação: ela, a pessoa de confiança ou o emissor? O que o aparelho ainda permite nesse tempo é tema do Rafael.
- A recuperação na carteira refaz o vínculo, e nenhum caminho por SMS ou e-mail pula esse passo [2]. A variação do chip mostra por quê.

### Dúvidas e premissas

- Não há fonte pública recente com o abandono por etapa na abertura de conta pelo app no Brasil. Os passos 5 a 7 do Edvaldo são hipóteses para pesquisa.
- Não confirmei se o guia da ANPD de dezembro de 2026 é a versão final [14].
- Não encontrei na documentação do Google como a faixa de idade é obtida nem o que a loja registra sobre o app que pergunta [16].
- Para a pesquisa com usuários: a Bia percebe que a estimativa pela navegação analisa o que ela faz?
- Para o Rafael: o que o aparelho roubado ainda permite até os bloqueios dos passos 2 e 3, inclusive na variação em que só o IMEI foi bloqueado? A resposta diz quanto a revogação da credencial precisa ser rápida.
- Para a PO: o custo de integrar [12] leva o banco a contratar um intermediário para conferir a prova? Se levar, a arquitetura precisa dizer o que esse intermediário pode ver e guardar.
- Premissa: por quanto tempo o banco guarda documento e selfie junto com a prova assinada, e quem governa essa transição, ainda não está decidido [5].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Personas (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Comportamentos, dores e hipóteses de Edvaldo, Bia, Lia, Dona Cida, Gerente e Paula; a neta e o medo de golpe | Resposta às críticas, ponto 4, todas as jornadas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Piso de segurança fora do ranking; recuperação por novo vínculo; facilidade em 3 de 9; significado de "válido"; rastreio vedado pela ANPD; desvinculação "ainda não" | Elogio ao Rafael, inegociáveis, pontos 1 a 4, anotações |
| 3 | [Cetic.br, TIC Domicílios 2024, principais resultados](https://cetic.br/media/analises/tic_domicilios_2024_principais_resultados.pdf) | 2024 | Atividade 3 | 37% das classes DE usam só o Wi-Fi | Edvaldo |
| 4 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Edvaldo, Bia (idade) |
| 5 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Crítica ao Rafael, Gerente, dúvidas e premissas |
| 6 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Foto sobreposta; desbancarizados são o alvo principal | Edvaldo, Gerente |
| 7 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova | Selfie, documento ou cartão; estimativa pela navegação; reuso entre parceiras; deepfake | Bia (idade), Paula |
| 8 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Atividade 3 | Documento com foto é o mais usado; a maioria afere depois do cadastro; 11 de 25 terceirizam | Bia (idade), Paula |
| 9 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova (reconferida nesta rodada) | Celular Seguro avisa operadoras e bancos e congela os apps bancários; pessoa de confiança; bloqueio pela conta Google ou Apple e do IMEI pela operadora | Elogio ao Rafael, crítica à Marina, ponto 1, Bia (roubo) |
| 10 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Atividade 3 | Cerca de 917 mil celulares roubados ou furtados em 2024 | Inegociável 2, Bia (roubo) |
| 11 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Inegociável 3, Gerente, Bia (idade) |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar recai sobre quem verifica. Texto de fornecedor | Crítica ao Caio, Gerente, dúvidas e premissas |
| 13 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova | Cautela da ANPD com a biometria facial; risco de excluir quem não tem documento | Paula |
| 14 | [Mobile Time, ANPD divulga guia sobre aferição de idade](https://mobiletime.com.br/noticias/09/12/2026/anpd-guia-afericao-idade-2) | 2026 | Pesquisa nova (fonte da Marina, conferida na rodada 2) | Adaptação até 17/03/2027 e fiscalização a partir de 18/03; três níveis de risco; sinal de idade da loja e do sistema; inferência por consumo e preferências; cita credenciais verificáveis. Não diz se é versão final | Inegociável 1, ponto 2, Bia (idade), Paula |
| 15 | [Folha PE (Agência O Globo), idosos enfrentam barreiras digitais para acessar serviços do INSS](https://www.folhape.com.br/noticias/idosos-enfrentam-barreiras-digitais-para-acessar-servicos-do-inss/414927/) | 2025 | Pesquisa nova (reconferida nesta rodada) | Aviso só pelo app; senha gov.br difícil; ajuda da filha e do genro; receio de clicar; 135 e Balcão Gov.br para o presencial; INSS não contata por WhatsApp. Não fala de falha do rosto | Crítica ao Rafael, resposta às críticas, ponto 4, Dona Cida |
| 16 | [Android Developers, Play Age Signals API](https://developer.android.com/google/play/age-signals/use-age-signals-api?hl=pt) e [proteções regionais](https://developer.android.com/distribute/age-appropriate-experiences/regional-protections) | 2026 | Pesquisa nova (fonte do Rafael, conferida) | API em beta; devolve faixa de idade (0-12, 13-15, 16-17, 18+); obrigatória no Brasil a partir de janeiro de 2027. Não diz como a idade foi obtida nem o que se registra do app que pergunta | Críticas à Marina e ao Rafael, elogio ao Rafael, ponto 3, Paula |
