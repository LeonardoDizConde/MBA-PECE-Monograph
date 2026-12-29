# Atividade 4: Jornadas dos usuários, crítica da rodada 3 (Rafael Takahashi, Desenvolvedor Mobile)

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- A Gerente ganhou o passo de medir conversão, fraude e tempo na prova de conceito. A jornada agora termina numa decisão que se confere com número.
- Aceitou o roubo como excepcional priorizada, com o golpe do chip [14]. Fecha o meu inegociável 1.
- Adotou a Dona Cida do Caio e tirou o Butão do hoje do Edvaldo. As jornadas ficaram sem a solução embutida.

**Críticas**

- O roubo não tem a variação do código de confirmação que chega no próprio celular roubado. É o ponto em que a recuperação trava a própria dona, e Caio e Helena já a têm.
- A otimista da Paula ("o sinal da loja basta para o risco menor") ainda se apoia só na matéria do guia [23]. A API do Google está em beta e a idade pode ser só declarada, sem confirmação [24].

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- No roubo, a principal diz que o bloqueio do Android só pega quando o aparelho volta à internet [15]. É o intervalo exato que a revogação precisa cobrir.
- A Lia termina com "pede a uma pessoa próxima que enquadre o rosto". Mostra o terceiro dentro da etapa de segurança, que é entrada do modelo de ameaças.
- A seção de limites das fontes separa indício de retrato do Brasil. Faço o mesmo nesta rodada.

**Críticas**

- Na Dona Cida, ele diz que a matéria do INSS não fala de golpe. Reli: ela fala de fraude, do receio de clicar e diz que o INSS não contata por WhatsApp, SMS ou e-mail [18]. Eu errei o mesmo ponto na rodada anterior.
- A Gerente não tem o passo da estimativa de integração. Para o time técnico, é a dependência que decide se o banco compra [21].
- Na Bia, a estimativa pela navegação segue como otimista, enquanto Marina e Helena a passaram para excepcional, com a nota dele.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- Conferiu a matéria do INSS e corrigiu a minha leitura: filha e genro, Balcão Gov.br e nada de biometria [18]. Aceito.
- A precisão "a recuperação precisa existir, refazer o vínculo e revogar a credencial antiga, mas não precisa ser fácil" fecha a disputa com a Marina sem ferir o 3 de 9.
- A anotação de que a loja de apps vira ponto central da cadeia de confiança mostra uma dependência nova que eu só tinha visto pelo lado da API.

**Críticas**

- O golpe do chip está como hipótese, mas tem fonte: o golpista pede o chip à operadora e tenta receber códigos de redefinição de senha [14].
- A otimista da Paula ("o sinal basta para o risco moderado") não diz os limites técnicos do sinal: beta, Android 6 ou superior e idade que pode ser só declarada [24].
- Parte da crítica dela a mim (calendário da Paula e destino do rosto no Edvaldo) vale para a minha versão anterior; a da rodada 2 já trazia os dois.

## Resposta às críticas recebidas

- **Aceito (Helena):** a matéria do INSS trata de fraude, do receio de clicar e do contato que o INSS não faz [18]. A ajuda é da filha e do genro, e o 135 é canal remoto, não agendamento. A Dona Cida passa a dizer isso, e a neta vem das personas [2].
- **Aceito (Caio):** a fonte do golpe do chip diz que o golpista *tenta* receber códigos de redefinição e cita serviços bancários de modo genérico [14]. Tiro o "inclusive de bancos".
- **Aceito (Caio):** as fontes [4] e [5] não têm data, e a [5] é de instituição financeira. Ficam marcadas como indício.
- **Já resolvido na rodada 2 (Marina e Helena):** prazo da Paula pelo guia de dezembro [23], passo do "aprovado" na Gerente, TIC Domicílios como hipótese e destino do rosto no Edvaldo.

## Defesa e negociação

### Inegociáveis

Os três permanecem. Nenhum argumento novo os derrubou, e nesta rodada os três estão atendidos nas quatro versões ou em proposta assinada.

1. **O que é:** a jornada de roubo ou troca de aparelho fica entre as priorizadas, como excepcional.
    - **Por que:** a chave presa ao hardware nunca é copiada, e perder o aparelho obriga a refazer o vínculo [1]. O atacante entra pela recuperação, pelo chip trocado [14] e pelo intervalo até o bloqueio [15].
    - **Importância para o produto:** fora do mapa, a recuperação é desenhada às pressas e vira o caminho mais fraco (opinião da minha área).
