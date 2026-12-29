# Atividade 4: Jornadas dos usuários, crítica da rodada 2 (Rafael Takahashi, Desenvolvedor Mobile)

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- Atualizou o prazo da Paula com o guia da ANPD de dezembro de 2026: adaptação até 17 de março de 2027 e fiscalização depois [23]. Conferi, e a matéria diz isso. Eu também usava o calendário superado.
- O passo "confere se a loja de apps e o sistema do celular já mandam um sinal de idade" é uma dependência de plataforma real, que muda o que a Paula precisa integrar [23][24].
- Incluiu a Lia e o roubo, e a Gerente ganhou o passo sobre o que o "aprovado" conferiu. A jornada da Gerente agora mostra onde a prova precisa ser explicada.

**Críticas**

- A otimista da Paula ("o sinal da loja basta para o risco menor") supõe mais do que o sinal entrega hoje. A API do Google está em beta, só é obrigatória no Brasil a partir de janeiro de 2027, e a idade pode ser só declarada pelo usuário, sem confirmação [24].
- A jornada do roubo não tem a variação do golpe do chip, em que o golpista pede um chip novo e recebe os códigos de redefinição [14]. É o caminho que o atacante usa, e não o ladrão de rua.
- A otimista do Edvaldo ainda usa os bancos do Butão, que abrem conta com a carteira nacional. É o tipo do nosso produto, e não como ele faz hoje, como a Helena já apontou.

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- A principal do Edvaldo tem a recusa sem explicação e o dia de espera. É onde o aparelho barato trava, e é o que eu defendo [25].
- No roubo, "tudo o que o ladrão faz até o passo 2 vale como se fosse ela" resume o intervalo que a revogação precisa fechar [15].
- Na Bia, a reutilização de idade entre plataformas ficou como excepcional, com o risco de cruzamento. A otimista é tema de UX, e a estimativa pela navegação exige observar a pessoa no app; por isso troco a minha otimista pela dele [19].

**Críticas**

- Na Dona Cida, a fonte [4] dele continua a sustentar a "mensagem no WhatsApp" e o "medo de golpe". Conferi de novo: a matéria do INSS fala de aviso pelo app, senha gov.br, ajuda da família e agendamento pelo 135, e não de golpe [18]. O medo de golpe vem das personas [2].
- O roubo não tem o golpe do chip [14], pelo mesmo motivo da crítica à Marina.
- Na Bia (idade), o passo "fotografa o documento" pula a escolha entre os métodos oferecidos [19]. É ali que a plataforma decide quem recebe o rosto.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- As anotações de "para onde vão o rosto e o documento" em cada jornada mostram o dado que o atacante e o fornecedor acumulam. Adoto a ideia na minha versão.
- No roubo, a variação do código de confirmação que chega no celular roubado e a pergunta de quem revoga a credencial são as entradas certas para o modelo de ameaças.
- Na Gerente, a anotação de que o banco guarda documento e selfie como evidência mostra o que a prova assinada precisa substituir [20].

**Críticas**

- No Edvaldo, o passo 5 continua juntando documento e selfie, sem falha, e a principal passa de primeira. Esconde onde a câmera ruim e a prova de vida derrubam o fluxo [5][13].
- A Paula ainda usa o calendário de sanções em novembro e fiscalização em janeiro de 2027, superado pelo guia de dezembro [23].
- A Lia não tem o passo de fotografar o documento nem a otimista com orientação por som [17]. Sem a otimista, não se vê que a captura acessível já existe.

## Resposta às críticas recebidas

- **Aceito (Caio):** a fonte [14] antiga sobre selfie de pessoas cegas sai. O preprint [13] sustenta o mesmo passo.
- **Aceito (Helena):** a jornada do Edvaldo passa a dizer para onde vão o rosto e o documento. É a superfície de ataque, e é da minha área.
- **Aceito (efeito da crítica do Caio à Marina):** eu também usava o resumo do TIC Domicílios para "terminam no balcão". Não confirmei que ele fala de conta em banco, e a frase vira hipótese [3].
- **Já resolvido na rodada 1:** verificadores (Marina, Caio e Helena), métodos da Bia (Marina e Helena) e jornada própria da Dona Cida (Marina e Caio).

