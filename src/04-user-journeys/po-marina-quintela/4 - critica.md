# Atividade 4: Jornadas dos usuários, crítica da rodada 3, a última (Marina Quintela, PO)

## Elogios e críticas aos demais

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- Cedeu no prazo da Paula depois de conferir a fonte, sem opinar fora da área dele. É assim que os pontos se fecham.
- Na Bia, o passo "hesita, pensando em quantas empresas já têm o rosto dela" mostra onde a plataforma perde a usuária. É o abandono que a Paula mede.
- A nota "os passos 5 a 7 existem porque o banco tem de verificar a identidade" liga a dor do Edvaldo à obrigação de quem paga [2].

**Críticas**

- Na Bia, manteve a estimativa pela navegação como otimista, cedendo a uma posição que Helena, Rafael e eu já tínhamos largado. A otimista que sobra nas três versões é a dele: a plataforma guarda o resultado.
- Na Dona Cida, aceitou que a matéria do INSS "não fala de golpe". Conferi: ela fala de fraude, do "receio de clicar" e diz que o INSS não faz contato por WhatsApp [21]. A ajuda que ela cita é da filha e do genro, e não da neta.
- A Gerente segue sem o passo do custo de integrar. É ali que o banco desiste de comprar [8], e as outras três versões o têm.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- A precisão sobre o roubo fecha a nossa divergência: o MVP garante que a recuperação exista, refaça o vínculo e revogue a credencial antiga, mas não precisa ser fácil. Isso respeita o 3 de 9 [2].
- A anotação de que a loja de apps vira ponto central e pode saber quais apps pediram a idade é a pergunta que a Paula faria ao escolher o método. Conferi: a matéria não diz o que o sinal leva [15].
- A leitura da fonte do INSS é a correta: filha e genro, Balcão Gov.br e o aviso de que o INSS não usa WhatsApp [21].

**Críticas**

- Na Paula, a otimista "o sinal da loja basta para o risco moderado" segue sem o limite que o Rafael trouxe: a API do Google está em beta e só é obrigatória no Brasil a partir de janeiro de 2027 [20].
- O roubo tem sete passos e seis variações. A atividade pede nível intermediário; o bloqueio pela conta Google ou Apple e a troca de senhas cabem num passo só.
- Na Dona Cida, a pessimista cita só o Balcão Gov.br. A mesma matéria diz que o atendimento presencial do INSS se agenda pelo 135 [21].

### Rafael Takahashi (Desenvolvedor Mobile)

**Elogios**

- Trouxe a documentação da API de sinal de idade do Google. Conferi: beta, Android 6 ou superior e obrigatória no Brasil a partir de janeiro de 2027 [20]. É uma data que muda o plano da Paula.
- A pergunta à PO ("se o sinal bastar no risco menor, onde a prova da carteira ainda é necessária?") é a pergunta de negócio certa. Respondo no ponto 1.
- A nota "na recuperação, a selfie vai de novo a cada banco" mostra o custo do roubo para a titular e para cada verificador.

**Críticas**

- A fonte [20] não diz que a idade "pode ser só declarada pelo usuário, sem confirmação". Ela diz que a API responde se o usuário escolher compartilhar a faixa de idade, e cita verificação pelo Google no Texas. O ponto é incerteza, e não fato.
- Na Dona Cida, também diz que a matéria do INSS "não trata de golpe". Ela trata de fraude e do receio de clicar [21].
- Na Paula, tirou o passo de testar o efeito na conversão antes de liberar para todos. É como ela mede "sem perder usuários", o objetivo da jornada (opinião da minha área).

## Resposta às críticas recebidas

