# Atividade 2: crítica, defesa e negociação, rodada 3 de 3 (Caio Brandão Lemos, UX Researcher, pilar de necessidades dos usuários)

Objetivo central usado: esclarecer a fronteira do produto de modo que o titular, inclusive quem tem pouco letramento digital, celular simples ou deficiência [2], e o verificador, de grandes bancos a pequenos comércios [16], possam usá-lo e confiar nele. (Igual ao das rodadas 1 e 2.)

Nesta rodada não fiz pesquisa nova. Onde dependo de fontes que só os colegas citam e que não abri, aviso.

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**
- O objetivo 3 agora mede a compreensão do titular com "o que você acabou de compartilhar?", inclusive de baixo letramento. Minha hipótese virou medida.
- A categoria "Inclusão além da lei" dá lugar ao celular simples e ao letramento sem misturá-los com a lei [3][4].
- Retirar o "nunca outra finalidade" por falta de fonte e deixá-lo só como restrição apoiada na ANPD separa o que é fonte do que é opinião.

**Críticas**
- Ela aceitou na resposta que a tela de consentimento seja testada antes de valer, mas a versão remontada não traz isso. Sem o item, o teste fica só no objetivo, medido depois do lançamento [5][6].
- "Resultado claro de válido ou inválido" não diz o que "válido" quer dizer. Um verificador leigo pode ler "válido" como "é a pessoa" (hipótese minha, a testar) [12].
- "Avisa quando o verificador não está identificado" não diz o que o titular faz depois do aviso. Sem texto testado, vira alarme ignorado (hipótese).

### Helena Vasconcelos (Arquiteta)

**Elogios**
- A definição de "válido" (assinatura confere, credencial não revogada, prova ligada à chave do aparelho, sem afirmar que a pessoa à frente é a descrita) é o que o verificador leigo precisa ler.
- "Não é rastreador: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada" é uma promessa que o usuário entende e que a técnica cumpre [17].
- "Explica em linguagem simples" e opcionais desmarcados entram no quadro dela e nos pontos de acordo [5][6].

**Críticas**
- A mesma célula diz "só aceita pedido de verificador identificado" e "avisa quando o verificador não está registrado". Se só aceita, não há aviso a mostrar. O titular precisa saber o que acontece: o pedido é bloqueado ou segue com aviso?
- Ela mesma diz que "privacidade além do mínimo" hoje é só o "ainda não" da desvinculação forte e põe a categoria em 5, acima da usabilidade (4). A categoria que decide se a pessoa entende o que aceita perde para uma que não entrega nada agora [5][6].
- A captura do vínculo fica com o PSBio ou a AR, e ninguém é dono do teste de acessibilidade dessa etapa. É a única em que o rosto aparece, e a mais difícil para quem tem deficiência ou tremor (hipótese minha).

### Rafael Takahashi (Dev Mobile)

**Elogios**
- Compatibilidade com celular simples em 7 e a regra de "sem baixar o nível da chave" juntam inclusão e segurança [3][15].
- O histórico atrás do desbloqueio e fora de backup protege quem empresta o celular desbloqueado.
- A pergunta aberta "quem ajuda a refazer o vínculo" nomeia a troca que mais pesa para o titular.

**Críticas**
- A detecção de câmera virtual e de vídeo injetado no vínculo não diz o que acontece com quem falha por tremor, câmera ruim ou leitor de tela. Sem caminho, a pessoa fica sem a carteira (hipótese minha, a testar).
- "Só aceita pedido assinado por verificador identificado" não diz que texto o titular vê quando o pedido legítimo é recusado. Sem explicação, ele desiste ou vai ao documento e à selfie (hipótese).
- O quadro dele não traz "explica em linguagem simples" nem opcionais desmarcados, que as outras três versões trazem [5][6].

## Resposta às críticas recebidas

