# Atividade 2: crítica, defesa e negociação, rodada 3 de 3 (Rafael Takahashi Moura, Desenvolvedor Mobile)

Objetivo central usado (o mesmo das rodadas 1 e 2): entregar uma carteira em que o serviço recebe uma prova assinada, e não o rosto, que funcione no celular que o público tem e resista a ataque (visão do produto [1] mais o objetivo da atividade).

Versões lidas: a `## Versão remontada` de cada registro da rodada 2 (a minha, a de Marina, a de Caio e a de Helena), mais as críticas e propostas delas à minha versão.

Pesquisa nova nesta rodada: só a fonte 20, para responder a pergunta de Helena sobre a checagem de integridade. Não abri de novo as fontes que só os colegas citam. Onde dependo delas, aviso.

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**
- O objetivo 1 agora diz "que o banco possa usar para cumprir" e deixa a responsabilidade com o banco [14]. Isso resolve a minha crítica de que o produto não pode prometer "cumpre".
- Ela retirou o "nunca outra finalidade" por falta de fonte e registrou as incertezas (Migalhas, "recomenda" da ANPD). Isso torna o quadro conferível.
- "Avisa quando o verificador não está identificado", em vez de bloquear, tem razão: não há cadastro brasileiro de verificadores, e bloquear sem ele trava o primeiro cliente.

**Críticas**
- O quadro não traz "(nunca) copia a chave para a nuvem ou para outro aparelho". Ele só aparece nos pontos de acordo. Para mim, é a linha que sustenta a promessa de prova não clonável [3][12].
- A categoria "Inclusão além da lei (celular simples e pouco letramento)" junta duas coisas que se testam de formas diferentes: o aparelho se mede no aparelho, o letramento se mede com pessoas. Sai da tabela o "desempenho em aparelho simples", que é o que eu consigo testar.
- O "cerca de 60% das tentativas de fraude em bancos" vem de um release da Serasa que eu não abri. Não ponho peso nele.

### Caio Brandão Lemos (UX Researcher)

**Elogios**
- Os critérios de lançamento testados com cinco pessoas (CRAS, celular de entrada) são o protótipo curto que eu pediria. Dão resultado antes de prometer.
- O alerta de que a detecção de câmera virtual pode barrar quem tem tremor, câmera ruim ou usa leitor de tela é um risco real que a minha versão não cobria.
- "Mostra quem pede" com texto testado do aviso "não identificado" trata o aviso como parte do produto, e não como detalhe.

**Críticas**
- O quadro dele não tem "(nunca) copia a chave" nem "(nunca) aceita senha, SMS ou e-mail como atalho que pule a biometria ou o bloqueio de tela". Ele só veda o SMS na recuperação. O atalho no desbloqueio é por onde o atacante entra [3].
- "Resultado claro de válido ou inválido" não diz o que "válido" garante. Helena define: assinatura confere até a AC Raiz, sem revogação, ligada à chave do aparelho. O verificador leigo não pode ler "é a pessoa certa".
- "Nunca aceita pedido de terceiro para liberar a carteira fora do fluxo do serviço" não dá para conferir no código. Eu o traduzo como "só responde a pedido que chega pelo fluxo de apresentação".

### Helena Vasconcelos (Arquiteta)

**Elogios**
- Pediu que eu dissesse quando a integridade é conferida, e abriu a página do Google com o mesmo achado que eu: o token é decifrado nos servidores do Google [19]. A pergunta era justa, e respondo abaixo.
- Separar o lote para a prova de idade (onde há vedação à correlação, segundo a ANPD [15]) do lote para a identidade no banco dá urgências diferentes ao mesmo item. A leitura jurídica é dela, e o jurídico confirma.
- A definição de "válido" e a nota "não prova que a pessoa diante do verificador é a descrita" protegem o produto de uma promessa que a assinatura não cumpre.