2. **O que é:** as jornadas priorizadas incluem Edvaldo (celular de entrada) e Lia (leitor de tela), com a captura do documento e a do rosto como passos separados, cada um com a sua falha.
    - **Por que:** o documento falha pela luz e pelo corte [5]; a selfie, pela câmera e pela prova de vida, que barra mais quem é cego quando fica mais rígida [13].
    - **Importância para o produto:** o vínculo inicial da carteira herda as mesmas dependências. Sem esses passos, testamos só no celular de ponta.
3. **O que é:** as variações do caminho alternativo ficam registradas: o terceiro que conhece o PIN, a conta aberta por fraude, o golpe do chip e o código que chega no celular roubado.
    - **Por que:** o atacante procura o fallback, e não o fluxo principal [14]. A atividade 3 já levou o terceiro que conhece o PIN à modelagem de ameaças [2].
    - **Importância para o produto:** são as entradas do modelo de ameaças do app. Se saem da jornada, saem do teste.

### Pontos em disputa

**1. Roubo do celular: variações**

- **Ponto:** quais variações a jornada do roubo traz.
- **Minha resposta:** golpe do chip, com fonte, e código de confirmação no celular roubado.
- **Por que coloquei:** o golpe do chip tenta receber os códigos de redefinição [14]; o código no aparelho roubado trava a própria dona.
- **Importância para o produto:** define que a recuperação não pode confiar em SMS. Se confiar, o golpe do chip pula a biometria.
- **Resposta dos demais:** os quatro têm o chip (Helena como hipótese). Caio e Helena têm o código no celular roubado; Marina não.
- **Minha posição:** não cedo nas duas variações (inegociável 3). Cedo na forma: o texto pode ser o da Helena.
- **Proposta que eu assinaria:** a jornada da Helena, por último e excepcional priorizada, com o chip citando a fonte [14] e o código no celular roubado. Não fere inegociável de ninguém. **Fecho por convergência.**

**2. Paula: o sinal de idade da loja na otimista**

- **Ponto:** o que a otimista promete sobre o sinal da loja.
- **Minha resposta:** o sinal entra como passo, e a pessimista traz os limites técnicos.
- **Por que coloquei:** a API está em beta, roda do Android 6 em diante e a idade pode ser só declarada [24].
- **Importância para o produto:** se o sinal valer como prova, o risco alto fica sem aferição real.
- **Resposta dos demais:** Marina: "basta para o risco menor" [23]. Helena: "basta para o risco moderado" (hipótese), com a nota de quem vê o quê. Caio: segue a PO.
- **Minha posição:** cedo em parte. A otimista é da PO e entra; fica de fora tratá-la como fato.
- **Proposta que eu assinaria:** a otimista da Marina, marcada como hipótese; a minha pessimista com os limites da API [24]; e a anotação da Helena de que a loja pode saber quais apps pediram a idade. **Fecho por convergência.**

**3. Dona Cida: o que a fonte do INSS sustenta**

- **Ponto:** quais passos a matéria do INSS sustenta.
- **Minha resposta:** golpe, receio de clicar, ajuda da família, senha gov.br, 135 e Balcão Gov.br [18].
- **Por que coloquei:** reli a matéria nesta rodada.
- **Importância para o produto:** o passo 1 é o problema de saber quem pede; com fonte, ele pesa no modelo de ameaças.
- **Resposta dos demais:** Helena lê como eu agora. Caio diz que a matéria não fala de golpe. Marina não usa a matéria.
- **Minha posição:** cedo à leitura da Helena, que é a correta.
- **Proposta que eu assinaria:** a jornada do Caio, com a fonte lida pela Helena: a neta vem das personas, a falha do rosto é hipótese, e o aviso de que o INSS não contata por WhatsApp entra na excepcional [18]. **Fecho por convergência.**

**4. Bia (idade): lugar da estimativa pela navegação**