- **Já corrigido na rodada 2 (Caio, Helena):** a estimativa de idade pelo uso deixou de ser otimista e virou excepcional. Agora acrescento que o guia da ANPD a chama de inferência por consumo e preferências online [15].
- **Já corrigido na rodada 2 (Caio, Rafael):** a pessimista do Edvaldo é hipótese, o Butão saiu da otimista e o roubo tem o golpe do chip.
- **Aceito (Helena):** o roubo é excepcional priorizada, e o MVP garante uma recuperação que refaz o vínculo e revoga a credencial antiga, ainda que difícil [2].
- **Aceito (Helena):** o passo do sinal da loja ganha a anotação de quem passa a ver o quê, porque a matéria não diz o que o sinal leva [15].
- **Aceito em parte (Rafael):** a otimista da Paula supunha demais. A API é beta e só é obrigatória no Brasil em janeiro de 2027 [20], então a otimista vira hipótese condicional e entra a pessimista dele. Rejeito "a idade pode ser só declarada": a fonte não diz isso.
- **Aceito (inegociável 3 do Rafael, Caio e Helena já tinham):** o roubo ganha a variação do código que chega no próprio celular roubado.
- **Aceito (inegociável 1 da Helena):** Lia, Dona Cida e o roubo passam a dizer para quem vão o rosto e o documento.

## Defesa e negociação

### Inegociáveis

Os dois permanecem. A fonte nova do Rafael [20] não derruba nenhum: ela acrescenta uma data de plataforma, que trato como incerteza, e não como lei.

1. **O que é:** cada um dos dois primeiros casos tem a jornada do titular e a do verificador que paga: Gerente do funil na abertura de conta e Paula na prova de idade. **Por que:** produto de dois lados só funciona se cada lado tiver motivo para entrar, e o custo de integrar recai sobre quem verifica [8]. Os objetivos 1 e 2 se medem no verificador [2]. **Importância para o produto:** sem a jornada de quem paga, não há MVP que alguém compre. Os quatro já a aceitam.
2. **O que é:** prazo legal entra como restrição com data, e regra em consulta entra como incerteza. **Por que:** o guia da ANPD dá adaptação até 17 de março de 2027 e fiscalização a partir de 18 de março [15]. Princípio do meu perfil. **Importância para o produto:** o prazo é a janela de venda para as plataformas. Os quatro já usam essa data.

### Pontos em disputa

**1. Paula: sinal de idade da loja e otimista**

- **Ponto:** quanto o sinal da loja resolve para a Paula.
- **Minha resposta:** otimista "o sinal da loja basta para o risco menor".
- **Por que coloquei:** o guia põe a loja e o sistema como primeiro a aferir a idade [15].
- **Importância para o produto:** se o sinal basta no risco menor, a carteira vende para o risco alto e para quem o sinal não alcança. É a resposta à pergunta do Rafael.
- **Resposta dos demais:** Rafael: incerteza técnica, com pessimista [20]. Helena: otimista como hipótese, com a anotação de quem vê o quê. Caio: segue a PO.
- **Minha posição:** cedo em parte. Fica de fora a otimista como fato; o passo do sinal fica, porque está no guia [15].
- **Proposta que eu assinaria:** passo 3 mantido; otimista como hipótese "a partir de janeiro de 2027, se o sinal vier confirmado" [20]; pessimista do Rafael, sem a frase de "só declarada"; anotação da Helena. **Convergência.**

**2. Paula: teste da conversão antes de liberar**

- **Ponto:** a jornada tem o passo de testar o efeito na conversão?
- **Minha resposta:** sim.
- **Por que coloquei:** é como a Paula mede "sem perder usuários"; 76% de quem largou sites pela prova de idade não queria compartilhar dados [17].
- **Importância para o produto:** é a métrica que a carteira precisa melhorar para ser comprada.
- **Resposta dos demais:** Helena mantém. Rafael tirou, sem argumento contra. Caio segue a PO.
- **Minha posição:** não cedo (inegociável 1: a jornada de quem paga mostra como ela mede o resultado).
- **Proposta que eu assinaria:** passo mantido, como na versão da Helena. Não fere inegociável do Rafael, que trata de captura e de caminho alternativo. **Convergência.**

**3. Bia: qual é a otimista**