- **Aceito em parte (Marina):** "a inclusão mistura lei com hipótese". Aceito a forma: separo as obrigações legais dos critérios de lançamento, em linhas diferentes. Rejeito a ideia de que a adoção por quem tem pouco letramento é só métrica: um critério medido antes evita descobrir a falha depois (ponto 1).
- **Aceito (Marina):** pequeno comércio sem pagador no MVP [10]. Já cedi, e o objetivo 1 agora é o dela, com medida.
- **Aceito (Helena):** "não deixa ninguém além do serviço saber" prometia mais que a técnica [17]. Já troquei pela frase dela.
- **Aceito (Helena):** "válido" precisa de definição. Entra em nota, com teste de leitura.
- **Aceito (Helena e Rafael):** histórico atrás do desbloqueio e fora de backup.
- **Aceito em parte (Helena, sobre "quem pede"):** a identificação do verificador é técnica e fica com ela. O que a pessoa vê quando não há identificação é meu (ponto 6).
- **Aceito em parte (Rafael, sobre recuperação):** a lacuna é real. Não invento o caminho de ajuda: ele depende de produto e de emissor. Mantenho o teste "perdi o celular", com cinco pessoas, e a pergunta aberta para Marina e Rafael. A medida de "facilidade de recuperar" não entra no meu ranking sem esse teste.
- **Rejeito (Marina, Helena):** "o consentimento compreendido cabe dentro da usabilidade e do ranking". O ranking pode trocá-lo por outra coisa. Por isso ele vira critério de lançamento (ponto 3).

## Defesa e negociação

### Inegociáveis

Os três permanecem. Nenhum argumento nem fonte nova mostrou que um deles não se sustenta.

1. **Inclusão é condição de lançamento, e não etapa futura.** (permanece)
    - **O que é:** quem usa leitor de tela, celular de entrada ou tem pouco letramento digital completa o fluxo central sozinho.
    - **Por que:** a visão da equipe nomeia esse público [2]. A lei cobre acessibilidade [4], mas as habilidades digitais acompanham escolaridade e aparelho [3]. No Butão, a adoção precisou de capacitação [7].
    - **Importância para o produto:** se quem mais precisa fica de fora, o produto falha no público que a visão promete atender.
2. **O consentimento é compreendido e o padrão protege.** (permanece)
    - **O que é:** o que sai do aparelho é mostrado antes, em linguagem simples, com os opcionais desmarcados, e a tela é testada com público de baixo letramento antes de valer.
    - **Por que:** a maioria aceita tudo, então o padrão decide [5][6]. Só 11,8% das telas de consentimento de cookies atendem ao mínimo [5].
    - **Importância para o produto:** sem isso, "o titular decide" é só texto.
3. **O verificador vê um resultado claro, sem entender de assinatura.** (permanece)
    - **O que é:** válido ou inválido, na hora, para quem verifica, mesmo sem equipe técnica.
    - **Por que:** o verificador leigo precisa de um resultado visível na hora [12]. O resto é opinião da minha área.
    - **Importância para o produto:** se o verificador não confia no que vê, volta a pedir documento e selfie, e o produto perde a sua razão de ser [2].

### Pontos em disputa

**Ponto 1: lugar da inclusão**
- **Minha resposta:** fora da troca, como critério de lançamento: cinco pessoas de um CRAS, em celular de entrada, completam um compartilhamento sem ajuda.
- **Por que coloquei:** a lei cobre a acessibilidade, mas não o letramento nem o aparelho de entrada [3][4]. Sem dono, esse público cai.
- **Importância para o produto:** a visão promete atender esse público [2].
- **Resposta dos demais:** Marina: acessibilidade é restrição legal, "inclusão além da lei" é categoria no ranking (5) e a adoção é medida do objetivo 3. Helena: restrição de lançamento com o teste de cinco pessoas, e o número do ranking fica comigo. Rafael: celular simples como restrição, com teste de lançamento no aparelho de entrada.
- **Minha posição:** não cedo o critério (inegociável 1). Cedo a forma: o objetivo próprio, o número no ranking e a mistura com a lei.
- **Proposta que eu assinaria:** a linha de restrições se divide em "Obrigações legais" (lei e LBI) e "Critérios de lançamento, decisão do time e não lei". O critério de inclusão usa o mesmo teste da medida do objetivo 3 de Marina, só que antes do lançamento, e a categoria "Inclusão além da lei" dela continua no ranking. Não colide com os inegociáveis dela: a medida é a mesma, e o teste de cinco pessoas custa dias, e não muda o escopo.

