# Atividade 3: Personas, crítica da rodada 3

Registro de Rafael Takahashi Moura, Desenvolvedor Mobile (pilar técnico). Rodada 3 de 3, a última.

Nesta rodada li só os arquivos da entrada e não reabri os links externos. Conferi se cada número é usado para o que a fonte diz, segundo a descrição que o próprio autor dá dela. O que vem de registro de colega e não foi reaberto está marcado em `## Fontes consultadas`.

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- Todos os titulares dizem agora que aparelho têm e o que destrava a chave, com força mínima no bloqueio. O meu inegociável 1 está na versão dela.
- A Bia ganhou "entender o que acabou de entregar, mesmo aceitando rápido" [2]. É a medida do objetivo 3, e eu a adoto.
- Decidiu o escopo da Sandra como persona de apoio. O escopo é da área dela, e isso fecha o ponto.

**Críticas**

- A Bia tem "biometria forte, que destrava a chave no hardware" [2]. A biometria só autoriza o uso da chave dentro do hardware, e só se for Class 3 ou Face ID [7][22]. Biometria fraca não autoriza nada.
- A Paula pede só "saber o que o 'válido' garante". Falta o que ele não garante: que quem segura o celular é o titular [2]. É onde entra quem conhece o PIN, o meu inegociável 2.
- A Sandra não traz a proteção contra câmera virtual e vídeo injetado nas necessidades [19]. É uma das três que a Helena pede para registrar.

### Caio Brandão (UX Researcher)

**Elogios**

- A Dona Cida precisa "que nada saia sem a confirmação dela, e não de quem segura o celular" [2]. É o meu inegociável 2 escrito como necessidade. Adoto.
- A Paula traz o que "válido" garante e o que não garante [2]. É a versão mais completa dos verificadores.
- As hipóteses dizem como testar (H4, H6, H8). Viram o plano do protótipo com aparelhos de entrada.

**Críticas**

- O Beto não diz o que destrava a chave. Só "prefere a digital" (H11). Sem dizer se a digital é Class 3, o fluxo de desbloqueio dele fica indefinido [7].
- Pergunta, e não crítica: a Bia tem "uns 25 anos", e o dado que a descreve é de 16 a 24 anos [5]. Esse recorte cobre a persona, ou a idade ou o dado precisam mudar? O recorte de público é da sua área, e eu sigo o que você decidir.
- Cedeu o nome para Beto quando Marina, Helena e eu já usávamos Lia. O conjunto ficou cruzado: três versões dizem Lia, e só a dele diz Beto.

### Helena Vasconcelos (Arquiteta)

**Elogios**

- A Bia tem a "chave que só é usada dentro do hardware, depois da biometria dela" [7]. É a frase certa, e é o que eu pedi à Marina.
- A Paula pensa "e se o adolescente usar o celular de um adulto?". Mostra na persona o que "válido" não garante. Adoto.
- Mudou o inegociável 3 para as necessidades, e não para a forma. Isso permite fechar a Sandra.

**Críticas**

- O Edvaldo ainda usa 87% da TIC 2025 [36], e as outras três versões usam 86% da TIC 2024 [4]. Na rodada 2, todos cederam para a 2024.
- A Sandra continua nas Hipóteses, e não como persona de apoio. A PO decidiu o escopo na rodada 2, e as três necessidades da Helena cabem na persona.
- O Gerente do funil não traz a medida do objetivo 1: conversão e fraude comparadas ao fluxo atual [2]. A Marina já tinha apontado.

## Resposta às críticas recebidas

- **A dor da Bia é uma estatística de crime (Caio):** aceito. A dor passa a ser o medo de golpe, e o número dos estelionatos vai para "o que eu vejo".
- **A Res. CMN 4.753 não diz que o Edvaldo quer abrir conta sem agência (Caio):** aceito. A norma trata da obrigação do banco [17]. A necessidade fica como hipótese.
- **Os verificadores não dizem o que "válido" não garante (Helena):** aceito. A minha versão dizia "o que garante e o que não garante", sem detalhar. Agora as duas personas dizem as duas metades.
- **"Lia do checkout", força mínima do Edvaldo e recuperar "depressa" (Marina, Helena):** já resolvidos na rodada 2.

## Defesa e negociação

### Inegociáveis

Os três permanecem, sem mudança. Nenhum argumento novo mostrou que não se sustentam, e os três já estão, em parte ou no todo, nas quatro versões.

1. **O que é:** cada persona titular diz que aparelho tem e o que destrava a chave nele (biometria Class 3, Face ID ou bloqueio de tela de força mínima).
   **Por que:** só a biometria Class 3 libera chaves do Keystore. Sem ela, quem libera é o bloqueio de tela [7][8]. O piso exige força mínima nesse bloqueio [2]. O aparelho abaixo de R$ 1.200 é 40% das vendas [6].
   **Importância para o produto:** o desbloqueio e o piso de segurança mudam por aparelho. Sem isso na persona, o time desenha só para o celular de ponta.