- **Ponto:** a estimativa pela navegação é otimista ou excepcional?
- **Minha resposta:** excepcional, com a nota de que ela é observada sem saber.
- **Por que coloquei:** aceitei a leitura do Caio na rodada 2. O guia chama isso de inferência por consumo e preferências online [15].
- **Importância para o produto:** a carteira não deve copiar uma facilidade que observa a pessoa.
- **Resposta dos demais:** Helena e Rafael: excepcional, com a otimista "a plataforma guarda o resultado". Caio: estimativa como otimista com nota, cedendo a uma maioria que já tinha mudado.
- **Minha posição:** cedo: adoto a otimista "guarda o resultado", que é a proposta original do Caio.
- **Proposta que eu assinaria:** otimista "guarda o resultado e não repete a prova naquele serviço" (hipótese); estimativa como excepcional, com a nota. Não toca inegociável do Caio, que declarou o ponto como preferência. **Convergência.**

**4. Dona Cida: o que a fonte do INSS sustenta**

- **Ponto:** quais passos a matéria do INSS sustenta.
- **Minha resposta:** a jornada se apoiava só nas personas [1].
- **Por que coloquei:** a fonte estava em disputa.
- **Importância para o produto:** o teste no CRAS precisa partir do que é fato e do que é hipótese.
- **Resposta dos demais:** Caio e Rafael: não fala de golpe; 135. Helena: fala de fraude e do WhatsApp; filha e genro; Balcão Gov.br. Conferi: fala de fraude, do receio de clicar, do 135 e do Balcão Gov.br, e não fala da falha do rosto [21].
- **Minha posição:** cedo à fonte, nos dois lados. O desenho da jornada é do Caio.
- **Proposta que eu assinaria:** a jornada do Caio, com o medo de golpe das personas [1] e o receio de clicar e o "INSS não usa WhatsApp" da matéria [21]; a neta vem das personas [1]; pessimista com 135 ou Balcão Gov.br [21]; a falha do rosto como hipótese. **Convergência.**

**5. Roubo: variações e o que o MVP garante**

- **Ponto:** quais variações entram e o que o MVP garante na recuperação.
- **Minha resposta:** excepcional priorizada, com o golpe do chip, sem o código no celular roubado.
- **Por que coloquei:** a recuperação ficou em 3 de 9 no ranking [2].
- **Importância para o produto:** define se a recuperação pode confiar em SMS.
- **Resposta dos demais:** Rafael: código no celular roubado é inegociável 3 dele. Helena: o MVP garante que a recuperação exista, mesmo difícil. Caio: segue os dois.
- **Minha posição:** cedo. O 3 de 9 é a facilidade, e não a existência [2].
- **Proposta que eu assinaria:** a jornada priorizada como excepcional, por último, com o golpe do chip e o código no celular roubado; o MVP garante uma recuperação que refaz o vínculo e revoga a credencial antiga, sem precisar ser fácil. **Convergência.**

**6. Gerente: passo do custo de integrar**

- **Ponto:** a jornada tem o passo do custo de integrar?
- **Minha resposta:** sim.
- **Por que coloquei:** o custo de integrar recai sobre quem verifica [8].
- **Importância para o produto:** é onde o banco desiste de comprar. Se a jornada não o mostra, o MVP não mira nele.
- **Resposta dos demais:** Helena e Rafael têm o passo. Caio não tem, mas na rodada 2 disse que assina a minha Gerente.
- **Minha posição:** não cedo (inegociável 1).
- **Proposta que eu assinaria:** a minha Gerente, com o ponto de partida da Helena e o passo do "aprovado" antes do piloto, já assinada por Caio e Helena. **Convergência.**

**7. Lia: fonte da otimista (fora da minha área)**

- **Ponto:** a orientação por som tem fonte ou é hipótese?
- **Minha resposta:** hipótese.
- **Por que coloquei:** não abri a fonte do Caio.
- **Importância para o produto:** pouca para o negócio. É a resposta ao critério de lançamento [2].
- **Resposta dos demais:** Caio e Rafael: com fonte. Helena: hipótese, por falta de dado de resultado.
- **Minha posição:** cedo. É método de pesquisa e acessibilidade, área do Caio.
- **Proposta que eu assinaria:** a do Caio e do Rafael, com a ressalva da Helena de que a fonte mostra que o recurso existe, e não que funciona. **Convergência.**