**Ponto 2: ordem do ranking**
- **Minha resposta:** segurança 7, usabilidade 6, compatibilidade e desempenho em aparelho simples 5, privacidade além do mínimo 4, integração por padrões abertos 3, escalabilidade 2, offline 1.
- **Por que coloquei:** a segurança dá valor à prova [8]. Usabilidade fica acima da privacidade além do mínimo porque esta, por ora, é só "ainda não" (como Helena diz). A ordem fina é preferência.
- **Importância para o produto:** o ranking diz o que perde quando duas coisas colidem.
- **Resposta dos demais:** Marina: segurança 8, integração 7, usabilidade 6, inclusão 5. Helena: segurança 7, integração 6, privacidade 5, usabilidade 4. Rafael: segurança 8, compatibilidade 7, privacidade 6, usabilidade 5.
- **Minha posição:** cedo. Só não cedo que "entender o que se aceita" perca uma troca: isso saiu do ranking e virou critério (ponto 3).
- **Proposta que eu assinaria:** segurança no topo, com a definição de Marina. As restrições ficam fora. A ordem do resto é voto, e a ordem única sai da equalização. Assino qualquer ordem, desde que os pontos 1, 3 e 8 valham.

**Ponto 3: compreensão do consentimento**
- **Minha resposta:** "explica em linguagem simples o que vai sair", "opcionais desmarcados por padrão" e tela testada com o público antes de valer.
- **Por que coloquei:** o padrão decide o que a maioria aceita [5][6]. "Opcional desmarcado" é decisão minha, e não da fonte.
- **Importância para o produto:** é o que torna real o controle do titular.
- **Resposta dos demais:** Marina tem "em linguagem simples" e opcionais desmarcados no quadro e aceitou o teste na resposta, mas ele não está na remontada. Helena tem os dois itens e os lista como acordo. Rafael não tem nenhum dos dois no quadro e não os contesta.
- **Minha posição:** não cedo, toca o inegociável 2.
- **Proposta que eu assinaria:** o quadro com "explica em linguagem simples" e "opcionais desmarcados"; as restrições com "tela de consentimento testada com público de baixo letramento antes de valer". Três das quatro versões já têm os itens do quadro. Rafael, que não os tem, não os contesta. Fechado.

**Ponto 4: resultado claro para o verificador**
- **Minha resposta:** "mostra ao verificador, inclusive o leigo, um resultado claro de válido ou inválido".
- **Por que coloquei:** quem verifica sem equipe técnica só confia no que vê na hora [12].
- **Importância para o produto:** sem a confiança do verificador, o produto não troca o documento e a selfie.
- **Resposta dos demais:** Marina, Helena e Rafael já têm o item. Helena acrescenta a definição de "válido".
- **Minha posição:** não cedo o item (inegociável 3). Aceito a definição de Helena.
- **Proposta que eu assinaria:** o item em "faz", com "válido" definido em nota como Helena escreveu. Teste: cinco verificadores leigos respondem "o que 'válido' quer dizer?". Fechado.

**Ponto 5: verificação presencial sem internet**
- **Minha resposta:** "ainda não faz".
- **Por que coloquei:** já tinha cedido a sequência. O que importa é a tela do verificador ser testada quando o presencial entrar.
- **Importância para o produto:** o verificador leigo é o que mais depende dessa tela [12].
- **Resposta dos demais:** Marina, Helena e Rafael: "ainda não", sem fechar a porta (ISO 18013-5).
- **Minha posição:** cedo.
- **Proposta que eu assinaria:** "(ainda não) apresentação presencial sem internet; quando entrar, a tela do verificador é testada". Fechado, os quatro convergem.