- **Ponto:** otimista com nota ou excepcional com nota.
- **Minha resposta:** excepcional, com a nota de que a plataforma observa o que ela faz.
- **Por que coloquei:** é a proposta do próprio Caio na rodada 1, assinada por Marina e Helena.
- **Importância para o produto:** a carteira não deve copiar um método que exige observar a pessoa [1].
- **Resposta dos demais:** Marina e Helena: excepcional. Caio cedeu à otimista com nota, por achar que era a posição dos demais.
- **Minha posição:** cedo ao que o UX decidir. O ponto não toca inegociável meu.
- **Proposta que eu assinaria:** excepcional, com a nota do Caio de que ela é observada sem saber, e otimista o resultado guardado. As duas notas são as mesmas nas duas formas. **Fecho por convergência.**

**5. Gerente: passo de integração**

- **Ponto:** a jornada tem o passo da estimativa de integração.
- **Minha resposta:** sim.
- **Por que coloquei:** o custo de integrar recai sobre quem verifica [21], e é o time técnico que estima.
- **Importância para o produto:** mostra a dependência que a carteira precisa baratear.
- **Resposta dos demais:** Marina e Helena têm o passo. Caio não.
- **Minha posição:** assino a da Marina, que tem o passo e o ponto de partida da Helena.
- **Proposta que eu assinaria:** a jornada da Marina. **Fecho por convergência.**

### Pontos de acordo

- Sete jornadas, descritas como a pessoa faz hoje: Edvaldo, Gerente, Bia (idade), Paula, Lia, Dona Cida e, por último, Bia (roubo), excepcional priorizada.
- Edvaldo: objetivo de receber na própria conta, documento e selfie em passos separados e recusa na principal (Helena cedeu).
- Cada jornada de titular diz para onde vão o rosto e o documento.
- Gerente com o passo do que o "aprovado" conferiu, antes da prova de conceito.
- Paula com o prazo do guia de dezembro de 2026: adaptação até 17 de março de 2027 [23].
- Na Lia e na Dona Cida, o objetivo atingido diz que outra pessoa fez a etapa de segurança.
- Terceiro que conhece o PIN e conta aberta por fraude são variações.

## Posição e convergência

- **Cedo:** leitura da fonte do INSS (Helena), redação do golpe do chip (Caio), estimativa da Bia como excepcional com a nota do Caio, otimista da Paula como hipótese da PO, Gerente da Marina.
- **Não cedo:** as variações do golpe do chip e do código no celular roubado (inegociável 3), já presentes em três versões.
- **Mudou:** Dona Cida com a fonte corrigida; chip sem "inclusive de bancos"; Bia com a hesitação como passo; Edvaldo com o rosto indo a outro banco; Gerente na forma da Marina; otimista da Paula; fontes sem data marcadas como indício.
- **Impasses:** nenhum. Os cinco pontos fecham por convergência, sem colisão entre o meu inegociável e o de outro colega.

## Versão remontada

Ordem: os dois primeiros casos de uso, abertura de conta e prova de idade, com o titular e o verificador [1]; depois Lia e Dona Cida, que testam o critério de lançamento; por último, o roubo do celular, como excepcional priorizada. Todas descrevem como a pessoa faz **hoje**, sem a carteira. O que não tem fonte é hipótese.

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
- **Pessimista:** a selfie reprova de novo. Ele tenta outro banco, deixando documento e rosto em mais uma empresa, ou desiste e segue com a chave do parente (hipótese).
- **Excepcional:** o cadastro é negado porque já há uma conta aberta no nome dele por fraude de documento [6]. Vai à agência e registra ocorrência (hipótese).
- **Excepcional:** o pacote de dados acaba no envio da selfie, fora do Wi-Fi, e ele recomeça do zero (hipótese) [3].
- **Excepcional:** quem mora com ele faz o cadastro no celular dele e passa a saber o PIN (hipótese) [2].

### Jornada: Gerente do funil e reduzir a fraude cadastral sem perder conversão