**Críticas**
- "(nunca) chama terceiro a cada apresentação", em termos absolutos, promete mais do que o aparelho cumpre. O app e o nosso servidor podem prometer isso. O que o sistema operacional ou o intermediário de credenciais faz por baixo eu não verifiquei (opinião da minha área).
- A mesma célula traz "só aceita pedido de verificador identificado" e "avisa quando o verificador não está registrado". Se só aceita, não há o que avisar. As duas frases não cabem juntas.
- Ela diz que "privacidade além do mínimo" é a desvinculação forte, que está em "ainda não", e mesmo assim põe o item em 5, acima de usabilidade e compatibilidade. Pelo argumento dela, o item não compra nada agora.

## Resposta às críticas recebidas

- **Aceito, Helena (rodada 2):** a integridade a cada apresentação põe um terceiro no caminho. Já estava na minha versão remontada. Respondo à pergunta dela no ponto 3.
- **Aceito, Caio:** acessibilidade e inclusão faltavam no quadro. Entram como restrição e como critério de lançamento. O aviso "verificador não identificado" ganha texto testado.
- **Aceito, Caio:** a detecção de injeção pode barrar quem usa leitor de tela ou tem tremor. Entra como teste antes de valer, e o caminho alternativo para quem for barrado não pode ser mais fraco (ponto 2).
- **Aceito, Marina:** não bloquear verificador sem identificação até haver cadastro e dono. Cedo o "só aceita" que eu tinha tomado de Helena (ponto 4).
- **Aceito, Marina e Helena:** o lote não é "faz" sem estimativa de custo, dono e teste. Já estava em "ainda não". Acrescento a ordem (prova de idade primeiro) e o parecer jurídico (ponto 5).
- **Aceito, Marina e Caio:** objetivos de Marina, com a medida de compreensão do titular. Aceito "explica em linguagem simples" e "opcionais desmarcados" no quadro.
- **Rejeito em parte, Helena:** compatibilidade em 3. É voto, e cedo a ordem fina. Não aceito que o piso de aparelho simples dependa de ordem: ele vira restrição (ponto 1).
- **Rejeito, Helena:** "(nunca) chama terceiro" em termos absolutos. Aceito a regra para o nosso app e o nosso servidor (ponto 6).
- **Rejeito, Marina:** a fusão de compatibilidade com letramento numa só categoria. O nome precisa manter "compatibilidade e desempenho em aparelho simples" (ponto 1).

## Defesa e negociação

### Inegociáveis

Os três da rodada 2 **permanecem**. Nenhuma fonte nova nem argumento dos colegas mostrou que algum não se sustenta. A crítica de Caio sobre quem fica barrado pela detecção de injeção é tratada dentro do inegociável 2, sem mudá-lo.

1. **Chave presa ao hardware, sem cópia para a nuvem ou para outro aparelho.** (permanece)
   - **Por que:** quem copia a chave não precisa da biometria do titular. O FIDO distingue passkey sincronizada de presa ao aparelho por isso [12]. O hardware seguro é o do Android [3] e o do iPhone [4]. No Android, a chave no hardware se prova por atestação, conferida em servidor de confiança contra a raiz do Google [20].
   - **Importância para o produto:** sem isso a carteira dá a um fraudador uma prova "verdadeira". O custo é refazer o vínculo ao perder o celular [9].
2. **Nenhum caminho alternativo mais fraco que o principal.** Vale para o fallback (SMS, e-mail, PIN fraco) e para o vínculo inicial, que precisa resistir a câmera virtual e vídeo injetado. (permanece)
   - **Por que:** o atacante procura o caminho mais fraco. A injeção no canal de captura é um ataque catalogado [5], e o Butão só reforçou o liveness depois do lançamento [10]. O fallback fraco vem do que vi em pentest (opinião da minha área).
   - **Importância para o produto:** o vínculo inicial é o único momento com o rosto. Se ele for forjado, a ICP-Brasil assina uma identidade falsa.