### Pontos de acordo

- As jornadas descrevem o hoje, sem a carteira.
- Sete jornadas, nesta ordem: Edvaldo, Gerente, Bia (idade), Paula, Lia, Dona Cida e Bia (roubo), esta como excepcional priorizada.
- Prazo da Paula: adaptação até 17 de março de 2027, fiscalização a partir de 18 de março [15].
- A principal do Edvaldo tem recusa na captura, com documento e selfie em passos separados.
- Quando outra pessoa faz o passo, o objetivo atingido diz isso (Lia, Dona Cida, variação do Edvaldo).
- Cada jornada de titular diz para quem vão o rosto e o documento.
- O "aprovado" e o "válido" não garantem quem segura o celular [2].

## Posição e convergência

Cedo: otimista da Paula como hipótese com o limite da API [20], otimista da Bia do Caio, fontes da Dona Cida, código no celular roubado e a precisão da Helena sobre a recuperação. Não cedo: passo do custo na Gerente e passo do teste de conversão na Paula (inegociável 1); as duas propostas já têm o apoio da maioria e não ferem inegociável de ninguém. Mudou: Paula com otimista condicional, pessimista do sinal e anotação de quem vê; Bia com otimista; Dona Cida com fonte do INSS; roubo com o código no celular roubado; Lia, Dona Cida e roubo dizem para onde vão o rosto e o documento.

**Impasses:** nenhum. Os sete pontos fecham em convergência. A frase do Rafael de que a idade da loja "pode ser só declarada" fica para o facilitador só como divergência de fonte, e não de inegociável.

## Versão remontada

**Minha priorização.** Os dois primeiros casos, abertura de conta e prova de idade, com o titular e o verificador que paga em cada um [2]: Edvaldo e Gerente do funil, Bia e Paula. Depois, Lia e Dona Cida, que testam o critério de lançamento [2]. Por fim, o roubo do celular, como excepcional priorizada: o MVP garante uma recuperação que refaz o vínculo, ainda que difícil [2]. Sandra é parceira, não usuária [1]. As jornadas descrevem como a pessoa faz hoje, sem a carteira.

### Jornada: Edvaldo do bico e receber o pagamento dos bicos por Pix na própria conta

| Passo | Descrição |
|---|---|
| Ponto de partida | Termina um conserto e o cliente pergunta a chave Pix dele (hipótese) |
| 1 | Passa a chave do irmão, porque não tem conta que funcione (hipótese) |
| 2 | À noite, no Wi-Fi do vizinho, baixa o app de um banco digital [1] |
| 3 | Apaga fotos e apps para o banco caber no celular (hipótese) [1] |
| 4 | Digita CPF, celular e e-mail e aceita os termos sem ler [1] |
| 5 | Fotografa o documento, que sai escuro, e repete (hipótese) [1] |
| 6 | Tenta a selfie várias vezes, porque a câmera não foca [1] |
| 7 | Recebe "cadastro em análise" e espera, sem saber o motivo (hipótese) |
| 8 | Recebe a aprovação e cria a chave Pix |
| Objetivo atingido | Recebe o próximo bico na própria conta |

**Variações**

- **Principal (a de cima):** abre a conta depois de várias tentativas e de um dia de espera. O documento e o rosto dele ficam com o banco e com o fornecedor que confere a selfie (hipótese). Num cadastro simulado em dez bancos digitais, 22,4% desistiram, e na vida real pode ser mais [18].
- **Pessimista, priorizada:** a selfie reprova sem explicação. Ele tenta outro banco, o que deixa documento e rosto em mais uma empresa, ou desiste e continua com a conta do irmão (hipótese).
- **Excepcional:** descobre que já existe uma conta no nome dele, aberta com documento fraudado [7]. Precisa ir à agência e registrar ocorrência.
- **Excepcional, com ajuda:** quem mora com ele faz o cadastro no celular dele e passa a saber a senha (hipótese) [1].

### Jornada: Gerente do funil e reduzir a fraude cadastral sem perder conversão