## Defesa e negociação

### Inegociáveis

Os três permanecem. Nenhum argumento novo os derrubou; o 1 e o 2 já têm o apoio de todos.

1. **O que é:** a jornada de roubo ou troca de aparelho fica entre as priorizadas, como excepcional.
    - **Por que:** a chave presa ao hardware nunca é copiada, e perder o aparelho obriga a refazer o vínculo [1]. O atacante entra pela recuperação, pelo chip trocado [14] e pelo intervalo até o bloqueio [15].
    - **Importância para o produto:** fora do mapa, a recuperação é desenhada às pressas depois do lançamento e vira o caminho mais fraco (opinião da minha área).
2. **O que é:** as jornadas priorizadas incluem Edvaldo (celular de entrada) e Lia (leitor de tela), com a captura do documento e a do rosto como passos separados, cada um com a sua falha.
    - **Por que:** o documento falha pela luz e pelo corte [5]; a selfie, pela câmera e pela prova de vida, que barra mais quem é cego quando fica mais rígida [13]. A equipe decidiu testar a proteção contra vídeo injetado com esse público [1].
    - **Importância para o produto:** o vínculo inicial da carteira herda as mesmas dependências. Sem esses passos, testamos só no celular de ponta.
3. **O que é:** as variações do caminho alternativo ficam registradas: o terceiro que conhece o PIN, a conta aberta por fraude, o golpe do chip e o código que chega no celular roubado.
    - **Por que:** o atacante procura o fallback, e não o fluxo principal [14]. A atividade 3 já levou o terceiro que conhece o PIN à modelagem de ameaças [2].
    - **Importância para o produto:** são as entradas do modelo de ameaças do app. Se saem da jornada, saem do teste.

### Pontos em disputa

**1. Roubo do celular: nível e variações**

- **Ponto:** onde a jornada entra na ordem e quais variações ela tem.
- **Minha resposta:** excepcional priorizada, com o golpe do chip e o código no celular roubado.
- **Por que coloquei:** o golpe do chip é como o atacante recebe os códigos de redefinição, inclusive de bancos [14]; o código no aparelho roubado trava a própria dona.
- **Importância para o produto:** define se a recuperação pode confiar em SMS. Se puder, o golpe do chip pula a biometria.
- **Resposta dos demais:** todos incluem a jornada. Marina a põe por último, como excepcional; Helena, entre as priorizadas. Só a minha tem o golpe do chip; Helena e Caio têm o código no celular roubado.
- **Minha posição:** cedo na ordem (última, como quer a Marina). Não cedo nas duas variações (inegociável 3).
- **Proposta que eu assinaria:** a jornada da Helena, por último e marcada como excepcional priorizada, com as variações do golpe do chip e do código no celular roubado.

**2. Captura em dois passos no Edvaldo**

- **Ponto:** documento e selfie em um passo sem falha, ou em dois passos, cada um com a sua falha.
- **Minha resposta:** dois passos, com a recusa na principal.
- **Por que coloquei:** falham por motivos diferentes [5][13], e num cadastro simulado 22,4% desistiram, com o real podendo ser o dobro [25].
- **Importância para o produto:** mostra onde o aparelho barato trava e onde o vínculo vai travar.
- **Resposta dos demais:** Marina e Caio separam e põem a recusa na principal. Helena junta e deixa a falha na pessimista.
- **Minha posição:** não cedo (inegociável 2). Coincide com o inegociável 3 do Caio.
- **Proposta que eu assinaria:** a forma do Caio e da Marina, com a anotação da Helena sobre para onde vão o documento e o rosto a cada tentativa.

**3. Objetivo do Edvaldo**