3. **Funcionar em aparelho simples sem baixar o nível da chave.** Sem biometria forte, vale o bloqueio de tela de força mínima. A chave continua no hardware. (permanece)
   - **Por que:** a visão inclui "celular simples" [1], e as habilidades digitais acompanham o aparelho [13]. Só a biometria Class 3 libera chaves do Keystore [3].
   - **Importância para o produto:** um app que só roda em celular de ponta exclui parte do público e não cumpre a visão.

### Pontos em disputa

**Ponto 1: ordem dos trade-offs, restrições e piso de segurança**
- **Minha resposta:** segurança 8, compatibilidade e desempenho 7, integração por padrões abertos 6, usabilidade 5, privacidade além do mínimo 4, recuperação 3, offline 2, escalabilidade 1. Pisos fora do ranking: chave no hardware, sem atalho fraco, aparelho simples sem baixar a chave.
- **Por que coloquei:** a carteira só vale se a prova não puder ser clonada, e o piso não pode perder uma votação, como a lei não perde.
- **Importância para o produto:** evita trocar a chave no hardware por conforto numa votação.
- **Resposta dos demais:** Marina: segurança 8, integração 7, "inclusão além da lei" 5, lei e mínimo de privacidade fora do ranking. Caio: segurança 7, compatibilidade 5, critérios de lançamento fora do ranking. Helena: segurança 7, interoperabilidade 6, compatibilidade 3.
- **Minha posição:** cedo em parte. Cedo a ordem fina: integração sobe de 4 para 6, e privacidade além do mínimo desce de 6 para 4, pelo argumento de Helena. Não cedo que o piso de segurança entre no ranking (inegociáveis 1, 2 e 3).
- **Proposta que eu assinaria:** a linha de restrições de Marina e Caio, com mais um item, "piso de segurança: chave no hardware sem cópia, nenhum atalho mais fraco, bloqueio de tela de força mínima no celular sem biometria forte". No ranking, segurança no topo e a categoria de aparelho simples com o nome "compatibilidade e desempenho em aparelho simples". O letramento fica no critério de lançamento de Caio. A ordem do resto é preferência, e eu assino a que sair da equalização. **Fechado: assino.**

**Ponto 2: proteção do vínculo inicial e quem a implementa**
- **Minha resposta:** exigir proteção contra câmera virtual e vídeo injetado no vínculo e na renovação.
- **Por que coloquei:** é onde o deepfake por injeção se concentra [5]. O vínculo é a única captura do rosto.
- **Importância para o produto:** protege o selo da ICP-Brasil e a fraude cadastral que o banco compra para reduzir.
- **Resposta dos demais:** Marina: aceita, com exigência ao PSBio onde a captura for dele. Helena: a captura fica com o PSBio ou a AR, e a proteção é deles, com o Dev. Caio: pede teste com quem usa leitor de tela ou tem tremor antes de valer.
- **Minha posição:** cedo em parte. Cedo quem implementa (app ou PSBio) e aceito o teste de Caio. Não cedo que a proteção exista, nem que o caminho para quem for barrado seja mais fraco (inegociável 2).
- **Proposta que eu assinaria:** "exige proteção contra injeção no vínculo e na renovação, no app ou no PSBio, testada contra o ataque catalogado [5] e com quem usa leitor de tela ou tem tremor antes de valer. Quem for barrado segue por vínculo assistido na AR, e não por atalho automático". A pergunta "a captura é no app ou no PSBio?" continua com Helena. **Fechado: assino.**