| Passo | Descrição |
|---|---|
| Ponto de partida | A prevenção à fraude avisa que uma conta aprovada era de outra pessoa, e o painel mostra alta de foto sobreposta e deepfake [7][13] |
| 1 | Pede à prevenção à fraude os casos que passaram pelo fornecedor atual (hipótese) |
| 2 | Pergunta o que o "aprovado" do fornecedor conferiu de fato nesses casos (hipótese) |
| 3 | Pesquisa outros fornecedores e o que os bancos de fora já testaram [14][10] |
| 4 | Pergunta ao jurídico se o novo método cumpre a Res. CMN 4.753 [9] |
| 5 | Pede ao time técnico uma estimativa de integração, que esbarra no custo de cada fornecedor novo [8] |
| 6 | Roda uma prova de conceito com uma fatia pequena dos cadastros, contra o fluxo atual [6] |
| 7 | Mede conversão, fraude e tempo de cadastro na prova de conceito [6] |
| 8 | Leva o resultado ao comitê, com o jurídico e o compliance (hipótese) |
| Objetivo atingido | Aprova a integração e vê a fraude cair no painel sem queda da conversão |

**Variações**

- **Principal (a de cima):** leva meses, e não semanas, porque cada passo depende de outra área (hipótese).
- **Pessimista, priorizada:** o jurídico não tem certeza de que o método cumpre a norma, ou o custo de integração não fecha [9][8]. Ela mantém o fornecedor e aperta as regras, o que derruba a conversão (hipótese).
- **Excepcional:** um ataque com deepfake passa pelo fornecedor atual e vira prioridade da diretoria [13].
- **Excepcional, auditoria:** o regulador pede ao banco o que ele conferiu e guardou de uma conta fraudulenta, e ela precisa mostrar a evidência (hipótese) [9].

### Jornada: Bia do Pix e provar que é maior de idade para usar um recurso de uma plataforma

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus, abre um app de jogos ou de relacionamento que já usa (hipótese) |
| 1 | Tenta usar um recurso novo, como chat ou transmissão ao vivo [3][4] |
| 2 | Recebe o aviso de que precisa confirmar a idade, porque clicar em "tenho 18" não vale mais [11] |
| 3 | Vê as opções: documento, selfie ou cartão de crédito [3][4] |
| 4 | Fotografa o documento com foto e, quando pedem, tira a selfie junto [3] |
| 5 | Aceita os termos do fornecedor terceirizado sem ler [3][1] |
| 6 | Espera o resultado (hipótese) |
| Objetivo atingido | Usa o recurso liberado |

**Variações**

- **Principal (a de cima):** consegue, mas entrega documento e rosto a um terceiro que não conhece, como em 11 de 25 serviços [3].
- **Pessimista, priorizada:** a checagem reprova ou ela não quer entregar o rosto, e usa outro app (hipótese). No Reino Unido, 76% de quem largou sites adultos pela prova de idade não queria compartilhar dados, e 71% desconfiava do terceiro [17].
- **Otimista:** a plataforma guarda o resultado, e ela não repete a prova naquele serviço (hipótese).
- **Excepcional, apostas:** a plataforma de apostas exige provar os 18 anos já no cadastro, por fornecedor terceirizado [3].
- **Excepcional, sem enviar nada:** a plataforma estima a idade pelo uso do app [4]. Ela não envia nada, mas é observada sem saber; o guia da ANPD chama isso de inferência por consumo e preferências online [15].
- **Excepcional, idade reaproveitada:** outra plataforma aceita a idade já confirmada pelo mesmo fornecedor; é cômodo, mas o fornecedor sabe onde ela se verificou (hipótese).

### Jornada: Paula da plataforma e cumprir o ECA Digital sem perder usuários