2. **O que é:** as personas de baixa maturidade mostram que quem ajuda, ou quem divide o celular, pode conhecer o bloqueio que protege a chave.
   **Por que:** o produto promete que o titular confirma no próprio aparelho [1][2]. Se outra pessoa sabe o PIN, "o titular confirmou" pode ser outra pessoa. Opinião da minha área; o comportamento é hipótese.
   **Importância para o produto:** sem isso, a modelagem de ameaças esquece o ataque mais provável no público do critério de lançamento.
3. **O que é:** a persona de alta maturidade mostra o roubo ou a troca de aparelho e a expectativa de "voltar pelo backup", em choque com a chave que nunca é copiada.
   **Por que:** a chave nunca vai para a nuvem, e a recuperação refaz o vínculo [2]. Passkey sincronizada e chave presa ao aparelho são coisas diferentes [30]. Cerca de 917 mil celulares foram roubados ou furtados em 2024 [9].
   **Importância para o produto:** é a dor que mais vai gerar reclamação e pressão para afrouxar o piso. Tem de estar na persona desde já.

### Pontos em disputa

**P1. O que destrava a chave da persona de leitor de tela e da titular de alta maturidade**

- **Ponto:** o Beto do Caio não diz o que destrava a chave, e a Bia da Marina diz só "biometria forte".
- **Minha resposta:** Lia com "Android intermediário com digital Class 3 (hipótese)"; Bia com "biometria Class 3 ou Face ID".
- **Por que coloquei:** com Class 3 ou Face ID, a biometria autoriza o uso da chave dentro do hardware. Com biometria fraca, quem libera é o bloqueio de tela [7][8][22].
- **Importância para o produto:** define se o fluxo de desbloqueio da Lia depende de ver a tela, e o que o app faz quando a digital não é Class 3.
- **Resposta dos demais:** Helena traz nas quatro titulares. Caio aceitou o ponto na rodada 2, mas o Beto ficou sem. Marina traz em todas, sem a classe na Bia.
- **Minha posição:** não cedo (inegociável 1).
- **Proposta que eu assinaria:** a frase da Helena na Lia ("digital Class 3, que autoriza o uso da chave no hardware", hipótese) e na Bia ("Class 3 ou Face ID, que autoriza o uso da chave dentro do hardware"). Ninguém se opôs ao conteúdo, e por isso o ponto fecha em convergência.

**P2. Nome da persona de leitor de tela**

- **Ponto:** Lia ou Beto.
- **Minha resposta:** Lia.
- **Por que coloquei:** é o nome que três versões usam.
- **Importância para o produto:** nenhuma. É preferência.
- **Resposta dos demais:** Marina e Helena usam Lia. Caio cedeu para Beto e disse que o nome é preferência.
- **Minha posição:** cedo, para o nome que o facilitador escolher.
- **Proposta que eu assinaria:** Lia do leitor de tela, que é o nome da maioria.

**P3. Sandra da AR**

- **Ponto:** persona de apoio (Marina, Caio e eu) ou parceira nas Hipóteses (Helena).
- **Minha resposta:** persona de apoio, parceira e não usuária.
- **Por que coloquei:** é quem confere a atestação da chave e enfrenta o vídeo injetado no vínculo [2][19][29].
- **Importância para o produto:** sem ela, a rota assistida da atividade 2 não tem quem a opere.
- **Resposta dos demais:** Marina, como PO, decidiu que ela entra. Caio assina. Helena aceita a forma que a PO escolher, desde que fiquem as três necessidades.
- **Minha posição:** cedo em parte. A forma é da PO. Mantenho as necessidades técnicas.
- **Proposta que eu assinaria:** Sandra como persona de apoio, fora do conjunto de titulares e verificadores, com as três necessidades da Helena: procedimento para quem usa leitor de tela ou tem tremor, proteção contra câmera virtual e vídeo injetado, e atestação da chave conferida no vínculo [2][19][29].

**P4. Edição da TIC Domicílios**

- **Ponto:** TIC 2024 (Marina, Caio e eu) ou TIC 2025 (Helena, no Edvaldo).
- **Minha resposta:** TIC 2024.
- **Por que coloquei:** está na pesquisa prévia, e três versões a usam.
- **Importância para o produto:** pouca. A diferença é de 86% para 87%.
- **Resposta dos demais:** Marina deixou a escolha com a UX Researcher, e o Caio escolheu a 2024. A Helena não respondeu ao ponto.
- **Minha posição:** cedo, para o que a UX Researcher escolheu.
- **Proposta que eu assinaria:** TIC 2024 em todo o conjunto [4][5].