**Ponto 3: integridade do aparelho, quando conferir**
- **Minha resposta:** no vínculo e na renovação, confere a atestação da chave e a integridade com servidor nosso. Na apresentação, só checagem local, como sinal.
- **Por que coloquei:** no Android, a cadeia de atestação é conferida em servidor de confiança, contra a raiz do Google e a lista de revogação, sem pedir veredito ao Google a cada uso [20]. A página do Play Integrity diz que o token é decifrado nos servidores do Google [19], e por isso não o uso na apresentação.
- **Importância para o produto:** prova que a chave está no hardware (inegociável 1) sem pôr terceiro no caminho de cada uso.
- **Resposta dos demais:** Helena: só no vínculo e na renovação, e pergunta se existe checagem local. Marina: pede que não haja custo por uso para o emissor. Caio não trata.
- **Minha posição:** cedo em parte. Respondo a Helena: não existe, nas fontes que abri, uma verificação do veredito do Google só local [19]. A checagem local de app (root, hooking) é um sinal mais fraco, e eu não testei a sua taxa de acerto. Não cedo a conferência da chave no vínculo.
- **Proposta que eu assinaria:** "no vínculo e na renovação, confere a atestação da chave (Android) e a integridade como sinal. Na apresentação, só checagem local, tratada como sinal, e a proteção por uso é a chave no hardware mais a biometria ou o bloqueio de tela. O risco da checagem local fica registrado, e a medida de quanto ela reduz de fraude vira protótipo". No iPhone, o equivalente eu não abri e fica como pendência de verificação. **Fechado: assino.**

**Ponto 4: verificador identificado**
- **Minha resposta:** na rodada 2, "só aceita pedido de verificador identificado" (tomado de Helena), e avisa quando não está registrado.
- **Por que coloquei:** o nome na tela só vale se o verificador for autenticado (opinião da minha área). A pesquisa prévia lista o registro de verificadores no modelo europeu [16].
- **Importância para o produto:** corta o golpe do pedido falso, que é dor real [17].
- **Resposta dos demais:** Marina: mostra e avisa, sem bloquear até haver cadastro e dono. Caio: mostra e avisa, com texto testado. Helena: aceita "mostra se registrado, avisa se não" e anota que não há governança do cadastro.
- **Minha posição:** cedo. Sem cadastro, bloquear trava o primeiro cliente, e não há inegociável meu no bloqueio. Mantenho um cuidado de aparelho.
- **Proposta que eu assinaria:** "mostra quem pede e avisa quando o verificador não está identificado, e nunca mostra como confirmado um nome que o app não conferiu". Quem mantém o cadastro fica anotado para a governança. **Fechado: assino.**

**Ponto 5: credencial em lote por verificador**
- **Minha resposta:** "(ainda não)", com teste em aparelho de até R$ 1.000 e dono do custo.
- **Por que coloquei:** o lote custa espaço e emissões em aparelho simples (hipótese minha, sem fonte), e prometer sem testar fere o inegociável 3.
- **Importância para o produto:** não prometer um item que pode não rodar no celular do público.
- **Resposta dos demais:** Marina: "ainda não", com teste, custo e quem paga. Helena: "faz" para a prova de idade, condicionado a custo e teste, e "ainda não" para a identidade no banco. Caio: pede medir em celular simples.
- **Minha posição:** cedo em parte. Aceito a ordem de Helena (prova de idade primeiro) e a vedação à correlação como motivo [15], conforme a leitura dela, ainda a confirmar pelo jurídico. Não cedo que o lote seja "faz" antes do teste em aparelho simples (inegociável 3).
- **Proposta que eu assinaria:** "(ainda não) credencial em lote por verificador, primeiro para a prova de idade. Entra quando houver teste em aparelho simples, estimativa de custo com dono e parecer jurídico sobre a vedação à correlação. Se o teste falhar, a prova de idade não promete 'aceita pelo ECA Digital' sem parecer". É o ponto de Helena e o de Marina juntos. **Fechado: assino.** Dependo de Helena e Marina assinarem a mesma redação.