| Passo | Descrição |
|---|---|
| Ponto de partida | O jurídico avisa que a ANPD divulgou o guia de aferição de idade e que a autodeclaração não basta [15][11] |
| 1 | Anota o prazo: adaptação até 17 de março de 2027, com fiscalização a partir do dia seguinte [15] |
| 2 | Classifica os recursos da plataforma pelo nível de risco que o guia define [15] |
| 3 | Confere se a loja de apps e o sistema do celular já mandam um sinal de idade [15][20] |
| 4 | Compara documento, selfie, cartão e estimativa pelo uso para os recursos de risco alto [3][4] |
| 5 | Contrata um fornecedor pronto, como 11 de 25 serviços já fazem [3] |
| 6 | Testa o efeito da checagem na conversão antes de liberar para todos (hipótese) |
| 7 | Libera a checagem e acompanha o abandono e as reclamações (hipótese) |
| Objetivo atingido | Mostra ao jurídico que cumpre a lei sem perda relevante de usuários |

**Variações**

- **Principal (a de cima):** cumpre com documento e selfie, mas o rosto fica com ela ou com o fornecedor, método com o qual a ANPD pediu cautela [5]. O risco fica com ela.
- **Pessimista, priorizada:** os usuários desistem na checagem por não quererem entregar dados [17], e a conversão cai perto do prazo.
- **Pessimista:** o sinal da loja não chega a parte dos usuários, e ela precisa aferir de novo quem já entrou (hipótese). A API do Google ainda é beta e só é obrigatória no Brasil a partir de janeiro de 2027 [20].
- **Excepcional, priorizada:** usuários sem documento, como refugiados, ficam de fora se o método for só documento [5]. Ela precisa manter um segundo método.
- **Otimista:** a partir de janeiro de 2027, se o sinal da loja vier confirmado, ele basta para os recursos de risco menor, e ela só afere os de risco alto (hipótese) [15][20].

### Jornada: Lia do leitor de tela e abrir uma conta sozinha

| Passo | Descrição |
|---|---|
| Ponto de partida | Um contratante pede que ela receba numa conta no próprio nome (hipótese) |
| 1 | Baixa o app do banco e confere se o leitor de tela lê os botões [1] |
| 2 | Preenche os dados pelo leitor de tela (hipótese) |
| 3 | Fotografa o documento sem saber se ficou enquadrado (hipótese) |
| 4 | Chega à selfie, que pede "centralize o rosto", sem guia de voz [1] |
| 5 | Tenta várias vezes e recebe "vá até uma agência" [1] |
| 6 | Vai à agência com um acompanhante (hipótese) |
| Objetivo atingido | Tem a conta, mas não fez sozinha |

**Variações**

- **Principal (a de cima):** final só em parte feliz. O documento e o rosto dela ficam com o banco, e na agência ela entrega o celular desbloqueado a quem a atende [1]. O banco perde a cliente no canal digital e paga o atendimento no balcão (hipótese).
- **Pessimista, priorizada:** pede a alguém que enquadre o rosto por ela, e um terceiro participa da etapa de segurança [1].
- **Otimista:** o app guia a captura por voz e ela termina sozinha (hipótese).

### Jornada: Dona Cida do pré-pago e confirmar o cadastro que pediram, sem cair em golpe

| Passo | Descrição |
|---|---|
| Ponto de partida | Recebe um aviso de que precisa confirmar os dados pelo aplicativo [21] |
| 1 | Não sabe se o aviso é do banco ou é golpe, e não clica [1][21] |
| 2 | Liga para a neta e espera ela ter tempo de ir até a casa dela [1] |
| 3 | Vê a neta recuperar a senha e digitar tudo por ela [1][21] |
| 4 | Segura o celular para a selfie, a mão treme, e repete (hipótese) [1] |
| 5 | Pergunta o que foi enviado e ouve "já foi, vó" (hipótese) |
| Objetivo atingido | O cadastro está confirmado, mas por outra pessoa, que agora conhece a senha |

**Variações**

- **Principal (a de cima):** final só em parte feliz. Ela não sabe o que autorizou nem quem recebeu o rosto dela [1].
- **Pessimista, priorizada:** o rosto não é reconhecido (hipótese), e ela agenda atendimento pelo 135 ou procura um Balcão Gov.br [21].
- **Excepcional:** o aviso era golpe, e ela clicou antes de falar com a neta [1]. O INSS diz que não faz contato por WhatsApp [21].

### Jornada excepcional priorizada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular

| Passo | Descrição |
|---|---|
| Ponto de partida | Tem o celular roubado no ônibus, como cerca de 917 mil pessoas em 2024 [1] |
| 1 | Pede um celular emprestado e entra no gov.br para emitir o alerta no Celular Seguro [16] |
| 2 | Bloqueia a linha com a operadora e registra o boletim de ocorrência online [16] |
| 3 | Troca as senhas das contas ligadas ao aparelho [16] |
| 4 | Compra outro celular e reinstala os apps (hipótese) |
| 5 | Refaz a validação com selfie em cada banco, um por um (hipótese) |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal (a de cima):** tudo o que o ladrão faz até o passo 1 vale como se fosse ela (hipótese). No passo 5, o rosto dela vai de novo a cada banco (hipótese).
- **Pessimista:** não consegue entrar no gov.br sem o celular roubado e depende de uma pessoa de confiança cadastrada antes [16].
- **Excepcional:** o código de confirmação do gov.br ou do banco chega no próprio celular roubado, e ela vai à agência (hipótese).
- **Excepcional:** o golpista pede um chip novo à operadora em nome dela e recebe os códigos de redefinição de senha [19].
- **Excepcional:** quem roubou liga o aparelho num Wi-Fi e ainda tenta abrir apps [16].

### Anotações para a discussão