| Passo | Descrição |
|---|---|
| Ponto de partida | A prevenção à fraude avisa que uma conta aprovada era de outra pessoa, e o painel mostra alta de foto sobreposta e deepfake [6][22] |
| 1 | Pede à prevenção à fraude os casos que passaram pelo fornecedor atual (hipótese) |
| 2 | Pergunta o que o "aprovado" do fornecedor conferiu de fato nesses casos (hipótese) |
| 3 | Pesquisa outros fornecedores e métodos (hipótese) |
| 4 | Pergunta ao jurídico se o novo método cumpre a Res. CMN 4.753 [20] |
| 5 | Pede ao time técnico a estimativa de integrar mais um fornecedor, que pesa no custo [21] |
| 6 | Roda uma prova de conceito com parte dos cadastros, contra o fluxo atual (hipótese) |
| 7 | Mede conversão, fraude e tempo de cadastro e leva ao comitê com o jurídico e o compliance (hipótese) |
| Objetivo atingido | Aprova a mudança e vê a fraude cair sem queda da conversão |

**Variações**

- **Principal:** a de cima. Leva meses, porque cada passo depende de outra área (hipótese).
- **Pessimista:** o custo de integração não fecha ou o jurídico não tem certeza da norma, e ela aperta as regras do fornecedor atual, o que derruba a conversão (hipótese) [20][21].
- **Excepcional:** um deepfake passa pelo fornecedor atual, e a prova de conceito vira urgência [22].
- **Excepcional:** o regulador pede ao banco o que ele conferiu e guardou de uma conta fraudulenta (hipótese) [20].

### Jornada: Bia do Pix e provar que tem mais de 18 anos numa plataforma

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus, tenta usar o chat de um app de jogos, que passou a pedir prova de idade [7][19] |
| 1 | Vê as opções: selfie, documento com foto ou cartão de crédito [19] |
| 2 | Hesita, pensando em quantas empresas já têm a foto do rosto dela [2] |
| 3 | Escolhe o documento com foto, o método mais oferecido [8] |
| 4 | Envia o documento e, quando pedem, a selfie junto [8] |
| 5 | Aceita os termos do fornecedor que faz a checagem, sem ler [2][8] |
| 6 | Espera o resultado (hipótese) |
| Objetivo atingido | Usa o chat liberado |

**Variações**

- **Otimista:** a plataforma guarda o resultado, e ela não repete a prova naquele serviço (hipótese).
- **Pessimista:** a checagem reprova ou ela não quer entregar o rosto, e entra pela conta de um amigo ou troca de plataforma (hipótese).
- **Excepcional:** o fornecedor reaproveita a idade confirmada em outra plataforma parceira [19]. É cômodo, mas ele passa a saber onde ela se verificou.
- **Excepcional:** a plataforma estima a idade pela navegação, e ela não envia nada [19]. Para isso, a plataforma observa o que ela faz no app, sem que ela saiba.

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
- **Otimista:** o sinal da loja basta para os recursos de risco menor, e ela só afere os de risco alto (hipótese) [23].
- **Pessimista:** o sinal da loja não chega para parte dos usuários ou é só declarado, e ela precisa aferir de novo quem já entrou [24].
- **Excepcional:** quem não tem documento, como refugiados, fica de fora se o método for só documento, e ela mantém um segundo método [16].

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
- **Otimista:** o app orienta por som a posição e a distância do rosto, e ela termina sozinha. Isso já existe em outro app, sem dado de resultado [17].

### Jornada: Dona Cida do pré-pago e confirmar um cadastro que pediram, sem cair em golpe

| Passo | Descrição |
|---|---|
| Ponto de partida | Recebe um aviso de que precisa confirmar dados pelo aplicativo, como o INSS fez só pelo app com 9 milhões de segurados [18] |
| 1 | Não sabe se o aviso é verdadeiro ou golpe e, com receio de errar, não clica [2][18] |
| 2 | Liga para a neta e espera ela ter tempo de ir até a casa dela (hipótese) [2] |
| 3 | Vê a neta recuperar a senha gov.br e digitar tudo por ela [2][18] |
| 4 | Segura o celular para a selfie, a mão treme, e repete (hipótese) [2] |
| 5 | Pergunta o que foi enviado e ouve "já foi, vó" (hipótese) |
| Objetivo atingido | O cadastro está confirmado, mas pela neta, que agora conhece a senha e o PIN [2] |

**Variações**