**Ponto 6: promessa de não rastreio e "terceiro a cada uso"**
- **Minha resposta:** "nunca guarda registro de uso fora do aparelho" e "nunca consulta o emissor ou chama terceiro a cada uso".
- **Por que coloquei:** o terceiro no caminho vê cada uso [19]. A promessa de não rastreio precisa dizer quem não rastreia.
- **Importância para o produto:** uma promessa de privacidade que o aparelho não cumpre vira risco para banco e plataforma (opinião da minha área).
- **Resposta dos demais:** Helena: "nunca chama terceiro a cada apresentação" e "não é rastreador: nem o emissor nem o servidor da carteira". Marina e Caio adotaram a frase de Helena. Caio põe "impedir que emissor e serviços, juntos, rastreiem" em "ainda não".
- **Minha posição:** cedo em parte. Assino a frase de Helena sobre quem não rastreia. Não cedo o "nunca" absoluto sobre terceiros: o que o sistema operacional faz por baixo eu não verifiquei.
- **Proposta que eu assinaria:** "(nunca) o app ou o servidor da carteira guarda registro de uso fora do aparelho, consulta o emissor ou chama terceiro a cada uso", mais "não é rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada". Desvinculação forte em "ainda não". Protótipo curto: observar o tráfego do app numa apresentação para ver quem é chamado. **Fechado: assino.**

**Ponto 7: resultado claro para o verificador**
- **Minha resposta:** "faz: dá ao verificador um resultado claro de válido ou inválido".
- **Por que coloquei:** sem confiança do verificador, ele volta a pedir documento e selfie.
- **Importância para o produto:** protege a conversão do banco e a razão de ser do produto.
- **Resposta dos demais:** Caio: propõe. Marina: aceita. Helena: aceita e define "válido".
- **Minha posição:** cedo. É barato no aparelho e não toca inegociável.
- **Proposta que eu assinaria:** "dá ao verificador, inclusive o leigo, um resultado claro. 'Válido' quer dizer: assinatura confere até a AC Raiz, credencial sem revogação e prova ligada à chave do aparelho. Não quer dizer que a pessoa diante do verificador é a descrita". **Fechado: assino.**

### Pontos de acordo

- Carteira de identidade digital no celular, controlada pelo titular, ancorada na ICP-Brasil e em padrões abertos.
- Não é documento oficial nem substituto da CIN, nem emissora de identidade, nem base central de biometria, nem validação facial remota, nem assinador de documentos.
- Foto, selfie e biometria nunca saem do aparelho, e o rosto não é comparado a cada uso.
- Chave presa ao hardware, sem cópia. Recuperação refaz o vínculo inicial, sem SMS ou e-mail. Sem biometria forte, vale o bloqueio de tela de força mínima.
- Pedido separado em obrigatório e opcional, opcionais desmarcados, explicação em linguagem simples. Eu cedo isso sem custo: é da UX.
- Histórico só no aparelho, atrás do desbloqueio e fora de backup.
- Presencial sem internet em "ainda não", pela ISO 18013-5, sem fechar a porta.
- ZKP e desvinculação forte em "ainda não": o hardware só assina com ECDSA P-256 [6].
- Os três objetivos de Marina, com medida. O de Caio sobre compreensão entra na medida do 3.
- Lei, acessibilidade, mínimo de privacidade e critérios de lançamento de Caio fora do ranking. Segurança em primeiro.

## Posição e convergência

- **Cedo:** verificador identificado (só mostra e avisa), ordem fina do ranking, "explica em linguagem simples" e opcionais desmarcados, objetivos de Marina, quem implementa a proteção do vínculo, e a ordem do lote (prova de idade primeiro).
- **Não cedo:** chave no hardware sem cópia, nenhum caminho alternativo mais fraco e aparelho simples sem baixar a chave. Os três ficam como piso, fora do ranking.
- **Mudou da versão atual:** pisos de segurança como restrição; critérios de lançamento de Caio; "só aceita verificador identificado" virou "mostra e avisa"; "chama terceiro" restrito ao nosso app e servidor; lote para a prova de idade primeiro; integração 6 e privacidade além do mínimo 4; objetivo 2 com "a confirmar".
- **Impasses:** nenhum. O ponto 5 só fecha se Helena e Marina assinarem a mesma redação do lote. Se Helena exigir o lote como "faz" antes do teste em aparelho simples, o inegociável 3 meu colide com o inegociável 2 dela.

## Versão remontada