- **Ponto:** "abrir uma conta" ou "receber o pagamento dos bicos na própria conta".
- **Minha resposta:** abrir uma conta.
- **Por que coloquei:** é o passo em que ele quebra.
- **Importância para o produto:** pouca: a abertura continua na jornada.
- **Resposta dos demais:** Marina e Caio: receber o pagamento. Helena: abrir a conta.
- **Minha posição:** cedo. É o objetivo dele, e não do banco.
- **Proposta que eu assinaria:** o objetivo da Marina.

**4. Gerente: passo sobre o que o "aprovado" conferiu**

- **Ponto:** a pergunta fica como variação ou como passo.
- **Minha resposta:** variação excepcional.
- **Por que coloquei:** queria a jornada curta.
- **Importância para o produto:** é o inegociável 3 da Helena e evita vender ao banco o que a prova não garante [1].
- **Resposta dos demais:** Marina, Caio e Helena a põem como passo.
- **Minha posição:** cedo.
- **Proposta que eu assinaria:** a jornada da Marina, com o passo e a variação de auditoria da Helena.

**5. Bia (idade): método e otimista**

- **Ponto:** qual método ela usa e o que é a variação otimista.
- **Minha resposta:** vê as opções e escolhe; otimista é a estimativa pela navegação [19].
- **Por que coloquei:** é o que a fonte mostra.
- **Importância para o produto:** a estimativa pela navegação exige observar o que ela faz no app, e a ANPD veda rastrear o usuário [1]. Não serve de modelo para a carteira.
- **Resposta dos demais:** Marina: selfie (hipótese), otimista pela estimativa. Caio: documento, otimista é não repetir a prova. Helena: opções e documento, otimista pela estimativa.
- **Minha posição:** cedo. Método e otimista são tema de UX, e a estimativa pela navegação exige observar o que a pessoa faz no app [19].
- **Proposta que eu assinaria:** vê as opções [19] e escolhe o documento, o mais usado [8]; otimista do Caio; estimativa pela navegação como excepcional, com o risco de rastreio.

**6. Paula: prazo e sinal da loja de apps**

- **Ponto:** qual calendário vale e quanto o sinal de idade da loja resolve.
- **Minha resposta:** calendário de março de 2026; sem o sinal da loja.
- **Por que coloquei:** era a fonte que eu tinha [16].
- **Importância para o produto:** o sinal da loja é uma dependência de plataforma: a API é beta, só é obrigatória no Brasil a partir de janeiro de 2027, e a idade pode ser só declarada [24]. Pergunta à PO: se o sinal bastar no risco menor, onde a prova da carteira ainda é necessária?
- **Resposta dos demais:** Marina: prazo até 17 de março de 2027 e sinal da loja, com otimista "basta para o risco menor" [23]. Helena: calendário antigo. Caio: não escreve a Paula.
- **Minha posição:** cedo no prazo (área da PO, fonte conferida [23]). Cedo em parte no sinal: entra como passo, mas a otimista vira incerteza técnica.
- **Proposta que eu assinaria:** a jornada da Marina, com uma variação: o sinal da loja é beta, obrigatório no Brasil a partir de janeiro de 2027 e pode ser só declarado, então não serve ao risco alto [24].

**7. Dona Cida**

- **Ponto:** jornada própria ou variação.
- **Minha resposta:** jornada própria, no formato do Caio.
- **Por que coloquei:** o terceiro que confirma pelo titular é o ataque do meu inegociável 3.
- **Importância para o produto:** mostra que a chave do aparelho assina pelo titular mesmo quando é outra pessoa que confirma.
- **Resposta dos demais:** Caio: própria. Marina: própria, escrita pelo Caio. Helena: variação, salvo decisão de UX e PO.
- **Minha posição:** acordo com Caio e Marina. A decisão é de UX e PO, como a Helena diz.
- **Proposta que eu assinaria:** a jornada do Caio, com as fontes corrigidas: medo de golpe das personas [2], ajuda da família e 135 da matéria do INSS [18].