**Ponto 6: quem pede, aviso e histórico**
- **Minha resposta:** mostra quem pede e avisa quando o verificador não é registrado; histórico só no aparelho, atrás do desbloqueio.
- **Por que coloquei:** o titular que vê quem pede e o que saiu reconhece um pedido estranho. Idosos temem perder o controle da biometria [11]. Que isso proteja contra golpe é hipótese.
- **Importância para o produto:** é o "depois" do controle.
- **Resposta dos demais:** Helena: só aceita pedido de verificador identificado, mas aceita o aviso para o não registrado na resposta, e o texto da célula dela diz as duas coisas. Rafael: só aceita pedido assinado por verificador identificado, sem tocar inegociável. Marina: mostra e avisa, e não bloqueia até haver quem mantenha o cadastro e quem pague (inegociável 1 dela).
- **Minha posição:** cedo. Nada aqui toca o meu inegociável. A técnica da identificação é de Helena e Rafael. O que o titular vê é meu, e só peço que o texto seja testado.
- **Proposta que eu assinaria:** mostra quem pede e marca se o verificador é registrado, e avisa quando não é, sem bloquear até existir cadastro e dono (Marina). Se Helena e Rafael preferirem bloquear no futuro, a recusa tem de explicar o motivo em linguagem simples. Histórico só no aparelho, atrás do desbloqueio e fora de backup. Teste: cinco titulares de baixo letramento respondem "o que o aviso 'não registrado' quer dizer?". Nem Helena nem Rafael declararam inegociável contra isso, e a regra de bloqueio tocaria o inegociável 1 de Marina. Por isso a proposta que fere menos os inegociáveis é a dela.

**Ponto 7: objetivos**
- **Minha resposta:** os três objetivos de Marina, com a medida dela.
- **Por que coloquei:** o resultado de negócio é da PO, e a inclusão tem dono como critério de lançamento (ponto 1).
- **Importância para o produto:** orientam venda e backlog, com medida.
- **Resposta dos demais:** Marina propõe. Helena assina, com a frase da Res. CMN 4.753 e as medidas com a PO. Rafael assina, com "pensada para atender, a confirmar pelo negócio".
- **Minha posição:** cedo. A medida do objetivo 3 de Marina já inclui a compreensão do titular (inegociável 2).
- **Proposta que eu assinaria:** os objetivos de Marina como estão na versão dela, com "que ele possa usar para cumprir" e a responsabilidade pela abertura no banco. Fechado.

**Ponto 8: detecção de câmera virtual e injeção no vínculo**
- **Minha resposta:** não tinha o item. Pedi teste com quem tem tremor, câmera ruim ou usa leitor de tela, antes de valer.
- **Por que coloquei:** uma barreira feita contra fraude barra também quem tem menos recursos. Se barrar, a pessoa fica sem a carteira (hipótese minha).
- **Importância para o produto:** é a etapa em que o rosto aparece, e a que mais pode excluir [4].
- **Resposta dos demais:** Rafael: mantém a detecção (inegociável 2: o vínculo resiste à injeção). Marina e Helena aceitam e passam a exigência ao PSBio onde a captura for dele.
- **Minha posição:** cedo a detecção: segurança no topo, e fora da minha área. Não cedo que o fluxo fique sem teste com esse público (inegociável 1).
- **Proposta que eu assinaria:** a detecção fica. Antes de valer, o vínculo é testado com cinco pessoas que usam leitor de tela ou têm tremor, no app ou, se a captura for do PSBio, como exigência a ele. Se o teste mostrar que a detecção barra o público, a saída é um caminho assistido de mesma força, definido por Helena e Rafael (hipótese minha), e não a retirada da detecção. Assim o inegociável 2 de Rafael ("nenhum caminho mais fraco") fica preservado.

### Pontos de acordo

- É uma carteira de identidade digital no celular, controlada pelo titular, e não é a CIN, emissora nem base de biometria.
- Separa obrigatório de opcional e entrega só o dado ou a prova pedida.
- Foto e biometria nunca vão ao verificador, e não há comparação do rosto a cada uso.
- A chave não é copiada, e a recuperação refaz o vínculo inicial, sem SMS ou e-mail.
- Padrões abertos de formato e de apresentação.
- Presencial sem internet fica em "ainda não".
- Histórico só no aparelho, atrás do desbloqueio.
- Resultado claro para o verificador.
- Segurança em primeiro no ranking; lei, acessibilidade e mínimo de privacidade fora dele.
- Objetivos de Marina.
- Gratuito para o titular é hipótese (Marina e eu).