### É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho [1])

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| É | Não é | Faz | Não faz |
|---|---|---|---|
| **Natureza:** carteira de identidade digital no celular [1]; app nativo para Android e iOS; controlada pelo titular [2] | **Natureza:** documento oficial do governo, como a CIN [1]; emissora de identidade, pois quem confirma e emite é a AR, o PSBio e a AC [2]; serviço de validação facial remota [1]; base central de biometria [2]; assinador de documentos | **Guarda e mostra:** guarda credenciais assinadas por emissores da ICP-Brasil [2]; mostra o pedido separado em obrigatório e opcional, em linguagem simples e com os opcionais desmarcados [2]; mostra quem pede e avisa quando o verificador não está identificado, sem mostrar como confirmado um nome que o app não conferiu [16] | **(nunca) Biometria:** envia foto, rosto ou modelo biométrico para fora do aparelho [2]; compara o rosto a cada uso [2] |
| **Segurança:** presa ao hardware seguro do aparelho (TEE ou StrongBox no Android, Secure Enclave no iPhone) [3][4]; testada contra ataque conhecido de app móvel pelo OWASP MASVS [11] | **Segurança:** cópia de chave sincronizada na nuvem, como uma passkey comum [12]; "segurança de slide", sem teste contra root, hooking e injeção [11] | **Destrava e assina:** destrava a chave com biometria forte (Class 3) ou, no celular sem ela, com bloqueio de tela de força mínima [1][3]; assina cada apresentação com a chave do aparelho [3] | **(nunca) Fallback:** aceita senha da conta, SMS ou e-mail como atalho que pule a biometria ou o bloqueio de tela (hipótese da minha área, a partir de achados de pentest) |
| **Alcance:** compatível com celular simples [1][13]; acessível a quem usa leitor de tela [21] | **Alcance:** app só para celular de ponta ou só para quem já domina tecnologia [13] | **Entrega:** entrega só o dado ou a prova necessária (como "maior de 18") [2]; dá ao verificador, inclusive o leigo, um resultado claro de válido ou inválido, onde "válido" não diz que a pessoa diante dele é a descrita | **(nunca) Chave:** copia a chave para outro aparelho ou para a nuvem [2][12] |
| **Padrões:** baseada em padrões abertos de formato e de apresentação (SD-JWT VC ou mdoc) [1][18] | | **Protege o app:** no vínculo inicial e na renovação, exige proteção contra câmera virtual e vídeo injetado (no app ou no PSBio, onde a captura for dele), testada com quem usa leitor de tela ou tem tremor antes de valer, e confere a atestação da chave e a integridade do aparelho como sinal [5][7][10][11][20]; na apresentação, só checagem local, tratada como sinal [19] | **(nunca) Rastro:** o app ou o servidor da carteira guarda registro de uso fora do aparelho, consulta o emissor ou chama terceiro a cada uso [1][19] |
| | | **Para o titular:** guarda o histórico de com quem compartilhou só no aparelho, atrás do desbloqueio e fora de backup (hipótese de proteção contra golpe) [17] | **(ainda não) Presencial:** apresentação presencial sem internet; quando entrar, pela ISO 18013-5 e com a tela do verificador testada [8] |
| | | **Manutenção:** exige refazer o vínculo inicial na troca ou perda do aparelho, com quem não passar na proteção do vínculo seguindo por vínculo assistido na AR [2] | **(ainda não) Privacidade forte:** prova de conhecimento zero e desvinculação forte, porque o hardware só assina com ECDSA P-256 [6]; credencial em lote, uma por verificador, primeiro para a prova de idade, quando houver teste em aparelho simples, estimativa de custo com dono e parecer jurídico sobre a vedação à correlação [15][18][22] |

### Objetivos

1. Dar ao banco uma prova de identidade assinada na ICP-Brasil, que ele possa usar para cumprir a verificação da Res. CMN 4.753 [14], sem guardar documento e selfie. A responsabilidade pela abertura segue com o banco. Medida: conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual [1][5].
2. Dar às plataformas uma prova de idade pensada para atender ao ECA Digital [15], a confirmar pelo negócio e pelo jurídico, sem expor a identidade do usuário. Medida: número de plataformas integradas no primeiro ano, sem integração carteira a carteira.
3. Fazer o verificador receber e guardar menos dado sensível, com o titular escolhendo e entendendo o que entrega [1][2]. Medida: campos recebidos por verificação, comparados ao cadastro atual; quantos de cinco titulares respondem certo a "o que você acabou de compartilhar?".