### Pontos de acordo

- Todas as jornadas descrevem como a pessoa faz hoje, sem a carteira.
- Entram Edvaldo, Bia (idade), Gerente, Paula, Lia e o roubo do celular nas quatro versões.
- O objetivo da Gerente é reduzir a fraude sem perder conversão.
- Na Lia e na Dona Cida, o objetivo atingido diz que outra pessoa participou.
- Conta aberta por fraude no nome do Edvaldo e terceiro que conhece a senha são variações.
- Reuso de idade entre plataformas é excepcional, com o risco de cruzamento.

## Posição e convergência

- **Cedo:** objetivo do Edvaldo (Marina), passo do "aprovado" na Gerente, método e otimista da Bia (Caio), prazo da Paula (Marina), ordem do roubo (por último).
- **Cedo em parte:** o sinal da loja entra na Paula como passo, com o limite técnico da API [24]; o efeito disso no produto fica como pergunta à PO.
- **Não cedo:** captura em dois passos com recusa na principal (inegociável 2) e as variações do golpe do chip e do código no celular roubado (inegociável 3).
- **Mudou:** novo objetivo do Edvaldo; anotação de para onde vão rosto e documento; Gerente com o passo do "aprovado"; Paula com o novo prazo e o sinal da loja; Bia com a escolha do método e a otimista do Caio; fontes antigas ou não confirmadas viram hipótese.

## Versão remontada

Ordem: os dois primeiros casos de uso, abertura de conta e prova de idade, com o titular e o verificador [1]; depois Dona Cida e Lia, que testam o critério de lançamento; por último, o roubo do celular, como excepcional priorizada. Todas descrevem como a pessoa faz **hoje**, sem a carteira.

### Jornada: Edvaldo do bico e receber o pagamento dos bicos por Pix na própria conta

| Passo | Descrição |
|---|---|
| Ponto de partida | Termina um conserto, e o cliente pergunta qual é a chave Pix dele [2] |
| 1 | Passa a chave de um parente, porque não tem conta própria (hipótese) [2] |
| 2 | À noite, no Wi-Fi de casa, procura um banco que "abre conta na hora" [2][3] |
| 3 | Apaga fotos e apps para conseguir baixar o app do banco (hipótese) [2] |
| 4 | Preenche CPF, nome e endereço e aceita os termos sem ler [2] |
| 5 | Fotografa o documento, que volta reprovado por estar escuro ou cortado, e repete [5] |
| 6 | Tira a selfie, que o banco compara com o documento, e recebe outro pedido sem explicação [4][25] |
| 7 | Espera a análise do cadastro (hipótese) |
| 8 | Recebe a conta aprovada e cria a chave Pix |
| Objetivo atingido | Recebe o próximo bico na própria conta |

**Variações**

- **Principal:** a de cima, com recusas e espera. Num cadastro simulado em dez bancos digitais, 22,4% desistiram, e o real pode ser o dobro [25].
- **Pessimista:** a selfie reprova de novo, e ele desiste: vai à agência ou segue com a chave do parente (hipótese).
- **Excepcional:** o cadastro é negado porque já há uma conta aberta no nome dele por fraude de documento [6]. Vai à agência e registra ocorrência (hipótese).
- **Excepcional:** o pacote de dados acaba no envio da selfie, fora do Wi-Fi, e ele recomeça do zero (hipótese) [3].
- **Excepcional:** quem mora com ele faz o cadastro no celular dele e passa a saber o PIN (hipótese) [2].

### Jornada: Bia do Pix e provar que tem mais de 18 anos numa plataforma

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus, tenta usar o chat de um app de jogos, que passou a pedir prova de idade [7][19] |
| 1 | Vê as opções: selfie, documento com foto ou cartão de crédito [19] |
| 2 | Escolhe o documento com foto, o método mais oferecido [8] |
| 3 | Envia o documento e, quando pedem, a selfie junto [8] |
| 4 | Aceita os termos do fornecedor que faz a checagem, sem ler [2][8] |
| 5 | Espera o resultado (hipótese) |
| Objetivo atingido | Usa o chat liberado |