## Posição e convergência

- **Cedo:** objetivo próprio de inclusão, ordem do ranking, presencial, quem pede e histórico, objetivos de Marina, detecção no vínculo.
- **Não cedo:** inclusão como critério de lançamento (inegociável 1), consentimento compreendido e testado (inegociável 2), resultado claro para o verificador (inegociável 3).
- **Mudou:** os critérios de lançamento saem da linha das obrigações legais e ganham linha própria; "válido" definido; histórico fora de backup; "mostra quem pede" marca se o verificador é registrado; objetivo 1 com a redação de Marina; teste do vínculo com leitor de tela e tremor.
- **Impasses:** nenhum meu. Fora da minha área, fica entre Marina (inegociável 1) e Helena e Rafael o bloqueio do verificador não registrado, que proponho resolver com aviso, sem bloqueio. Se persistir, vai ao facilitador.

## Versão remontada

### É, não é, faz e não faz

**CARTEIRA VIRTUAL BIOMÉTRICA** (nome de trabalho) [1]

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| É | Não é | Faz | Não faz |
|---|---|---|---|
| **O que é:** carteira de identidade digital no celular [1][2]; controlada pelo titular [1] | **Outras soluções:** a CIN digital, que mostra mais do que o necessário [13]; um cadastro com foto do documento e selfie [2] | **Antes de compartilhar:** mostra quem está pedindo, marca se o verificador é registrado e avisa quando não é [8][18]; mostra o que o serviço pede, separando obrigatório e opcional [1]; explica em linguagem simples o que vai sair [5]; deixa os opcionais desmarcados por padrão [5][6] | **Consentimento:** **(nunca)** libera dado sem a confirmação do titular a cada pedido [1][11]; **(nunca)** aceita pedido de terceiro para "liberar" a carteira fora do fluxo do serviço [8] |
| **Para quem:** acessível a quem usa leitor de tela [4]; usável em celular simples [3][15]; compreensível para quem tem pouco letramento digital (hipótese) [3] | **Público:** um app só para smartphone topo de linha [3][15]; um app só para quem já domina tecnologia [3][7] | **No uso:** entrega só a prova quando ela basta, como "maior de 18" [1][14]; desbloqueia pela biometria do aparelho ou pelo bloqueio de tela [15] | **Dados:** **(nunca)** envia foto nem biometria para fora do aparelho [1][9]; **(nunca)** guarda registro de uso fora do aparelho [17] |
| **Vínculo:** de uso só do titular: quem achar ou pegar o celular não usa a carteira sem a biometria ou o bloqueio de tela dele [1][15] | **Papel:** um emissor de documentos [1]; um rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada [17] | **Depois do uso:** mostra ao titular, só no aparelho, atrás do desbloqueio e fora de backup, o histórico de com quem compartilhou e quando (hipótese) [10][11] | **Recuperação:** **(nunca)** recupera a carteira por SMS ou e-mail sem refazer o vínculo inicial [1][8]; **(nunca)** aceita senha, SMS ou e-mail no lugar da biometria ou do bloqueio de tela |
| | | **Para o verificador:** mostra, inclusive ao leigo, um resultado claro de válido ou inválido [12][16] | **Rastreio:** **(ainda não)** impede que emissor e serviços, juntos, rastreiem o titular [17] |
| | | | **Presencial:** **(ainda não)** apresenta presencialmente sem internet; quando entrar, a tela do verificador é testada [12] |