### Trade-offs

**Restrições, fora do ranking:**
- Lei: LGPD, ECA Digital, Res. CMN 4.753 [14][15]. Acessibilidade: LBI e WCAG [21].
- Mínimo de privacidade: biometria não sai do aparelho, o emissor não é consultado no uso, sem registro de uso fora do aparelho [2].
- Piso de segurança: chave no hardware sem cópia, nenhum caminho alternativo mais fraco e, no celular sem biometria forte, bloqueio de tela de força mínima [3][12].
- Critério de lançamento (inclusão): quem usa leitor de tela, celular de entrada ou tem pouco letramento completa o compartilhamento sozinho, medido com cinco pessoas de um CRAS. O mesmo vale para a tela de consentimento [13].

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança (anti-fraude no vínculo, proteção do app, contra o golpe que chega pela pessoa) [3][5][11][17] | 8 |
| Compatibilidade e desempenho em aparelhos simples [13] | 7 |
| Integração do verificador por padrões abertos [18] | 6 |
| Usabilidade (inclui entender o que se compartilha) | 5 |
| Privacidade além do mínimo (desvinculação entre verificadores) [6] | 4 |
| Facilidade de recuperação após perder o aparelho [9] | 3 |
| Funcionamento offline na apresentação presencial [8] | 2 |
| Escalabilidade do lado do servidor | 1 |

**Por que essa ordem**