**Variações**

- **Otimista:** a plataforma guarda o resultado, e ela não repete a prova naquele serviço (hipótese).
- **Pessimista:** a checagem reprova ou demora, e ela entra pela conta de um amigo ou troca de plataforma (hipótese).
- **Excepcional:** ela para no passo 3 ao pensar "quantas empresas já têm a foto do meu rosto?" e desiste [2].
- **Excepcional:** o fornecedor reaproveita a idade confirmada em outra plataforma parceira [19]. É cômodo, mas ele passa a saber onde ela se verificou.
- **Excepcional:** a plataforma estima a idade pela navegação, e ela não envia nada [19]. Para isso, a plataforma observa o que ela faz no app.

### Jornada: Gerente do funil e reduzir a fraude cadastral sem perder conversão

| Passo | Descrição |
|---|---|
| Ponto de partida | Na reunião semanal, vê subir no painel a fraude com foto sobreposta e deepfake [6][22] |
| 1 | Pede à prevenção à fraude os casos que passaram pelo fornecedor atual (hipótese) |
| 2 | Pergunta o que o "aprovado" do fornecedor conferiu de fato nesses casos (hipótese) |
| 3 | Pergunta ao jurídico se um novo método cumpre a Res. CMN 4.753 [20] |
| 4 | Pede ao time técnico a estimativa de integrar mais um fornecedor, que pesa no custo [21] |
| 5 | Roda uma prova de conceito com parte dos cadastros, contra o fluxo atual (hipótese) |
| 6 | Leva conversão e fraude ao comitê com o jurídico e o compliance (hipótese) |
| Objetivo atingido | Aprova a mudança e vê a fraude cair sem queda da conversão |

**Variações**

- **Pessimista:** o custo de integração não fecha ou o jurídico não tem certeza da norma, e ela aperta as regras do fornecedor atual, o que derruba a conversão (hipótese) [20][21].
- **Excepcional:** um deepfake passa pelo fornecedor atual, e a prova de conceito vira urgência [22].
- **Excepcional:** o regulador pede ao banco o que ele conferiu e guardou de uma conta fraudulenta (hipótese) [20].

### Jornada: Paula da plataforma e cumprir o ECA Digital sem perder usuários

| Passo | Descrição |
|---|---|
| Ponto de partida | O jurídico avisa que a ANPD divulgou o guia de aferição de idade e que a autodeclaração não basta [7][23] |
| 1 | Anota o prazo: adaptação até 17 de março de 2027, com fiscalização a partir do dia seguinte [23] |
| 2 | Classifica os recursos da plataforma pelos três níveis de risco do guia [23] |
| 3 | Confere se a loja de apps e o sistema do celular já mandam um sinal de idade [23][24] |
| 4 | Compara documento, selfie, cartão e estimativa pela navegação para os recursos de risco alto [19] |
| 5 | Contrata um fornecedor pronto, como 11 de 25 serviços já fazem [8] |
| 6 | Libera a checagem e acompanha abandono e reclamações (hipótese) |
| Objetivo atingido | Mostra ao jurídico que cumpre a lei sem perda relevante de usuários |

**Variações**

- **Principal:** cumpre com documento e selfie, mas o dado sensível fica com ela ou com o fornecedor (hipótese) [16].
- **Pessimista:** o sinal da loja não chega para parte dos usuários ou é só declarado, e ela precisa aferir de novo quem já entrou [24].
- **Excepcional:** quem não tem documento, como refugiados, fica de fora se o método for só documento, e ela mantém um segundo método [16].

### Jornada: Dona Cida do pré-pago e confirmar um cadastro que pediram, sem cair em golpe