Notas:
- "Explica em linguagem simples" e "deixa os opcionais desmarcados" são decisão minha, e não da fonte: a maioria aceita tudo, então o padrão decide [5][6].
- "Mostra quem está pedindo" e "histórico" são hipóteses de proteção contra golpe. Teste rápido: cinco titulares de baixo letramento respondem "quem recebeu os seus dados?" e "o que o aviso 'não registrado' quer dizer?". Se um dia o pedido de verificador não registrado for bloqueado, a recusa explica o motivo em linguagem simples.
- "Válido" quer dizer: a assinatura confere até a AC Raiz, a credencial não foi revogada e a prova está ligada à chave do aparelho. Não quer dizer que a pessoa à frente é a descrita (definição da Arquiteta). Teste rápido: cinco verificadores leigos respondem "o que 'válido' quer dizer?" (hipótese).
- "Compreensível para quem tem pouco letramento digital" é hipótese. Teste rápido: cinco pessoas recrutadas em um CRAS (Centro de Referência de Assistência Social) compartilham um dado e respondem "o que você acabou de compartilhar?".
- Detecção de câmera virtual no vínculo (Dev): pode barrar quem usa leitor de tela, tem tremor ou câmera ruim. Teste com esse público antes de valer (hipótese). Se barrar, a saída é um caminho assistido de mesma força, definido pela Arquiteta e pelo Dev, e não a retirada da detecção.
- O custo de refazer o vínculo ao perder o celular é hipótese, e quem ajuda a refazê-lo está em aberto (produto e emissor). Teste rápido: cinco pessoas simulam "perdi o celular" e dizem o que fariam.

### Objetivos

1. Dar ao banco uma prova de identidade assinada na ICP-Brasil, que ele possa usar para cumprir a verificação da Res. CMN 4.753, sem guardar documento e selfie. A responsabilidade pela abertura segue com o banco [2][19]. Medida (da PO): conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual.
2. Dar às plataformas uma prova de idade que atenda ao ECA Digital, sem expor a identidade do usuário [2][14]. Medida (da PO): número de plataformas integradas no primeiro ano, sem integração carteira a carteira.
3. Fazer o verificador receber e guardar menos dado sensível, com o titular escolhendo e entendendo o que entrega [1][2][5]. Medida: campos recebidos por verificação, comparados ao cadastro atual, e taxa de opcionais recusados (PO); percentual de pessoas, inclusive de baixo letramento em celular simples, que respondem certo a "o que você acabou de compartilhar?" (hipótese).

Notas:
- Descartados: "reduzir fraude" é efeito do objetivo 1; "ter um app bonito" não é objetivo do negócio; o uso por quem tem pouco letramento, celular simples ou deficiência virou critério de lançamento, fora dos objetivos (ver Trade-offs) [3][4][7].

### Trade-offs

**Obrigações legais, fora do ranking:** LGPD, ECA Digital, Res. CMN 4.753 e acessibilidade (LBI e WCAG) [4][9][14].

**Mínimo de privacidade, fora do ranking:** biometria não sai do aparelho, o emissor não é consultado no uso e não há registro de uso fora do aparelho [9][17].

**Critérios de lançamento (decisão do time, não é lei), fora do ranking:**
- Inclusão: cinco pessoas de um CRAS, em celular de entrada, e pessoas que usam leitor de tela completam um compartilhamento sozinhas [3][4][7].
- Consentimento: a tela é testada com público de baixo letramento antes de valer, e a maioria responde certo a "o que você acabou de compartilhar?" [5][6].
- Vínculo inicial: testado com quem usa leitor de tela ou tem tremor antes de valer (hipótese) [4].

| Categoria | Nível de importância (1 = menos importante) | Por quê |
|---|---|---|
| Segurança, inclusive contra o golpe que chega pela pessoa | 7 | Sem chave segura a prova não vale, e a pessoa não vê isso; mostrar quem pede e recusar pedido falso também são segurança [8] |
| Usabilidade (o resto, além dos critérios de lançamento) | 6 | Cada passo a mais afasta quem tem menos habilidade [3]; fica acima de privacidade além do mínimo, que por ora é só "ainda não" |
| Compatibilidade e desempenho em aparelho simples | 5 | Se não roda no celular do público, a melhor tela não adianta; resposta rápida importa no balcão do verificador leigo [3][12] |
| Privacidade além do mínimo | 4 | O mínimo já é restrição; o que vem além só protege quem entende o que aceita [11] |
| Integração do verificador por padrões abertos | 3 | Para o usuário, vale a carteira ser aceita em muitos lugares; o como é da arquitetura [2] |
| Escalabilidade | 2 | Fora da minha área; não vejo efeito direto no usuário no começo (hipótese) |
| Funcionamento offline | 1 | Vem depois dos primeiros verificadores no canal remoto [12] |