**P5. Dado de transações bancárias em persona titular**

- **Ponto:** a Bia da Marina ainda traz "78% das transações bancárias" [34].
- **Minha resposta:** não usar em persona titular.
- **Por que coloquei:** a fonte mede transações, e não pessoas [33][34].
- **Importância para o produto:** persona com número errado leva a decisão errada sobre quem já está no app do banco.
- **Resposta dos demais:** Helena e Caio tiraram. Marina tirou da Lia e manteve na Bia, escrito como dado de transações: "faz transações pelo celular, por onde passam 78% das transações".
- **Minha posição:** cedo. Escrito assim, o número já não é atribuído a pessoas, e o ponto não toca inegociável meu.
- **Proposta que eu assinaria:** a frase da Marina, se ela quiser manter, ou o dado no Gerente do funil. As duas servem.

**P6. O que "válido" garante e não garante, nas duas personas de verificador**

- **Ponto:** detalhar as duas metades nas duas personas, ou só "o que garante".
- **Minha resposta:** as duas metades, detalhadas.
- **Por que coloquei:** "válido" quer dizer assinatura conferida até a AC Raiz, credencial não revogada e prova ligada à chave do aparelho, e não que a pessoa diante dele é o titular [2].
- **Importância para o produto:** se o PIN é conhecido por outra pessoa, a prova sai válida e quem confirmou não é o titular. O verificador precisa saber disso para decidir a fraude ou a idade.
- **Resposta dos demais:** é inegociável da Helena. Caio traz nas duas. Marina traz só no Gerente do funil.
- **Minha posição:** cedo. Adoto a proposta da Helena, que também protege o meu inegociável 2.
- **Proposta que eu assinaria:** a da Helena, nas duas personas: "saber o que 'válido' garante (assinatura até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e o que não garante (que quem segura o celular é o titular)".

**P7. Idade da titular de alta maturidade**

- **Ponto:** Bia de uns 25 (Caio), uns 28 (Helena e eu) ou adulta jovem (Marina).
- **Minha resposta:** na rodada 2, uns 28, sem fonte de idade.
- **Por que coloquei:** era hipótese.
- **Importância para o produto:** pouca. Só importa que o dado citado cubra a idade.
- **Resposta dos demais:** Marina deixa a idade com a UX Researcher, se ela tiver fonte. Helena apontou que o dado de Caio é de 16 a 24 anos.
- **Minha posição:** cedo.
- **Proposta que eu assinaria:** Bia de uns 24 anos, dentro do recorte de 16 a 24 anos do dado do Caio [5].

**P8. Medida do objetivo 1 no Gerente do funil**

- **Ponto:** o Gerente traz a conversão e a fraude comparadas ao fluxo atual.
- **Minha resposta:** não trazia nas necessidades.
- **Por que coloquei:** foquei nas necessidades de integração.
- **Importância para o produto:** é o número que o banco vai cobrar no piloto, e o protótipo técnico tem de medi-lo [2].
- **Resposta dos demais:** Marina traz e pediu à Helena. Caio traz nos ganhos.
- **Minha posição:** cedo. A falha era minha.
- **Proposta que eu assinaria:** a da Marina: "conversão e fraude comparadas ao fluxo atual" nas necessidades do Gerente.

### Pontos de acordo

- Quatro titulares: a idosa de 60 anos ou mais, o trabalhador com celular de entrada, a pessoa cega com leitor de tela e a titular de alta maturidade.
- Dois verificadores, o Gerente do funil e a Paula da plataforma, que decidem e trazem as necessidades técnicas.
- No celular sem biometria Class 3, bloqueio de tela de força mínima, com explicação simples quando for preciso trocá-lo. A troca do PIN curto é dor.
- Quem ajuda ou divide o celular pode conhecer o PIN: hipótese para a modelagem de ameaças e para o teste do CRAS.
- Troca, perda e roubo se resolvem por novo vínculo. O backup é fala e hipótese, e nunca necessidade [2].
- Verificadores integram uma vez, por padrão aberto, e conferem a revogação sem consultar o emissor [2][35].
- A maioria aceita tudo na tela de consentimento [21].
- Ficam fora o fraudador, o adolescente e o verificador presencial [2].

## Posição e convergência

- **Não cedo:** o que destrava a chave em cada titular (P1), o PIN conhecido por quem ajuda e o roubo contra a chave nunca copiada. Os três estão nas versões dos colegas, e o P1 fecha com a frase da Helena.
- **Cedo:** o nome Lia, a Sandra na forma que a PO decidiu, a TIC 2024, o dado de transações na frase da Marina, o "válido" da Helena, a Bia com 24 anos e a medida do objetivo 1 no Gerente.
- **O que mudou:** a dor da Bia virou medo de golpe; a necessidade de conta sem agência do Edvaldo virou hipótese; a Dona Cida ganhou "que nada saia sem a confirmação dela"; a Bia ganhou "entender o que entregou" e 24 anos; os verificadores ganharam as duas metades do "válido"; o Gerente ganhou a medida do objetivo 1; a Paula ganhou o adolescente com o celular de um adulto.
- **Impasses:** nenhum. Todos os pontos fecham em convergência. Os pontos de nome, forma e edição da fonte dependem só de que a versão final siga a maioria, e nenhum toca um inegociável meu ou de colega.