| Passo | Descrição |
|---|---|
| Ponto de partida | Recebe um aviso de que precisa confirmar dados pelo aplicativo [18] |
| 1 | Não sabe se o aviso é verdadeiro ou golpe e não clica [2] |
| 2 | Liga para a neta e espera ela ter tempo de ir até a casa dela [2][18] |
| 3 | Dita o CPF enquanto a neta recupera a senha gov.br e digita tudo [18] |
| 4 | Segura o celular para a selfie, a mão treme, e repete (hipótese) [2] |
| 5 | Pergunta o que foi enviado e ouve "já foi, vó" (hipótese) |
| Objetivo atingido | O cadastro está confirmado, mas pela neta, que agora conhece a senha e o PIN |

**Variações**

- **Pessimista:** o rosto não é reconhecido, e ela precisa agendar atendimento presencial pelo 135 [18].
- **Excepcional:** o aviso era golpe, e ela clicou antes de falar com a neta [2].
- **Otimista:** recebe apoio presencial uma vez e depois faz sozinha [2].

### Jornada: Lia do leitor de tela e abrir uma conta sozinha

| Passo | Descrição |
|---|---|
| Ponto de partida | Um contratante pede que ela receba numa conta no próprio nome (hipótese) [2] |
| 1 | Baixa o app e confere com o leitor de tela se os botões têm nome [2] |
| 2 | Preenche os dados pelo leitor de tela |
| 3 | Fotografa o documento sem saber se ficou enquadrado (hipótese) |
| 4 | Tenta a selfie com prova de vida, que pede "centralize o rosto" sem guia de voz [2][13] |
| 5 | Falha algumas vezes, e o app manda ir à agência [2] |
| 6 | Vai à agência com um acompanhante e confirma a identidade no balcão (hipótese) |
| Objetivo atingido | Tem a conta aberta, mas não fez sozinha |

**Variações**

- **Principal:** a de cima, com final só em parte feliz.
- **Pessimista:** as falhas seguidas fazem o app tratar o cadastro como suspeito e travá-lo; verificação mais rígida contra fraude piora a barreira para quem é cego [13].
- **Excepcional:** pede a alguém que enquadre o rosto por ela, ou entrega o celular desbloqueado a um estranho na agência, e um terceiro participa da etapa de segurança [2].
- **Otimista:** o app orienta por som a posição e a distância do rosto, e ela termina sozinha [17].

### Jornada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular (excepcional priorizada)

| Passo | Descrição |
|---|---|
| Ponto de partida | Levam o celular dela no ônibus, um dos cerca de 917 mil roubados ou furtados em 2024 [9] |
| 1 | Pede um celular emprestado e liga à operadora para bloquear a linha [10] |
| 2 | Entra no gov.br em outro aparelho e emite o alerta no Celular Seguro, que congela os apps financeiros [11][15] |
| 3 | Bloqueia o aparelho pela conta Google ou Apple, que só trava quando ele volta à internet [15] |
| 4 | Registra o boletim de ocorrência online [11] |
| 5 | Compra outro celular e pega um chip novo na operadora (hipótese) |
| 6 | Reinstala os apps e, em cada banco, valida o aparelho novo com uma selfie [4] |
| 7 | Troca as senhas, porque o bloqueio do IMEI não apaga os dados do aparelho roubado [12] |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal:** a de cima; cada banco e cada serviço é um passo 6 separado (hipótese).
- **Pessimista:** o ladrão viu o padrão de desbloqueio e usa os apps antes do passo 2 (hipótese) [2].
- **Excepcional:** o golpista pede um chip novo na operadora em nome dela e recebe os códigos de redefinição de senha [14].
- **Excepcional:** o código de confirmação do gov.br ou do banco chega no próprio celular roubado, e ela vai à agência (hipótese).
- **Otimista:** uma pessoa de confiança já cadastrada no Celular Seguro emite o alerta na hora [11][15].

### Notas para a discussão