Notas:
- A ordem entre usabilidade, compatibilidade e privacidade é preferência. O que não muda são os critérios de lançamento.
- Idosos aceitam risco em troca de conveniência e pedem uma confirmação leve que devolva o controle [11].
- Dúvida fora da minha área: a carteira será gratuita para o cidadão? No EUDI, ela tem de ser [10]. Cobrar do titular excluiria o público de baixa renda (hipótese).

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Titular controla as credenciais; obrigatório e opcional; biometria só no aparelho; vínculo inicial na renovação e na recuperação | Versão remontada |
| 2 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | O público inclui quem tem pouco letramento, celular simples ou deficiência; o serviço recebe uma prova, e não documento e selfie | Objetivo central, inegociáveis 1 e 3, pontos 1 e 7, versão remontada |
| 3 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | As habilidades digitais acompanham a escolaridade e o aparelho | Elogios, inegociável 1, pontos 1 e 2, versão remontada |
| 4 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Obrigação de acessibilidade em apps | Elogios e críticas, inegociável 1, pontos 1 e 8, versão remontada |
| 5 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | Só 11,8% das telas de consentimento atendem ao mínimo | Críticas, inegociável 2, ponto 3, versão remontada |
| 6 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo; o padrão decide | Críticas, inegociável 2, ponto 3, versão remontada |
| 7 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | A adoção da carteira precisou de capacitação dos cidadãos | Inegociável 1, versão remontada |
| 8 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Pontos 2 e 6, versão remontada |
| 9 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível | Versão remontada |
| 10 | [Freshfields, The EUDI Wallet is coming](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/the-eudi-wallet-is-coming-what-businesses-need-to-know-102mvuy) | 2026 | Pesquisa nova (rodada 1) | A carteira tem de ser gratuita e o usuário rastreia as próprias ações; micro e pequenas empresas ficam isentas de aceitar (conforme Marina; não reabri) | Respostas às críticas, versão remontada |
| 11 | [Older Adults' Experiences with Biometric Payment, CHI '26 (arXiv 2601.12300)](https://arxiv.org/html/2601.12300v2) | 2026 | Pesquisa nova (rodada 1) | 22 idosos: a biometria atrai pela conveniência, mas eles temem perder o controle | Ponto 6, versão remontada |
| 12 | [Biometric Update, Project Lifesaver com UR Code](https://www.biometricupdate.com/202608/project-lifesaver-adopts-facetecs-ur-codes-to-speed-returns-of-at-risk-people) | 2026 | Pesquisa prévia | O verificador leigo precisa de um resultado visível na hora | Críticas, inegociável 3, pontos 4 e 5, versão remontada |
| 13 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Visão do produto (atividade 1) | A leitura do QR da CIN mostra CPF e data de nascimento | Versão remontada |
| 14 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | O ECA Digital cria demanda por provas de idade confiáveis e proporcionais | Versão remontada |
| 15 | [Android 16 Compatibility Definition Document](https://source.android.com/docs/compatibility/16/android-16-cdd) | 2025 | Visão do produto (atividade 1) | Sem biometria forte, o bloqueio de tela libera a chave | Elogios a Rafael, versão remontada |
| 16 | Pesquisa prévia, seção 1 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | O público de verificadores vai de grandes bancos a pequenos comércios | Objetivo central, versão remontada |
| 17 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia (conforme Helena; não abri) | Formatos atuais podem não garantir desvinculação; emissor e verificadores juntos podem rastrear | Elogios e respostas a Helena, versão remontada |
| 18 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng) | 2024-2025 | Pesquisa prévia (conforme Marina e Rafael; não abri) | O verificador se registra e informa o uso pretendido | Ponto 6, versão remontada |
| 19 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia (conforme Marina, Helena e Rafael; não abri) | O banco verifica a identidade na abertura de conta e responde por ela | Ponto 7, objetivo 1 |