## Versão remontada

### Persona: Dona Cida do pré-pago

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Dona Cida do pré-pago. Senhora de 60 e poucos anos, de óculos para perto, com um Android de entrada numa capinha de carteira. Recebe o benefício pelo banco e chama a neta quando o app "pede coisa nova" (hipótese) |
| Perfil | 60 anos ou mais: 80% dos usuários dessa faixa só acessam pelo celular [4]. Classe DE, com pré-pago, como 69% da classe [4]. Habilidade digital limitada, que acompanha escolaridade e aparelho [4]. Android de entrada, talvez sem Class 3: destrava com bloqueio de tela de força mínima [2][8]. A deficiência passa de 10% a partir dos 55 anos; pode ter tremor [10] |
| Comportamento | Desconfia de link e de ligação: 82% dos idosos do estado de São Paulo já tiveram tentativa de golpe [24]. A neta faz os cadastros e conhece o PIN (hipótese). Usa PIN curto ou padrão simples (hipótese). Aceita o que a tela pede [21] |
| Necessidades | Saber, em palavras simples, o que sai e para quem [2]. Certeza de que o pedido é verdadeiro [2]. Que nada saia sem a confirmação dela, e não de quem segura o celular [2]. Botões grandes e tempo para tocar [11]. Explicação simples se precisar trocar o PIN curto [2]. Vínculo assistido na AR quando a captura falha [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Notícia de conta aberta em nome de idoso: 12% dos idosos paulistas sofreram abertura de conta ou empréstimo fraudulento [24]. Mensagens de golpe [20] |
| O que eu ouço | "Não passa os seus dados para ninguém." "Deixa que eu faço pra você" (hipótese) |
| O que eu penso | "É praticamente impossível se proteger", como 68% dos idosos paulistas [24]. "Se eu apertar errado, perco o meu dinheiro" (hipótese) |
| O que eu falo | "Isso é do banco ou é golpe?" "Faz para mim?" (hipótese) |
| Dores | Golpe e conta aberta no próprio nome [24]. A neta conhece o bloqueio que protege a chave e pode confirmar por ela (hipótese). Ter de trocar o PIN curto (hipótese). Não entender o que autorizou [21] |
| Ganhos | Fazer sozinha, critério de lançamento [2]. Aprender com apoio presencial, como na capacitação do Butão [23]. Entregar só o necessário [1] |

### Persona: Edvaldo do celular de entrada

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Edvaldo do celular de entrada. Homem de uns 40 anos, faz entregas e bicos, com um Android barato de tela trincada e memória sempre cheia (hipótese) |
| Perfil | Classe DE, em que 86% só acessam a internet pelo celular [4]. Aparelho abaixo de R$ 1.200, faixa de 40% das vendas em 2025 [6]. Pode não ter biometria Class 3; aí destrava com bloqueio de tela de força mínima [2][7][8]. Pré-pago [4]. Trabalho informal (hipótese) |
| Comportamento | Usa o Wi-Fi de casa ou de vizinho, como 37% da classe DE [5]. Apaga apps para liberar espaço (hipótese). Empresta o celular a quem mora com ele, que conhece o PIN (hipótese). Aceita o que o cadastro pede [21] |
| Necessidades | Abrir conta sem ir à agência (hipótese). App leve, que rode com memória cheia e dados fracos (hipótese). Destravar com o bloqueio do próprio celular, com força mínima e explicação simples se precisar trocá-lo [2][8]. Que nada saia sem a confirmação dele [2]. Não ter o nome usado em fraude [13] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Aviso de "armazenamento cheio" (hipótese). Cadastros com foto do documento e selfie, alvo de fraude com foto sobreposta [13] |
| O que eu ouço | "Baixa esse app, que abre conta na hora" (hipótese). Amigos com conta aberta no nome: os desbancarizados são o alvo principal da fraude de documento [13] |
| O que eu penso | "Meu celular não aguenta mais um app." "Se pedir muita coisa, eu desisto" (hipótese) |
| O que eu falo | "A câmera não foca." "Por que precisa disso tudo?" (hipótese) |
| Dores | App que trava no aparelho barato (hipótese). Golpe com dados pessoais: 32% tiveram tentativa e 20% foram vítimas [12]. Quem usa o celular dele e sabe o PIN pode confirmar por ele (hipótese). Trocar um PIN curto por um mais forte (hipótese). Cadastro que reprova sem explicar (hipótese) |
| Ganhos | Fazer sozinho, no celular simples [2]. Reusar a mesma prova em outro banco [1]. Conta aberta no mesmo dia (hipótese) |

### Persona: Lia do leitor de tela

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lia do leitor de tela. Mulher de uns 30 anos, cega, com Android intermediário, leitor de tela e fone de um lado só. Navega por gestos, com a voz em alta velocidade (hipótese) |
| Perfil | Uma dos 7,9 milhões de brasileiros com dificuldade de enxergar [10]. Maturidade alta com tecnologia assistiva e pouca tolerância a tela inacessível (hipótese). Android intermediário com digital Class 3 (hipótese), que autoriza o uso da chave no hardware [7]. Amparada pela LBI e pela WCAG [11] |
| Comportamento | Desiste de app com botão sem rótulo (hipótese). Prefere a digital ao rosto para desbloquear (hipótese). Evita app que muda o layout a cada versão (hipótese) |
| Necessidades | Tela lida em ordem e botões com nome [11]. Ouvir, antes de confirmar, quem pede, o que sai e o que é opcional [2]. Captura do rosto guiada por voz, com proteção contra vídeo injetado testada com leitor de tela, ou vínculo assistido na AR [2][19]. Desbloqueio que não dependa de ver a tela [7] |

| Área | Conteúdo |
|---|---|
| O que eu vejo (percebo) | Botões que o leitor chama só de "botão". Selfie que pede "centralize o rosto" (hipótese) |
| O que eu ouço | Siglas lidas sem sentido. "Para sua segurança, vá a uma agência" (hipótese) |
| O que eu penso | "A câmera não me acha, e o app vai achar que eu sou fraude" (hipótese) |
| O que eu falo | "Se não funciona com leitor de tela, não funciona para mim" (hipótese) |
| Dores | Liveness feito para quem enxerga: a proteção contra injeção é necessária [19], mas tem de ser testada com esse público [2]. Depender de terceiro numa etapa de segurança (hipótese). Tela com tempo curto (hipótese) |
| Ganhos | Fazer sozinha o vínculo e o compartilhamento, critério de lançamento [2]. Destravar pela digital sem olhar para a tela [7] |

### Persona: Bia do app de banco

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Bia do app de banco. Cerca de 24 anos, analista num escritório de capital, com celular de ponta sempre na mão. Troca de aparelho a cada dois ou três anos (hipótese) |
| Perfil | De 16 a 24 anos, 47% acessam só pelo celular [5]. Maturidade digital alta, com conta em mais de um banco (hipótese). Celular com biometria Class 3 ou Face ID, que autoriza o uso da chave dentro do hardware [7][22]. Preço médio dos celulares de R$ 2.557 em 2025 [6]. Cerca de 917 mil celulares roubados ou furtados em 2024 [9] |
| Comportamento | Abre e compara contas pelo app (hipótese). Passa por prova de idade, que hoje pede sobretudo documento com foto [25]. Aceita tudo na tela de consentimento [21]. Faz backup de tudo e espera a carteira de volta no aparelho novo (hipótese) |
| Necessidades | Abrir conta e provar a idade em poucos toques (hipótese). Entender o que acabou de entregar, mesmo aceitando rápido [2]. Voltar a usar a carteira no celular novo ou após roubo por novo vínculo, com passo a passo claro [2]. Saber o que cada serviço recebeu, no histórico do aparelho [2]. Que quem roubar o celular não use a carteira sem o bloqueio dela [7] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Notícias de roubo de celular e de estelionato, que passou de 426.799 casos em 2018 para 2.166.552 em 2024 [9]. Selfie e foto de documento em quase todo cadastro [13][25] |
| O que eu ouço | "Faz backup que você não perde nada" (hipótese). Colegas falando de deepfake que engana a validação facial [14] |
| O que eu penso | "Se roubarem o celular, levam a minha identidade junto?" "Por que tenho de refazer tudo no aparelho novo?" (hipótese) |
| O que eu falo | "Não dá para sincronizar como a passkey?" [30] "Aceita logo, senão não abre" (hipótese) |
| Dores | Refazer o vínculo na troca de aparelho e na recuperação [2]. Medo de golpe e de perder a identidade com o celular: jovens de 16 a 29 anos são 27% das vítimas de golpe digital [37]. Mandar documento e selfie a cada serviço [25] |
| Ganhos | Abrir conta ou provar a idade com um toque e a biometria. Chave que só é usada dentro do hardware, depois da biometria dela [7][22]. Menos dados espalhados pelas empresas [1] |

### Persona: Gerente do funil

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Gerente do funil. Gerente de onboarding digital de um banco de varejo, entre o painel de conversão, a prevenção à fraude e os prazos de conformidade, com o time técnico de integração ao lado (hipótese) |
| Perfil | Banco grande, maduro mas preso a legado e a conformidade. Domina KYC e conhece pouco de credenciais verificáveis [3]. O banco responde pela verificação de identidade da Res. CMN 4.753 [17]. Decide a compra (hipótese) |
| Comportamento | Mede tudo pelo funil, com conversão e fraude [3]. Compra de fornecedor a captura de documento e selfie (hipótese). Pede documentação e ambiente de teste antes do piloto (hipótese) |
| Necessidades | Menos fraude cadastral: 60% das tentativas miram bancos [31]. Prova que sirva à Res. CMN 4.753 sem guardar documento e selfie [2][17]. Integrar uma vez, por padrão aberto [15][16]. Conferir a revogação sem consultar o emissor a cada uso [2][35]. Saber o que "válido" garante (assinatura até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e o que não garante (que quem segura o celular é o titular) [2]. Conversão e fraude comparadas ao fluxo atual [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Foto sobreposta [13] e deepfake contra a selfie [14]. Bancos do Butão abrindo conta remota com a carteira [32] |
| O que eu ouço | O jurídico: "quem responde se a conta for fraudulenta?" [17]. "Cada carteira nova é uma integração nova" [15] |
| O que eu penso | "Quantos clientes já têm essa carteira?" (hipótese). "Uma prova válida diz que quem está do outro lado é o dono?" [2] |
| O que eu falo | "O Banco Central aceita isso como verificação?" [17] "Tem SDK e ambiente de teste?" (hipótese) |
| Dores | Custo de integrar cada carteira e cada emissor [15]. Responsabilidade regulatória [3][17]. Guardar biometria, dado sensível [1] |
| Ganhos | Menos fraude e mais conversão [3]. Menos dado sensível guardado [2]. Estar entre os primeiros, como os bancos do Butão [32] |

### Persona: Paula da plataforma

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Paula da plataforma. Gerente de produto de uma plataforma online de jogos, conteúdo ou comércio, entre o prazo do ECA Digital e a meta de conversão (hipótese) |
| Perfil | Plataforma grande, de maturidade alta. Conhece a obrigação e pouco de ZKP [3]. Sem autodeclaração de idade, sob multa de até 10% do faturamento [18]. Só precisa saber se o usuário é maior de idade [1][27]. Decide o método com o jurídico (hipótese) |
| Comportamento | Escolhe o método de menor atrito que cumpra a lei [3]. Hoje, 11 de 25 serviços terceirizam a aferição e 21 não aferem no cadastro [25]. Acompanha as orientações preliminares da ANPD [26] |
| Necessidades | Receber só o "maior de 18", sem identidade e sem rastreio [26][27]. Integrar uma vez, por padrão aberto [15][16]. Conferir a revogação sem consultar o emissor a cada uso [2][35]. Saber o que "válido" garante (assinatura até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e o que não garante (que quem segura o celular é o titular) [2]. Outro método para quem não tem a carteira (hipótese) |

| Área | Conteúdo |
|---|---|
| O que eu vejo | A lei em vigor, com multa [18]. O modelo europeu de prova de idade sem expor a identidade [27] |
| O que eu ouço | O jurídico pede uma checagem "confiável" [26]. O time de crescimento teme perder usuários [3] |
| O que eu penso | "Quantos usuários têm a carteira?" (hipótese). "Se eu guardar a selfie, viro alvo da ANPD" [26]. "E se o adolescente usar o celular desbloqueado de um adulto?" (hipótese) |
| O que eu falo | "Quanto custa por verificação?" "Funciona no app e na web?" (hipótese) |
| Dores | Multa e perda de usuários [3][18]. Regra ainda preliminar [26]. Manter vários métodos (hipótese) |
| Ganhos | Cumprir a lei com menos atrito [3]. Mostrar ao regulador que coleta menos dados [26] |

### Persona: Sandra da AR (persona de apoio, parceira e não usuária)

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Sandra da AR. Agente de registro de uma Autoridade de Registro da ICP-Brasil, no balcão e por videoconferência (hipótese) |
| Perfil | Faz o vínculo inicial com coleta biométrica para o PSBio, pelas regras do ITI [28]. Recebe quem foi barrado na checagem automática [2]. Não usa a carteira: a AR confirma e emite [2] |
| Comportamento | Segue o procedimento à risca, porque é auditada (hipótese). Desconfia de imagem em vídeo (hipótese) [19] |
| Necessidades | Procedimento claro para o vínculo assistido, inclusive de quem usa leitor de tela ou tem tremor [2]. Saber que a chave está no hardware do aparelho, pela atestação conferida no vínculo [29]. Proteção contra câmera virtual e vídeo injetado [19]. Capacidade para a fila de quem a checagem barra (hipótese) |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Fraude de documento e deepfake no cadastro [13][14] |
| O que eu ouço | "Vim aqui porque o app não me reconheceu" (hipótese) |
| O que eu penso | "Se eu aprovar um fraudador, a AR responde na auditoria" (hipótese) |
| O que eu falo | "Preciso conferir o documento original e coletar a biometria" [28] |
| Dores | Fila de barrados (hipótese). Vídeo injetado no canal de captura [19]. Celular que não passa na atestação e precisa de outro caminho (hipótese) |
| Ganhos | Vínculo feito uma vez, sem refazer a cada uso [1]. Trilha de auditoria do que conferiu (hipótese) |

### Hipóteses

- Idade, ocupação, renda, cidade, aparência e falas sem número de fonte são imaginadas. Precisam de revisão com pesquisa com usuários.
- Dona Cida e Edvaldo usam PIN curto ou padrão simples e têm aparelho sem Class 3. Não há dado público de quantos aparelhos de entrada têm Class 3. Medir num protótipo, com aparelhos de entrada, quantos têm e que força de bloqueio as pessoas usam.
- A neta de Dona Cida e quem mora com Edvaldo conhecem o PIN. "O titular confirmou" pode ser outra pessoa; entra na modelagem de ameaças e no teste do CRAS.
- O app cabe e roda num aparelho de entrada com memória cheia e dados fracos. Ainda não medimos o tamanho do app nem o tempo de assinatura no hardware desses aparelhos.
- Edvaldo quer abrir conta sem ir à agência. A Res. CMN 4.753 trata da obrigação do banco, e não do desejo dele; confirmar em entrevistas com trabalhadores informais.
- Lia tem digital Class 3, prefere a digital e não consegue enquadrar o rosto. Testar com cinco usuários de leitor de tela, como já decidido [2].
- Bia espera a carteira de volta pelo backup. Isso choca com a chave nunca copiada [2]; a recuperação precisa de texto e fluxo testados.
- Gerente do funil decide a compra e pede ambiente de teste; Paula decide com o jurídico e precisa de outro método para quem não tem a carteira. Confirmar em entrevistas com bancos e plataformas.
- Paula teme o adolescente com o celular desbloqueado de um adulto. Decorre do que "válido" não garante [2]; confirmar em entrevistas com plataformas.
- Sandra atende por vídeo, vê fila de barrados e precisa de capacidade para ela. Quem paga o vínculo assistido fica com a PO.
- Os dados de Dona Cida sobre golpe são do estado de São Paulo [24] e valem como indicação, e não como número nacional.
- Ficam fora: o fraudador, que aparece nas dores (PIN conhecido, celular roubado, vídeo injetado); o adolescente; e o verificador presencial, que depende da apresentação sem internet, "ainda não" [2].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Os dois clientes, titular que confirma no aparelho, menos dado sensível guardado | Inegociável 2, personas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Piso de segurança com força mínima do bloqueio, chave nunca copiada, recuperação por novo vínculo, revogação sem consultar o emissor, significado de "válido", vínculo assistido, critério de lançamento, medidas dos objetivos | Todo o registro |
| 3 | Pesquisa prévia, seção 3 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Banco valoriza fraude e conversão; plataforma, atrito e conformidade; titular teme golpe e perder o celular | Verificadores |
| 4 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia (números das versões de Marina e Caio, não reabertos) | Habilidade digital acompanha escolaridade e aparelho; 80% dos 60+ e 86% da DE só pelo celular; 69% da DE no pré-pago | Crítica a Helena, P4, Dona Cida, Edvaldo |
| 5 | [Cetic.br, TIC Domicílios 2024, principais resultados](https://cetic.br/media/analises/tic_domicilios_2024_principais_resultados.pdf) | 2024 | Pesquisa nova (versão de Caio, não reaberta) | 37% da classe DE só no Wi-Fi; 47% de 16 a 24 anos só pelo celular | Crítica a Caio, P4, P7, Edvaldo, Bia |
| 6 | [Canaltech, preço médio dos celulares (IDC e Omdia)](https://canaltech.com.br/smartphone/preco-medio-dos-celulares-subiu-88-em-um-ano-no-brasil-aponta-idc/) | 2025 | Pesquisa nova (rodada 1) | Preço médio de R$ 2.557; abaixo de R$ 1.200 com 40% das vendas | Inegociável 1, Edvaldo, Bia |
| 7 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Só a biometria Class 3 libera chaves do Keystore; a chave fica no hardware | Críticas a Marina e Caio, elogio a Helena, inegociável 1, P1, Edvaldo, Lia, Bia |
| 8 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Sem biometria forte, o bloqueio de tela libera a chave | Inegociável 1, P1, Dona Cida, Edvaldo |
| 9 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Pesquisa nova (rodada 1) | Cerca de 917 mil celulares roubados ou furtados em 2024; alta dos estelionatos | Inegociável 3, Bia |
| 10 | [Agência Brasil, 14,4 milhões de pessoas com deficiência (Censo 2022)](https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2025-05/brasil-tem-144-milhoes-de-pessoas-com-deficiencia) | 2025 | Pesquisa nova (rodada 1) | 7,9 milhões com dificuldade de enxergar; deficiência acima de 10% a partir dos 55 anos | Dona Cida, Lia |
| 11 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps | Dona Cida, Lia |
| 12 | [Cetic.br, Privacidade e Proteção de Dados Pessoais 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais; 20% foram vítimas | Edvaldo |
| 13 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Fraude de documento com foto sobreposta; desbancarizados como alvo principal | Edvaldo, Bia, Gerente do funil, Sandra |
| 14 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Bia, Gerente do funil, Sandra |
| 15 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Verificadores |
| 16 | [OpenID Foundation, HAIP 1.0 Final](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | Verificadores |
| 17 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Resposta às críticas, Gerente do funil, Hipóteses |
| 18 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Autodeclaração não basta; multa de até 10% do faturamento | Paula |
| 19 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Crítica a Marina, P3, Lia, Sandra |
| 20 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público | Dona Cida |
| 21 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Acordos, Dona Cida, Edvaldo, Bia |
| 22 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves | Crítica a Marina, P1, Bia |
| 23 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | Capacitação dos cidadãos para adotar a carteira | Dona Cida |
| 24 | [TI Inside, Seade: 82% dos idosos sofreram tentativas de golpes virtuais](https://tiinside.com.br/12/03/2026/em-sao-paulo-82-dos-idosos-sofreram-tentativas-de-golpes-virtuais/) | 2026 | Pesquisa nova (versão de Caio, não reaberta) | Estado de SP: 82% dos idosos com tentativa; 12% com conta ou empréstimo fraudulento; 68% acham impossível se proteger | Dona Cida, Hipóteses |
| 25 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Pesquisa nova (versão de Caio, não reaberta) | Documento com foto é o método mais usado; 21 de 25 não aferem no cadastro; 11 de 25 terceirizam | Bia, Paula |
| 26 | [ANPD, Mecanismos confiáveis de aferição de idade: orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização e rastreio vedado; documento preliminar | Paula |
| 27 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Paula |
| 28 | [ITI, Res. 114](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) e [IN 05/2021](https://www.gov.br/iti/pt-br/assuntos/legislacao/instrucoes-normativas/IN052021_DOC_05.02__05.03_e_05.05_assinada.pdf) | 2015-2021 | Pesquisa prévia | PSBio, coleta biométrica e emissão por videoconferência | Sandra |
| 29 | [Android Developers, key attestation](https://developer.android.com/privacy-and-security/security-key-attestation) | 2026 | Atividade 2 | Atestação da chave conferida em servidor de confiança | P3, Sandra |
| 30 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Pesquisa prévia | Distingue passkey sincronizada de chave presa ao aparelho | Inegociável 3, Bia |
| 31 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Atividade 1 | 60% das tentativas contra bancos e financeiras | Gerente do funil |
| 32 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Três bancos do Butão abriram contas remotamente com a carteira | Gerente do funil |
| 33 | [Teletime, Pesquisa Febraban de Tecnologia Bancária 2025](https://teletime.com.br/11/06/2025/tres-em-cada-quatro-operacoes-bancarias-sao-feitas-com-celular/) | 2025 | Pesquisa nova (versão de Helena, não reaberta) | 75% das transações bancárias de 2024 pelo celular; dado de transações, e não de pessoas | P5 |
| 34 | [Deloitte, Pesquisa Febraban de Tecnologia Bancária 2026](https://www.deloitte.com/br/pt/about/press-room/pesquisa-febraban-2026-volume-1.html) | 2026 | Pesquisa nova (versão de Marina, não reaberta) | 78% das transações de 2025 pelo celular; dado de transações, e não de pessoas | P5 |
| 35 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação por lista, sem consultar o emissor a cada uso | Acordos, Gerente do funil, Paula |
| 36 | [Mobile Time, TIC Domicílios 2025](https://www.mobiletime.com.br/noticias/09/12/2025/tic-domicilios-2025/) | 2025 | Pesquisa nova (rodada 1) | 87% da classe DE só pelo celular; substituída pela TIC 2024 | Crítica a Helena, P4 |
| 37 | [Senado Notícias, DataSenado: golpes virtuais e idade](https://www12.senado.leg.br/noticias/infomaterias/2025/04/golpes-virtuais-aumentam-e-nao-fazem-distincao-de-idade) | 2025 | Pesquisa nova (versão de Caio, não reaberta) | Jovens de 16 a 29 anos são 27% das vítimas de golpe digital | Bia |