- **Onde o valor aparece:** para Edvaldo, Lia, Dona Cida e Bia, na foto do documento e na selfie. Para a Gerente e a Paula, no custo e no prazo de integrar e de provar que cumprem a norma.
- **Quem precisa aderir:** nenhuma jornada de titular acontece com a carteira se o banco ou a plataforma não integrarem antes. As jornadas dos verificadores destravam as outras.
- **Prazo regulatório:** adaptação até 17 de março de 2027, fiscalização a partir de 18 de março [15]. A matéria não diz se o guia é a versão final, e trato o texto como incerteza.
- **Sinal de idade da loja:** é concorrente e dependência ao mesmo tempo. A API do Google é beta e só é obrigatória no Brasil em janeiro de 2027 [20]. Não se sabe o que o sinal leva nem quem passa a ver quais apps pediram a idade [15]. A carteira vende para o risco alto e para quem o sinal não alcança (hipótese de negócio).
- **Recuperação no MVP:** precisa existir, refazer o vínculo e revogar a credencial antiga, mas não precisa ser fácil [2]. Fica a pergunta para a arquitetura: quem pode pedir a revogação pela Bia no intervalo do roubo?
- **Quem confirmou?** Edvaldo, Lia e Dona Cida chegam ao objetivo com outra pessoa no controle [1]. Pergunta que o banco também precisa responder.
- **Referência:** bancos do Butão já abrem conta sem agência com a carteira nacional [10]. É onde o valor aparece, e não o hoje do Edvaldo.
- **Falta de dado:** não há fonte pública recente com o abandono por etapa na abertura de conta pelo app no Brasil. O dado que existe é de 2019, em cadastro simulado [18].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Personas (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Dores e comportamentos; medo de golpe e neta que conhece o PIN; 917 mil celulares roubados em 2024 | Pontos 4 e 5, todas as jornadas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Primeiros casos, objetivos e medidas, critério de lançamento, recuperação em 3 de 9 e por novo vínculo, significado de "válido" | Elogios, inegociável 1, pontos 5 a 7, priorização, anotações |
| 3 | [Folha PE (Agência Brasil), 8 de 10 serviços não checam idade na criação de conta](https://www.folhape.com.br/economia/de-cada-10-servicos-digitais-8-nao-checam-idade-na-criacao-de-conta/474743/) | 2026 | Pesquisa nova | Aferição ao liberar recursos; documento e selfie; 11 de 25 terceirizam; apostas no cadastro | Bia, Paula |
| 4 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova | Selfie, cartão ou documento; estimativa pelo uso | Bia, Paula |
| 5 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova | ANPD pede cautela com a biometria facial; risco a quem não tem documento | Paula |
| 6 | [Didit, guia de prova de conceito de KYC](https://didit.me/pt-BR/blog/optimizing-kyc-proof-of-concept/) | 2026 | Pesquisa nova | Prova de conceito com fatia dos cadastros, contra o fluxo atual. Texto de fornecedor | Gerente |
| 7 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 3 | Foto sobreposta; desbancarizados são o alvo | Edvaldo, Gerente |
| 8 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | Custo de integração recai sobre quem verifica. Texto de fornecedor | Crítica ao Caio, inegociável 1, ponto 6, Gerente |
| 9 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade e responde por ela | Gerente |
| 10 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Três bancos do Butão abrem conta sem agência | Gerente, Anotações |
| 11 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 3 | Autodeclaração não basta | Bia, Paula |
| 13 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 3 | Deepfake contra a validação facial | Gerente |
| 14 | [Gov. Luxemburgo, piloto POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta com carteira testada em 13 países | Gerente |
| 15 | [Mobile Time, ANPD divulga guia de aferição de idade](https://mobiletime.com.br/noticias/09/12/2026/anpd-guia-afericao-idade-2) | 2026 | Pesquisa nova (conferida de novo nesta rodada) | Adaptação até 17/03/2027 e fiscalização a partir de 18/03; níveis de risco; loja e sistema compartilham sinal de idade, sem dizer o que ele leva; inferência por consumo e preferências online. Não diz se é versão final | Elogio à Helena, resposta às críticas, inegociável 2, pontos 1 e 3, Bia, Paula, Anotações |
| 16 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova (fonte da Helena, conferida) | Celular Seguro pelo gov.br, operadora, boletim, senhas, pessoa de confiança; com Wi-Fi o ladrão ainda tenta abrir apps | Roubo |
| 17 | [Ofcom, Report on the use of age assurance](https://assets.publishing.service.gov.uk/media/6a5770ae6d6d5c7e2845c9d0/Web-_accessible_Report_on_the_use_of_age_assurance_1.pdf) | 2026 | Pesquisa nova (fonte do Caio, conferida) | 76% não queriam compartilhar dados e 71% desconfiavam do terceiro | Ponto 2, Bia, Paula |
| 18 | [Baguete, usuário acha cadastro de bancos digitais ruim](https://www.baguete.com.br/public/noticias/usuario-acha-cadastro-de-bancos-digitais-ruim) | 2019 | Pesquisa nova (fonte do Caio, conferida) | 22,4% desistiram em cadastro simulado, e o real pode ser o dobro | Edvaldo, Anotações |
| 19 | [Serasa Experian, golpe do SIM swap](https://www.serasaexperian.com.br/conteudos/golpe-sim-swap/) | 2024 | Pesquisa nova (fonte do Rafael, conferida) | O golpista pede chip novo em nome da vítima e tenta receber códigos de redefinição de senha | Roubo |
| 20 | [Android Developers, Play Age Signals API](https://developer.android.com/google/play/age-signals/use-age-signals-api?hl=pt) e [proteções regionais](https://developer.android.com/distribute/age-appropriate-experiences/regional-protections) | 2026 | Pesquisa nova (fonte do Rafael, conferida nesta rodada) | API em beta, Android 6 ou superior; obrigatória no Brasil a partir de janeiro de 2027; responde se o usuário escolher compartilhar a faixa de idade. Não diz que a idade pode ser só declarada | Elogio e crítica ao Rafael, crítica à Helena, resposta às críticas, ponto 1, Paula, Anotações |
| 21 | [Folha PE (Agência O Globo), idosos enfrentam barreiras digitais para acessar serviços do INSS](https://www.folhape.com.br/noticias/idosos-enfrentam-barreiras-digitais-para-acessar-servicos-do-inss/414927/) | 2025 | Pesquisa nova (fonte do Caio, conferida nesta rodada) | Aviso só pelo app; fraude e receio de clicar; INSS não contata por WhatsApp; ajuda da filha e do genro; agendamento pelo 135; Balcão Gov.br. Não fala de falha do rosto | Críticas aos três, ponto 4, Dona Cida |

A fonte 12 da rodada anterior (TIC Domicílios) saiu, porque nada nesta versão a usa.