- **Segurança em primeiro:** uma carteira que se deixa clonar dá a um fraudador uma prova "verdadeira". O piso fica fora da votação, e o que entra aqui é a defesa além dele, como o golpe que chega pela pessoa [17].
- **Compatibilidade em segundo:** se não roda no celular do público, a melhor tela não adianta [13]. Fica abaixo da segurança porque, no aparelho sem Class 3, aceito o bloqueio de tela, e não aceito abrir mão da chave no hardware [3].
- **Integração em terceiro:** sem verificador, ninguém abre a carteira, e integrar carteira por carteira trava a adoção [18].
- **Privacidade além do mínimo:** o mínimo já é restrição, e o que resta (desvinculação forte) está em "ainda não" [6].
- **Recuperação perde para segurança:** prefiro refazer o vínculo a deixar a chave sair [9]. Hipótese para a UX confirmar: é a troca que mais pesa para o usuário.
- **Offline e escalabilidade por último:** o presencial fica para uma segunda versão [8], e a escalabilidade do servidor está fora da minha área.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Categoria, celular simples, bloqueio de tela, prova assinada, sem consulta ao emissor a cada uso; 60% das tentativas de fraude em bancos (Serasa, que não abri) | Objetivo central, Inegociável 3, Versão remontada |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`), conforme citada nas versões | 2026 | Decisão da equipe | Titular decide; foto e biometria nunca saem; recuperação refaz o vínculo | Versão remontada |
| 3 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Só a Class 3 libera chaves do Keystore | Inegociáveis 1 e 3, Versão remontada |
| 4 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves | Inegociável 1, Versão remontada |
| 5 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Inegociável 2, Ponto 2, Versão remontada |
| 6 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros só aceitam ECDSA P-256 | Pontos de acordo, Versão remontada |
| 7 | [Android Developers, Integrity verdicts](https://developer.android.com/google/play/integrity/verdicts) | 2025-2026 | Pesquisa nova (rodada 1) | O veredito é um sinal entre outros. Documento do fornecedor | Ponto 3, Versão remontada |
| 8 | [Google, In-person Acceptance of Digital Credentials (Offline)](https://developers.google.com/wallet/identity/verify/accepting-ids-from-wallet-offline) e [NIST, Verifiable digital credential presentment](https://www.nist.gov/blogs/cybersecurity-insights/verifiable-digital-credential-presentment) | 2025 | Pesquisa nova e pesquisa prévia | Presencial pela ISO 18013-5, por QR ou NFC e BLE, sem internet. Fala do padrão, e não do custo | Versão remontada |
| 9 | [IT Wallet, Backup and Restore](https://italia.github.io/eid-wallet-it-docs/v0.9.3/en/backup-restore.html) | 2024 | Pesquisa nova (rodada 1) | A carteira italiana prevê backup cifrado, ao contrário da nossa descrição | Inegociável 1, Versão remontada |
| 10 | [Biometric Update 2025b, Bhutan NDI](https://www.biometricupdate.com/202507/bhutan-upgrades-digital-identity-wallet-including-liveness-and-p2p-chat) | 2025 | Pesquisa prévia | O liveness entrou depois do lançamento | Inegociável 2, Versão remontada |
| 11 | [OWASP MASVS](https://github.com/OWASP/owasp-masvs/releases) | 2023-2026 | Pesquisa prévia | Requisitos e testes de segurança do app móvel | Versão remontada |
| 12 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Pesquisa prévia | Flags que distinguem passkey sincronizada de presa ao aparelho | Inegociável 1, Versão remontada |
| 13 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidades digitais acompanham a escolaridade e o aparelho | Inegociável 3, Versão remontada |
| 14 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | Banco precisa verificar a identidade e responde pela abertura. Contexto do objetivo, sem afirmar conformidade: regulação é da área do negócio | Versão remontada |
| 15 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2025-2026 | Pesquisa prévia | Eu não abri. Conforme Marina e Helena, que abriram: cita credenciais verificáveis e ZKP como exemplo, e não obrigação; lista a vedação à rastreabilidade e à correlação entre acessos. Documento preliminar | Ponto 5, Versão remontada |
| 16 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng), conforme as versões de Marina e Helena | 2024-2025 | Pesquisa prévia | Verificador se identifica e registra o uso pretendido. Não abri o texto | Ponto 4, Versão remontada |
| 17 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Ponto 4, Versão remontada |
| 18 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html), conforme a versão de Helena | 2025 | Pesquisa prévia | Formatos e protocolo comuns; emissão em lote quando o emissor a oferece. Não conferi o trecho do lote | Ponto 5, Versão remontada |
| 19 | [Android Developers, Play Integrity: standard requests](https://developer.android.com/google/play/integrity/standard) | 2026 | Pesquisa nova (rodada 2) | "You must decrypt the integrity token on Google's servers." A página não descreve verificação só local | Pontos 3 e 6, Versão remontada |
| 20 | [Android Developers, Verify hardware-backed key pairs with key attestation](https://developer.android.com/privacy-and-security/security-key-attestation) | 2026 | Pesquisa nova (aberta nesta rodada) | A cadeia de atestação é enviada a um servidor de confiança, e não validada no aparelho. O servidor confere a raiz do Google, o nível de segurança (TEE ou StrongBox) e a lista de revogação. A página não trata da apresentação nem do iPhone | Inegociável 1, Ponto 3, Versão remontada |
| 21 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63, conforme Marina e Caio | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país. Não abri | Versão remontada |
| 22 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online), conforme Helena e Marina | 2025 | Pesquisa prévia | Prova de idade em lote, de uso único. Não abri | Ponto 5, Versão remontada |

Pesquisa nova nesta rodada: só a fonte 20. Ela sustenta que a chave no hardware se prova em servidor de confiança, no vínculo e na renovação, sem veredito do Google por uso. Não prova que a checagem local na apresentação reduz fraude, e isso fica para protótipo. Não abri as fontes que só Marina, Caio e Helena citam (Serasa, Freshfields, AEPD, RWC 2025, ANPD, WCAG, Comissão Europeia, EUR-Lex), e os argumentos que dependem delas estão marcados como opinião da minha área ou como "conforme".