- **Para onde vão o rosto e o documento:** Edvaldo os entrega a cada banco em que tenta, e a cada tentativa; Bia, ao fornecedor que atende várias plataformas [8]; na recuperação, a selfie vai de novo a cada banco. Cada cópia é um alvo a mais.
- **Pontos de falha (visão técnica):** câmera ruim e falta de espaço (Edvaldo); prova de vida que barra quem é cego (Lia) [13]; terceiro que conhece o PIN (Edvaldo e Dona Cida); recuperação pelo chip ou pelo aparelho perdido (roubo) [14].
- **Dependência de plataforma:** além dos limites do ponto 6, a API do Google roda do Android 6 em diante [24]. Do lado da Apple, não conferi a documentação.
- **Pergunta para a arquitetura:** no roubo, como a credencial antiga é revogada antes do novo vínculo, e quem pode pedir isso pela titular?
- **Teste proposto:** passar as jornadas de Edvaldo e Lia, como são hoje, em cinco aparelhos de entrada e com cinco usuários de leitor de tela, para medir onde a captura falha antes de desenhar o vínculo [1].
- **Fora desta versão:** Sandra da AR, persona de apoio [2].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Primeiros casos de uso; chave nunca copiada e recuperação por novo vínculo; teste com leitor de tela; ANPD veda o rastreio | Inegociáveis, pontos 4 e 5, versão remontada |
| 2 | Personas, atividade 3 (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Comportamentos, dores e hipóteses; terceiro que conhece o PIN; medo de golpe | Crítica ao Caio, inegociável 3, todas as jornadas |
| 3 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Classes DE só pelo celular e no pré-pago. Não confirmei que fale de ida à agência para abrir conta | Resposta às críticas, Edvaldo |
| 4 | [Finsiders Brasil, reconhecimento facial no onboarding](https://finsidersbrasil.com.br/?p=153039) | s.d. | Pesquisa nova (rodada 1) | Selfie comparada à foto do documento ou ao cadastro | Edvaldo, roubo |
| 5 | [Genial Investimentos, abrir conta digital online](https://www.genialinvestimentos.com.br/artigos/abrir-conta-digital-online/) | s.d. | Pesquisa nova (rodada 1) | Documento escuro ou cortado entre as principais causas de reprovação. Texto de instituição financeira | Crítica à Helena, inegociável 2, ponto 2, Edvaldo |
| 6 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 3 | Foto sobreposta; desbancarizados são o alvo | Edvaldo, Gerente |
| 7 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 3 | Fim da autodeclaração de idade | Bia (idade), Paula |
| 8 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Atividade 3 | Documento com foto é o mais usado; 11 de 25 terceirizam | Ponto 5, Bia (idade), Paula, notas |
| 9 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Atividade 3 | Cerca de 917 mil celulares roubados ou furtados em 2024 | Roubo |
| 10 | [Correio Braziliense, o que fazer com celular roubado](https://www.correiobraziliense.com.br/aqui/?p=28228) | s.d. | Pesquisa nova (rodada 1) | Bloquear a linha com a operadora | Roubo |
| 11 | [Olhar Digital, Celular Seguro](https://olhardigital.com.br/2024/11/08/dicas-e-tutoriais/celular-seguro-como-bloquear-imei-de-celular-roubado-pelo-app/) e [Canaltech, Celular Seguro](https://canaltech.com.br/smartphone/celular-seguro-como-bloquear-celular-com-app-do-governo/) | 2024 | Pesquisa nova (rodada 1) | Alerta pela conta gov.br; pessoa de confiança; boletim online | Roubo |
| 12 | [Serasa, como bloquear o celular roubado](https://www.serasa.com.br/premium/blog/aprenda-como-bloquear-o-celular-roubado/) | s.d. | Pesquisa nova (rodada 1) | O bloqueio do IMEI não apaga os dados; trocar senhas | Roubo |
| 13 | [arXiv 2604.28166, verificação de identidade por pessoas cegas e com baixa visão](https://arxiv.org/html/2604.28166) | 2026 | Pesquisa nova (rodada 1) | Selfie e prova de vida criam barreiras, e a verificação mais rígida as aprofunda. Preprint, sem revisão | Crítica à Helena, inegociável 2, ponto 2, Lia, notas |
| 14 | [Serasa Experian, golpe do SIM swap](https://www.serasaexperian.com.br/conteudos/golpe-sim-swap/) | 2024 | Pesquisa nova (rodada 1) | O golpista pede chip novo em nome da vítima e recebe os códigos de redefinição, inclusive de bancos | Críticas à Marina e ao Caio, inegociáveis 1 e 3, ponto 1, roubo, notas |
| 15 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova (fonte da Helena, conferida na rodada 1) | Bloqueio do Android ao reconectar; Celular Seguro congela apps financeiros; pessoa de confiança | Elogio ao Caio, inegociável 1, roubo |
| 16 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova (fonte da Marina, conferida na rodada 1) | Calendário de março de 2026, superado; cautela com biometria facial; risco a quem não tem documento | Ponto 6, Paula |
| 17 | [Baguete, Bradesco Saúde adapta biometria facial para cegos](https://www.baguete.com.br/noticias/bradesco-saude-adapta-biometria-facial-para-cegos) | 2025 | Pesquisa nova (fonte do Caio, conferida na rodada 1) | Orientação sonora de posição e distância do rosto; sem dado de resultado | Crítica à Helena, Lia |
| 18 | [Folha PE, idosos enfrentam barreiras digitais para acessar serviços do INSS](https://www.folhape.com.br/noticias/idosos-enfrentam-barreiras-digitais-para-acessar-servicos-do-inss/414927/) | 2025 | Pesquisa nova (fonte do Caio, conferida na rodada 1) | Aviso só pelo app; senha gov.br; ajuda da família; agendamento pelo 135. Não trata de golpe | Crítica ao Caio, ponto 7, Dona Cida |
| 19 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova (fonte da Marina e da Helena, conferida na rodada 1) | Selfie, cartão ou documento; estimativa pela navegação; reuso de idade entre parceiras | Elogio e crítica ao Caio, ponto 5, Bia (idade), Paula |
| 20 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura e responde por ela | Elogio à Helena, Gerente |
| 21 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integração recai sobre quem verifica. Texto de fornecedor | Gerente |
| 22 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Gerente |
| 23 | [Mobile Time, ANPD divulga guia sobre ferramentas de aferição de idade](https://mobiletime.com.br/noticias/09/12/2026/anpd-guia-afericao-idade-2) | 2026 | Pesquisa nova (fonte da Marina, conferida) | Adaptação até 17/03/2027 e fiscalização a partir de 18/03; três níveis de risco; loja e sistema mandam sinal de idade; cita credenciais verificáveis. Não diz se o guia é final | Elogio à Marina e crítica à Helena, ponto 6, Paula |
| 24 | [Android Developers, Play Age Signals API](https://developer.android.com/google/play/age-signals/use-age-signals-api?hl=pt) e [proteções regionais](https://developer.android.com/distribute/age-appropriate-experiences/regional-protections) | 2026 | Pesquisa nova | API em beta, Android 6 ou superior; devolve faixa de idade; obrigatória no Brasil a partir de janeiro de 2027; a idade informada pode não ter sido confirmada pelo Google | Crítica à Marina, ponto 6, Paula, notas |
| 25 | [Baguete, usuário acha cadastro de bancos digitais ruim](https://www.baguete.com.br/public/noticias/usuario-acha-cadastro-de-bancos-digitais-ruim) | 2019 | Pesquisa nova (fonte do Caio, conferida) | 22,4% desistiram em cadastro simulado em dez bancos digitais, e o real pode ser o dobro. Estudo de 2019, em São Paulo, com margem de 6,7 pontos | Elogio ao Caio, ponto 2, Edvaldo |