- **Pessimista:** o rosto não é reconhecido (hipótese), e ela procura o 135 ou um Balcão Gov.br [18].
- **Excepcional:** o aviso era golpe, e ela clicou antes de falar com a neta [2]. O INSS diz que não faz contato por WhatsApp, SMS ou e-mail [18].
- **Otimista:** recebe apoio presencial uma vez e depois faz sozinha [2].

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
- **Excepcional:** o golpista pede um chip novo à operadora passando-se por ela e tenta receber os códigos de redefinição de senha [14].
- **Excepcional:** o código de confirmação do gov.br ou do banco chega no próprio celular roubado, e ela vai à agência (hipótese).
- **Otimista:** uma pessoa de confiança já cadastrada no Celular Seguro emite o alerta na hora [11][15].

### Notas para a discussão

- **Para onde vão o rosto e o documento:** Edvaldo os entrega a cada banco em que tenta, e a cada tentativa; Bia, ao fornecedor que atende várias plataformas [8]; na recuperação, a selfie vai de novo a cada banco. Cada cópia é um alvo a mais.
- **Pontos de falha (visão técnica):** câmera ruim e falta de espaço (Edvaldo); prova de vida que barra quem é cego (Lia) [13]; terceiro que conhece o PIN (Edvaldo e Dona Cida); recuperação pelo chip ou pelo aparelho perdido (roubo) [14].
- **Dependência de plataforma:** o sinal de idade do Google está em beta, roda do Android 6 em diante, só é obrigatório no Brasil a partir de janeiro de 2027, e a idade pode ser só declarada [24]. Do lado da Apple, não conferi a documentação.
- **Pergunta para a arquitetura:** no roubo, como a credencial antiga é revogada antes do novo vínculo, e quem pode pedir isso pela titular?
- **Teste proposto:** passar as jornadas de Edvaldo e Lia, como são hoje, em cinco aparelhos de entrada e com cinco usuários de leitor de tela, para medir onde a captura falha antes de desenhar o vínculo [1].
- **Limites das fontes:** a desistência é de 2019, em cadastro simulado [25]; as fontes [4] e [5] não têm data e valem como indício.
- **Fora desta versão:** Sandra da AR, persona de apoio [2].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Primeiros casos de uso; chave nunca copiada e recuperação por novo vínculo; teste com leitor de tela | Inegociáveis, ponto 4, versão remontada |
| 2 | Personas, atividade 3 (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Comportamentos, dores e hipóteses; terceiro que conhece o PIN; medo de golpe; neta | Inegociável 3, ponto 3, todas as jornadas |
| 3 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Classes DE só pelo celular e no pré-pago | Edvaldo |
| 4 | [Finsiders Brasil, reconhecimento facial no onboarding](https://finsidersbrasil.com.br/?p=153039) | s.d. | Pesquisa nova (rodada 1) | Selfie comparada à foto do documento ou ao cadastro. Sem data: indício | Resposta às críticas, Edvaldo, roubo, notas |
| 5 | [Genial Investimentos, abrir conta digital online](https://www.genialinvestimentos.com.br/artigos/abrir-conta-digital-online/) | s.d. | Pesquisa nova (rodada 1) | Documento escuro ou cortado entre as causas de reprovação. Texto de instituição financeira, sem data: indício | Resposta às críticas, inegociável 2, Edvaldo, notas |
| 6 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 3 | Foto sobreposta; desbancarizados são o alvo | Edvaldo, Gerente |
| 7 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 3 | Fim da autodeclaração de idade | Bia (idade), Paula |
| 8 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Atividade 3 | Documento com foto é o mais usado; 11 de 25 terceirizam | Bia (idade), Paula, notas |
| 9 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Atividade 3 | Cerca de 917 mil celulares roubados ou furtados em 2024 | Roubo |
| 10 | [Correio Braziliense, o que fazer com celular roubado](https://www.correiobraziliense.com.br/aqui/?p=28228) | s.d. | Pesquisa nova (rodada 1) | Bloquear a linha com a operadora | Roubo |
| 11 | [Olhar Digital, Celular Seguro](https://olhardigital.com.br/2024/11/08/dicas-e-tutoriais/celular-seguro-como-bloquear-imei-de-celular-roubado-pelo-app/) e [Canaltech, Celular Seguro](https://canaltech.com.br/smartphone/celular-seguro-como-bloquear-celular-com-app-do-governo/) | 2024 | Pesquisa nova (rodada 1) | Alerta pela conta gov.br; pessoa de confiança; boletim online | Roubo |
| 12 | [Serasa, como bloquear o celular roubado](https://www.serasa.com.br/premium/blog/aprenda-como-bloquear-o-celular-roubado/) | s.d. | Pesquisa nova (rodada 1) | O bloqueio do IMEI não apaga os dados; trocar senhas | Roubo |
| 13 | [arXiv 2604.28166, verificação de identidade por pessoas cegas e com baixa visão](https://arxiv.org/html/2604.28166) | 2026 | Pesquisa nova (rodada 1) | Selfie e prova de vida criam barreiras, e a verificação mais rígida as aprofunda. Preprint, sem revisão | Inegociável 2, Lia, notas |
| 14 | [Serasa Experian, golpe do SIM swap](https://www.serasaexperian.com.br/conteudos/golpe-sim-swap/) | 2024 | Pesquisa nova (reconferida nesta rodada) | O golpista se passa pela vítima, pede novo chip à operadora e tenta receber códigos de redefinição de senha; cita serviços bancários de modo genérico | Crítica à Helena, resposta às críticas, inegociáveis 1 e 3, ponto 1, roubo, notas |
| 15 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova (fonte da Helena, conferida na rodada 1) | Bloqueio do Android ao reconectar; Celular Seguro congela apps financeiros; pessoa de confiança | Elogio ao Caio, inegociável 1, roubo |
| 16 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova (fonte da Marina, conferida na rodada 1) | Cautela com biometria facial; risco a quem não tem documento | Paula |
| 17 | [Baguete, Bradesco Saúde adapta biometria facial para cegos](https://www.baguete.com.br/noticias/bradesco-saude-adapta-biometria-facial-para-cegos) | 2025 | Pesquisa nova (fonte do Caio, conferida na rodada 1) | Orientação sonora de posição e distância do rosto; sem dado de resultado | Lia |
| 18 | [Folha PE (Agência O Globo), idosos enfrentam barreiras digitais para acessar serviços do INSS](https://www.folhape.com.br/noticias/idosos-enfrentam-barreiras-digitais-para-acessar-servicos-do-inss/414927/) | 2025 | Pesquisa nova (reconferida nesta rodada) | Notificação só pelo app a 9 milhões; fala de fraude e do receio de clicar; INSS não contata por WhatsApp, SMS ou e-mail; ajuda da filha e do genro; 135 como canal remoto e Balcão Gov.br. Não fala de biometria | Elogio à Helena, crítica ao Caio, resposta às críticas, ponto 3, Dona Cida |
| 19 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova (fonte da Marina e da Helena, conferida na rodada 1) | Selfie, cartão ou documento; estimativa pela navegação; reuso de idade entre parceiras | Bia (idade), Paula |
| 20 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura e responde por ela | Gerente |
| 21 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integração recai sobre quem verifica. Texto de fornecedor | Crítica ao Caio, ponto 5, Gerente |
| 22 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Gerente |
| 23 | [Mobile Time, ANPD divulga guia sobre ferramentas de aferição de idade](https://mobiletime.com.br/noticias/09/12/2026/anpd-guia-afericao-idade-2) | 2026 | Pesquisa nova (fonte da Marina, conferida na rodada 2) | Adaptação até 17/03/2027 e fiscalização a partir de 18/03; três níveis de risco; loja e sistema mandam sinal de idade. Não diz se o guia é final | Crítica à Marina, ponto 2, Paula |
| 24 | [Android Developers, Play Age Signals API](https://developer.android.com/google/play/age-signals/use-age-signals-api?hl=pt) e [proteções regionais](https://developer.android.com/distribute/age-appropriate-experiences/regional-protections) | 2026 | Pesquisa nova (rodada 2) | API em beta, Android 6 ou superior; obrigatória no Brasil a partir de janeiro de 2027; a idade pode não ter sido confirmada pelo Google | Críticas à Marina e à Helena, ponto 2, Paula, notas |
| 25 | [Baguete, usuário acha cadastro de bancos digitais ruim](https://www.baguete.com.br/public/noticias/usuario-acha-cadastro-de-bancos-digitais-ruim) | 2019 | Pesquisa nova (fonte do Caio, conferida na rodada 2) | 22,4% desistiram em cadastro simulado em dez bancos digitais, e o real pode ser o dobro | Inegociável 2, Edvaldo, notas |
