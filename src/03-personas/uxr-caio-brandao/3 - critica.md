# Atividade 3: Descrição de personas — crítica, rodada 2

Registro de Caio Brandão Lemos, UX Researcher (pilar: necessidades dos usuários). Rodada 2 de 3.

Nesta rodada li só os arquivos da entrada e não abri links novos. Onde cito número de fonte de um colega, digo de quem é.

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Cedeu a persona de leitor de tela e as duas personas de baixa maturidade, e trouxe para a versão dela o conteúdo com fonte. É assim que os pontos se fecham.
- A Bia agora aceita tudo [13] e recupera a carteira por novo vínculo [2]. O desejo de backup virou fala e hipótese, sem contradizer o "nunca".
- A anotação "o produto tem dois lados" mostra que verificador e titular precisam aderir juntos. Isso ajuda a desenhar o piloto com os dois públicos.

**Críticas**

- Bia e Lia "usam o banco pelo celular, como 78% das transações" (fonte 6 dela). O dado é de transações, e não de pessoas, e menos ainda de quem usa leitor de tela. É a mesma falha que apontei na Helena na rodada 1 (opinião da minha área sobre o uso do dado).
- Dona Cida "usa mensagens e Pix, como 84% dos brasileiros" aplica um dado de toda a população a uma idosa. Para a faixa de 60 anos ou mais, o dado que temos é o de acesso só pelo celular [5].
- Dona Cida não diz que aparelho tem nem que quem a ajuda pode confirmar por ela. Essa dor está no centro do teste do CRAS [2] e é inegociável de Helena e Rafael.

### Helena Vasconcelos Prado (Arquiteta)

**Elogios**

- Carla foi reescrita como a maioria que aceita tudo [13], com troca e roubo resolvidos por novo vínculo. Isso atende o meu I3 e o inegociável dela.
- Dona Zélia precisa "que nada saia sem a confirmação dela, e não de quem segura o celular". É melhor do que a minha formulação, e eu a adoto.
- Corrigiu a própria omissão da força mínima do bloqueio. A necessidade passa a dizer o que o titular vai sentir: trocar o PIN curto.

**Críticas**

- Beto continua "usando banco pelo celular, como 75% das transações bancárias". A crítica da rodada 1 não foi respondida: a fonte fala de transações, e não de pessoas cegas.
- Dona Zélia não tem nenhum dado por idade, e a própria Helena diz que não abriu as fontes. O resumo executivo da TIC 2024, que ela cita como fonte 5, traz que 80% dos usuários de 60 anos ou mais acessam só pelo celular [5].
- Lúcia usa a TIC 2025 (87% da classe DE só pelo celular), e os demais usam a TIC 2024 (86%) [5]. Proponho uma só edição, a da pesquisa prévia.

### Rafael Takahashi Moura (Desenvolvedor)

**Elogios**

- Dona Cida junta idade, tremor e o PIN que a neta conhece, com dados do Censo [6]. Ficou mais completa do que a minha Dona Socorro, e eu adoto o tremor.
- Lucas absorveu o hábito de aceitar tudo [13] e a prova de idade sem perder a troca de aparelho. É a convergência que eu propus na rodada 1.
- Beto pede "desbloqueio que não dependa de ver a tela". É uma necessidade concreta de quem não enxerga, que eu não tinha escrito.

**Críticas**

- A dor de Lucas "estelionatos de 426.799 em 2018 para 2.166.552 em 2024" é uma estatística de crime, e não uma dor da pessoa. A dor é o medo de golpe e de perder a identidade com o celular.
- Edvaldo precisa "abrir conta sem ir à agência" com a Res. CMN 4.753 como fonte. A norma, como todos a descrevem, trata da obrigação do banco de verificar a identidade [11], e não do que o titular quer. A fonte não diz o que a frase afirma.

## Resposta às críticas recebidas

- **Marina: os verificadores não decidem a compra.** Aceito. Gerente do funil e Paula passam a decidir e pagar, como hipótese (H16, H20).
- **Marina: os 82% de golpe são de São Paulo e entram como traço geral.** Aceito em parte. Mantenho o dado, o único sobre golpe contra idosos nas fontes, mas escrevo o recorte em cada uso e abro a hipótese H24 para o dado nacional.
- **Helena: Dona Socorro empresta o celular, mas a consequência não aparece.** Aceito. A confirmação por terceiro vira dor e necessidade.
- **Helena e Rafael: Rafa não traz roubo nem perda.** Aceito. A troca já tinha entrado; agora entram roubo e perda, com novo vínculo [2][25].
- **Helena: verificadores sem a revogação sem consultar o emissor.** Aceito. Entra nas duas personas [2][23].
- **Helena: bloqueio sem força mínima.** Aceito. É decisão da atividade 2 [2], e a dor de trocar o PIN curto entra na idosa e no Edvaldo.
- **Rafael: a confirmação do celular sem biometria forte depende de protótipo.** Aceito. A H4 agora diz que não há dado público por faixa de preço e que só o protótipo responde.
- **Rafael: seis personas é muito para a oficina.** Rejeito. Os quatro titulares são agora consenso dos quatro membros, e cada um cobre uma parte diferente do critério de lançamento [2].

## Defesa e negociação

### Inegociáveis

Os três permanecem. Nenhum argumento dos colegas mostrou que eles não se sustentam, e os três já estão nas versões dos demais.

- **I1. Uma persona própria de quem usa leitor de tela.**
    - **Por que:** completar o compartilhamento sozinho com leitor de tela é critério de lançamento [2], e a LBI obriga apps acessíveis [18]. São 7,9 milhões de brasileiros com dificuldade de enxergar [6].
    - **Importância para o produto:** sem essa persona, a captura do rosto, a prova de vida e a tela de consentimento são desenhadas para quem enxerga, e o lançamento falha no próprio critério.
- **I2. Uma persona titular de baixa maturidade digital, com 60 anos ou mais e celular de entrada.**
    - **Por que:** é o público do teste no CRAS do critério de lançamento [2]. Entre os idosos, 80% dos usuários acessam só pelo celular [5], e no estado de São Paulo 12% já tiveram conta ou empréstimo aberto no nome deles [8].
    - **Importância para o produto:** a promessa de segurança contra golpe vale mais para quem mais sofre golpe. Se ela não usar sozinha, o produto não sai.
- **I3. O comportamento diante do consentimento segue a evidência, e não o usuário ideal.**
    - **Por que:** a maioria aceita tudo nas telas de consentimento, e o padrão escolhido decide [13]. O que não tem fonte fica como hipótese, com o teste que a confirmaria (princípio do meu perfil).
    - **Importância para o produto:** o objetivo 3 mede opcionais recusados e quem responde certo a "o que você acabou de compartilhar?" [2]. Persona que "lê tudo e recusa" faz o time acreditar que a tela basta.

### Pontos em disputa

**P1. Persona de quem usa leitor de tela**

- **Ponto:** a persona própria com deficiência visual e o nome dela.
- **Minha resposta:** sim, Lia do leitor de tela.
- **Por que coloquei:** a captura do rosto e a tela de consentimento falham primeiro para quem não vê a tela.
- **Importância para o produto:** é critério de lançamento e obrigação legal [2][18].
- **Resposta dos demais:** os quatro têm a persona agora. Marina usa Lia; Helena e Rafael usam Beto.
- **Minha posição:** a persona é I1, e o ponto já está fechado. No nome, cedo: é preferência.
- **Proposta que eu assinaria:** Beto do leitor de tela, cego, adulto, com a digital no lugar do rosto e a rota assistida na AR. Fica o desbloqueio que não depende de ver a tela, de Rafael.

**P2. Baixa maturidade em duas personas e o que elas trazem**

- **Ponto:** o conteúdo da idosa e do trabalhador com celular de entrada.
- **Minha resposta:** Dona Socorro e Edvaldo do bico, já com o PIN conhecido por quem ajuda.
- **Por que coloquei:** a idosa traz o golpe e a desconfiança; o trabalhador traz o aparelho fraco, o pré-pago e o Wi-Fi emprestado [4][8].
- **Importância para o produto:** são as duas barreiras de quem fica de fora: confiança e aparelho.
- **Resposta dos demais:** os quatro separam. Marina e Rafael usam Dona Cida e Edvaldo; Helena usa Dona Zélia e Lúcia. Helena e Rafael pedem o aparelho, o bloqueio de força mínima e a confirmação por terceiro nas duas.
- **Minha posição:** cedo no nome (Dona Cida, que já é maioria) e aceito o piso de segurança nas duas. Não cedo a idade de 60 anos ou mais (I2).
- **Proposta que eu assinaria:** Dona Cida, de 60 anos ou mais, com tremor possível [6], ajuda de quem conhece o PIN, bloqueio de força mínima e vínculo assistido. Edvaldo, em idade ativa, com celular sem biometria forte, pré-pago e trabalho informal.

**P3. Titular de alta maturidade**

- **Ponto:** quem é a persona de alta maturidade.
- **Minha resposta:** Rafa conectado, jovem, que aceita tudo e usa os dois casos.
- **Por que coloquei:** é quem testa primeiro a prova de idade e quem mais entrega dados sem perceber [9][13].
- **Importância para o produto:** sem ela, o time desenha a tela de consentimento para quem lê tudo.
- **Resposta dos demais:** o conteúdo já é o mesmo nas quatro versões (aceita tudo, abre conta, prova a idade, troca ou perde o celular), com nomes diferentes: Bia (Marina), Carla (Helena), Lucas (Rafael).
- **Minha posição:** cedo no nome e adoto Bia do Pix, a persona de quem adota primeiro, que é tema da PO. Mantenho a faixa jovem, que tem fonte [4][7]. O comportamento de aceitar tudo segue I3.
- **Proposta que eu assinaria:** Bia do Pix, de uns 25 anos, que aceita tudo [13], abre conta e prova a idade, teme perder o celular [3] e recupera a carteira por novo vínculo [2][25].

**P4. Verificadores**

- **Ponto:** quantas personas e de quem.
- **Minha resposta:** duas, banco e plataforma, com quem decide e as necessidades técnicas dentro.
- **Por que coloquei:** banco quer identidade e plataforma quer só a idade [11][15]. Isso muda o que a tela de consentimento mostra.
- **Importância para o produto:** cada caso tem um pedido de dados e um risco de excesso diferentes.
- **Resposta dos demais:** os quatro concordam. Helena pede, além disso, a assinatura até a AC Raiz e a revogação sem consultar o emissor.
- **Minha posição:** cedo e adoto a lista técnica de Helena, que é da área dela.
- **Proposta que eu assinaria:** Gerente do funil e Paula da plataforma, cada uma decidindo e pagando (hipótese), com padrão aberto, revogação sem consultar o emissor e o que "válido" garante e não garante [2][23][24].

**P5. Sandra da AR**

- **Ponto:** a agente de registro entra no conjunto ou nas anotações.
- **Minha resposta:** fora do conjunto, como persona secundária se o facilitador confirmar.
- **Por que coloquei:** a AR não está nos objetivos e não usa a carteira [2].
- **Importância para o produto:** a rota assistida é a rede de segurança de Dona Cida e de Beto. Se ela falhar, eles ficam de fora.
- **Resposta dos demais:** Helena a mantém como persona de apoio e não cede retirá-la sem levar as necessidades a outra persona. Rafael a quer como secundária. Marina a prefere como parceira nas anotações, mas assina a persona se marcada como parceira, e não usuária.
- **Minha posição:** cedo. A proposta abaixo preserva o inegociável 3 de Helena e a condição de Marina, e não toca nenhum dos meus.
- **Proposta que eu assinaria:** Sandra da AR como persona de apoio, marcada como parceira e não usuária, fora do conjunto de titulares e verificadores.

**P6. Dados de transação usados como traço de pessoa**

- **Ponto:** o percentual de transações bancárias pelo celular no perfil de titulares.
- **Minha resposta:** não usei.
- **Por que coloquei:** o dado diz quantas operações passam pelo celular, e não quantas pessoas usam, e não fala de quem usa leitor de tela.
- **Importância para o produto:** dado mal aplicado faz o time supor que o público já usa banco pelo celular, e o teste com o público do CRAS perde o motivo.
- **Resposta dos demais:** Marina (Bia e Lia, 78%) e Helena (Beto e Carla, 75%) usam. Rafael aponta o mesmo problema.
- **Minha posição:** cedo em parte. Não é inegociável, mas é princípio do meu perfil seguir a evidência. O dado pode ficar na persona do banco.
- **Proposta que eu assinaria:** o percentual de transações sai das personas titulares e, se Marina quiser, entra na Gerente do funil, que vê o canal.

**P7. Edição da TIC Domicílios**

- **Ponto:** qual edição usar.
- **Minha resposta:** TIC 2024, da pesquisa prévia [4][5].
- **Por que coloquei:** é a que foi lida e conferida por mais de um membro.
- **Importância para o produto:** números diferentes para o mesmo recorte confundem quem lê as personas.
- **Resposta dos demais:** Marina propõe a TIC 2024. Helena usa a 2025. Rafael usa as duas e marca a divergência.
- **Minha posição:** cedo se Helena conferir a 2025 e todos a adotarem. É forma.
- **Proposta que eu assinaria:** a TIC 2024 nesta etapa, com a 2025 em nota. A troca fica para quando todos tiverem aberto a 2025.

### Pontos de acordo

- Quatro titulares: idosa, trabalhador com celular de entrada, pessoa cega com leitor de tela e alta maturidade.
- Dois verificadores, banco e plataforma, com quem decide e as necessidades técnicas.
- A maioria aceita tudo na tela de consentimento [13].
- Quem ajuda e conhece o PIN pode confirmar pelo titular: hipótese para a modelagem de ameaças e para o teste do CRAS.
- No celular sem biometria forte, o bloqueio de tela tem força mínima [2].
- A recuperação refaz o vínculo; o desejo de backup é fala e hipótese, e nunca necessidade [2].
- Vínculo assistido na AR para quem a captura barra [2].
- Ficam fora o verificador leigo presencial ("ainda não") e o adolescente [2].
- Aparência, rotina e falas sem fonte são hipótese.

## Posição e convergência

Não cedo nos meus três inegociáveis, que já estão nas quatro versões: persona de leitor de tela (I1), idosa de 60 anos ou mais com celular de entrada (I2) e consentimento com aceite de tudo (I3). Cedo nos nomes (Beto, Dona Cida, Bia do Pix), na Sandra como persona de apoio marcada como parceira e na lista técnica dos verificadores. Proponho tirar o dado de transações das personas titulares e usar a TIC 2024. O que mudou: Dona Socorro virou Dona Cida, com tremor, confirmação por terceiro e bloqueio de força mínima; Lia virou Beto; Rafa virou Bia, com roubo e perda; os verificadores decidem e pagam e ganham a revogação; Sandra entrou. Restam só nomes e a Sandra para fechar na rodada 3.

## Versão remontada

Versão de Caio Brandão Lemos, UX Researcher (pilar: necessidades dos usuários). `[n]` é o número da fonte; `(Hn)` marca hipótese.

O titular varia por maturidade digital e aparelho: baixa maturidade em duas faces (a idosa, que traz o golpe e a desconfiança, e o trabalhador informal com celular de entrada, que traz o aparelho e o pré-pago), deficiência visual com leitor de tela e alta maturidade. Do lado de quem verifica, uma persona para cada primeiro caso de uso: o banco e a plataforma com prova de idade [2]. Uma persona de apoio, parceira e não usuária, opera o vínculo assistido.

### Persona: Dona Cida do pré-pago

Titular de baixa maturidade digital, 60 anos ou mais, celular de entrada.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Dona Cida do pré-pago. Senhora de 60 e poucos anos, de óculos para perto, com um Android de entrada numa capinha de carteira e a memória sempre cheia. Recebe o benefício pelo banco e chama o neto quando o app "pede coisa nova" (H1) |
| Perfil | 60 anos ou mais: só 59% dessa faixa usa internet, e 80% de quem usa vai só pelo celular [4][5]; plano pré-pago, como 69% das classes DE [4]; ensino fundamental e classe DE, combinação de recortes separados (H2); a deficiência passa de 10% a partir dos 55 anos, e pode ter tremor, como 2,7 milhões com dificuldade de manusear objetos [6]; celular sem biometria forte, em que só o bloqueio de tela libera a chave [2][22](H4) |
| Comportamento | Desconfia de mensagem e ligação: no estado de São Paulo, 82% dos idosos já receberam tentativa de golpe [8](H24); pede ajuda a parente, que passa a conhecer o PIN (H1); usa PIN curto ou padrão simples (H4); usa o Wi-Fi de casa ou de vizinho, como 37% das classes DE [4]; faz o que a tela "manda" sem ler tudo [13] |
| Necessidades | Saber, em palavras simples, o que vai sair do celular e para quem [2]; ter certeza de que o pedido é verdadeiro, e não golpe [2][17]; que nada saia sem a confirmação dela, e não de quem segura o celular [2]; destravar com o bloqueio do próprio celular, com força mínima e explicação simples quando for preciso trocá-lo [2]; botões grandes e tempo para tocar, por causa do tremor [18]; ir a um lugar físico quando travar (vínculo assistido na AR) [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Notícia de golpe com conta aberta no nome de idoso: no estado de São Paulo, 12% dos idosos já sofreram abertura de conta ou empréstimo fraudulento [8]; telas cheias de botões e avisos (H3); aviso de "armazenamento cheio" (H4) |
| O que eu ouço | "Não passa os seus dados para ninguém"; "o banco nunca liga pedindo senha" (H5); o neto dizendo "deixa que eu faço" (H1) |
| O que eu penso | "É praticamente impossível se proteger de golpe on-line", como 68% dos idosos paulistas [8]; "se eu apertar errado, perco o meu dinheiro" (H5) |
| O que eu falo | "Meu neto é que mexe nisso" (H1); "isso é do banco mesmo?" (H5); "meu celular não tem espaço" (H4) |
| Dores | Golpe e conta aberta no próprio nome [8]; quem conhece o PIN pode confirmar por ela (H1); ter de trocar o PIN curto por um mais forte (H4); ficar barrada pela biometria e depender de alguém (H6); não entender o que autorizou [13]; o pacote de dados que acaba [4] |
| Ganhos | Fazer sozinha, que é critério de lançamento [2]; uma resposta clara de "pode" ou "não pode compartilhar" (H5); aprender com apoio presencial, como na capacitação do Butão [16] |

### Persona: Edvaldo do bico

Titular de baixa a média maturidade digital, idade ativa, classes D e E, trabalho informal, celular de entrada.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Edvaldo do bico. Homem de uns 40 anos, faz entregas e consertos, Android barato com a tela trincada, sem biometria forte e com a memória sempre cheia (H4)(H7) |
| Perfil | Classes D e E: 86% acessam a internet só pelo celular [5]; ensino fundamental: 81% só pelo celular [4]; plano pré-pago, como 69% das classes DE [4]; trabalho informal (H7); celular sem biometria forte, em que só o bloqueio de tela libera a chave [2][22](H4) |
| Comportamento | Usa o Wi-Fi de casa ou de vizinho, como 37% das classes DE [4]; recebe e paga por Pix (H7); apaga apps para liberar espaço (H7); empresta o celular a quem mora com ele, que passa a conhecer o PIN (H7); usa padrão simples no bloqueio (H4); aceita o que o cadastro pedir para conseguir a conta [13] |
| Necessidades | Abrir conta digital para receber pagamentos, sem ir à agência (H7); app leve, que caiba no aparelho (H4); destravar com o bloqueio que já usa, com força mínima explicada quando for preciso trocá-lo [2]; que nada saia sem a confirmação dele [2]; não ter o nome usado em fraude [10] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Cadastros que pedem foto do documento e selfie e falham com câmera ruim (H8); conhecidos com conta aberta no nome deles: os desbancarizados são o alvo principal da fraude de documento [10] |
| O que eu ouço | "Baixa esse app que é mais fácil"; "o banco tal abre conta na hora" (H7) |
| O que eu penso | "Se pedir muita coisa, eu desisto" (H14); "meu celular não aguenta mais um app" (H4) |
| O que eu falo | "Não consigo tirar a selfie, a câmera não foca" (H8); "por que precisa disso tudo?" (H14) |
| Dores | Celular sem espaço e sem biometria forte (H4); quem usa o celular dele e sabe o PIN pode confirmar por ele (H7); sem dados móveis na hora de validar [4]; cadastro que reprova sem explicar (H8) |
| Ganhos | Conta aberta no mesmo dia, sem ir à agência (H7); reusar a mesma prova em outro banco sem refazer tudo [1] |

### Persona: Beto do leitor de tela

Titular cego, maturidade digital média a alta com a sua tecnologia assistiva.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Beto do leitor de tela. Homem de uns 35 anos, cego, com Android intermediário, que ouve o celular em alta velocidade com fone de um lado só e navega por gestos (H9) |
| Perfil | Parte dos 7,9 milhões de brasileiros com dificuldade de enxergar [6]; usa TalkBack ou VoiceOver (H9); amparado pela LBI e pela WCAG [18] |
| Comportamento | Testa o app antes de precisar dele (H9); desiste de app sem rótulo nos botões (H10); prefere a digital ao rosto para desbloquear (H11) |
| Necessidades | Toda a tela lida na ordem certa pelo leitor [18]; ouvir, antes de confirmar, quem pede, o que sai e o que é opcional [2]; vínculo inicial com proteção contra vídeo injetado testada com quem usa leitor de tela antes de valer, ou vínculo assistido na AR [2][20]; desbloqueio que não dependa de ver a tela (H11) |

| Área | Conteúdo |
|---|---|
| O que eu vejo (percebo) | Botões que o leitor anuncia só como "botão" (H10); câmera de selfie que pede "centralize o rosto", sem guia de voz (H11) |
| O que eu ouço | "Você precisa de ajuda de alguém para essa etapa" (H11); a lei diz que o app tem de ser acessível [18] |
| O que eu penso | "Vou ter de entregar o meu celular a um estranho para validar?" (H11); "acessibilidade sempre vem depois" (H10) |
| O que eu falo | "Não consigo enquadrar o rosto se não sei onde está a câmera" (H11); "me diz o que está na tela" (H9) |
| Dores | A proteção contra vídeo injetado barrar quem é legítimo, se não for testada com o seu público [2][20]; depender de terceiro numa etapa de segurança, o que expõe os dados (H11); atualização que quebra a acessibilidade (H10) |
| Ganhos | Fazer o vínculo e o compartilhamento sozinho, critério de lançamento [2]; ouvir, antes de confirmar, o que sai e o que é opcional [2] |

### Persona: Bia do Pix

Titular de alta maturidade digital, jovem adulta, usuária de banco digital e de plataformas com idade mínima. É a primeira adotante provável.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Bia do Pix. Mulher de uns 25 anos, celular intermediário com biometria forte, contas em mais de um banco e vários apps de redes, jogos e compras (H12) |
| Perfil | 16 a 24 anos: 95% usam internet e 47% só pelo celular [4]; aparelho com biometria forte, que autoriza o uso da chave no hardware [2][22]; ensino médio completo ou superior em curso (H12) |
| Comportamento | Aceita tudo na tela de consentimento para acabar logo [13]; abre conta pelo app e passa por prova de idade nas plataformas [9][15]; cai em golpe de oferta e de compra: os jovens de 16 a 29 anos são 27% das vítimas [7]; espera que a carteira volte pelo backup ao trocar de aparelho (H13) |
| Necessidades | Provar que tem mais de 18 sem mandar documento e selfie, hoje o método mais usado [9]; abrir conta sem deixar selfie em cada banco [1]; saber o que cada serviço recebeu, no histórico do aparelho [2]; voltar a usar a carteira no celular novo, depois de troca, perda ou roubo, por novo vínculo com passo a passo claro e sem cópia da chave [2][25] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Plataformas pedindo documento com foto e selfie, o método mais usado em 25 serviços analisados [9]; notícias de golpe com dados pessoais: 32% tiveram tentativa e 20% foram vítimas [14] |
| O que eu ouço | "Agora toda plataforma vai pedir documento", por causa do ECA Digital [15]; "faz backup que você não perde nada" (H13) |
| O que eu penso | "Por que um site de jogo precisa do meu CPF?" (H14); "se roubarem o celular, levam a minha identidade?" (H22); "quem mais fica sabendo que eu usei isso?" (H14) |
| O que eu falo | "Só aceita e vai" (H15); "não dá para sincronizar?" (H13) |
| Dores | Mandar foto do documento para dezenas de empresas [9]; perder o celular [3] e refazer o vínculo na troca, perda ou roubo [2]; a carteira ainda não impede que os serviços cruzem o que ela compartilhou [2]; fluxo lento, que trava no meio (H15) |
| Ganhos | Prova de idade em um toque, que serve em qualquer plataforma [2]; controle do que cada serviço recebe, no histórico do aparelho [2] |

### Persona: Gerente do funil

Verificador do primeiro caso: banco de varejo ou fintech que abre conta pelo celular. Decide a adoção.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Gerente do funil. Profissional de uns 35 anos que responde pelo onboarding digital, entre o painel de conversão, a prevenção à fraude e o time que integra os fornecedores (H16) |
| Perfil | Domina KYC (conheça o seu cliente) e regulação, e conhece pouco de credencial verificável [3]; o banco responde pela verificação de identidade da Res. CMN 4.753 [11]; decide a compra com o jurídico e o compliance e paga por verificação (H16) |
| Comportamento | Mede conversão e fraude a cada mudança no cadastro [3]; compra a captura de documento e selfie de fornecedor (H17); pede o máximo de dados para se proteger [1] |
| Necessidades | Prova de identidade assinada que sirva à Res. CMN 4.753 [2][11]; menos fraude, que se concentra nos bancos, com 60% das tentativas [19]; integrar uma vez, por padrão aberto, e não carteira por carteira [12][24]; conferir a assinatura até a AC Raiz e a revogação sem consultar o emissor a cada uso [2][23]; saber que "válido" garante assinatura conferida, credencial não revogada e prova ligada à chave do aparelho, e não que a pessoa diante dele é a descrita [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Fraude com foto sobreposta na abertura de conta [10]; cliente que desiste no meio do cadastro (H16) |
| O que eu ouço | "A responsabilidade continua sendo do banco" [2][11]; "cada carteira nova é uma integração nova" [12] |
| O que eu penso | "Se eu receber menos dados, perco o controle da fraude?" (H18); "quantos clientes já têm essa carteira?" (H19) |
| O que eu falo | "Qual a garantia de que é a pessoa?" [3]; "quanto isso melhora a conversão?" [3] |
| Dores | Responsabilidade regulatória [3][11]; custo de integrar muitas carteiras [12]; guardar selfie e documento, dado sensível [1] |
| Ganhos | Abrir conta sem agência, como os bancos do Butão [3]; menos fraude e mais conversão [2]; guardar menos dado sensível [2] |

### Persona: Paula da plataforma

Verificador do segundo caso: plataforma online obrigada pelo ECA Digital a aferir a idade. Decide o método.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Paula da plataforma. Gerente de produto de uma plataforma de jogos, redes ou comércio, de uns 30 a 40 anos, com o prazo do ECA Digital no calendário (H20) |
| Perfil | Conhece a obrigação e pouco de prova de conhecimento zero [3]; hoje usa autodeclaração, documento ou fornecedor: 11 de 25 serviços terceirizam a aferição [9]; decide o método com o jurídico e paga por verificação (H20) |
| Comportamento | Afere a idade depois do cadastro, só em certos recursos: 21 de 25 serviços não aferem no cadastro [9]; escolhe o método de menor atrito que cumpra a lei [3]; acompanha as orientações preliminares da ANPD [21] |
| Necessidades | Receber só "maior de 18", sem a identidade e sem dado que permita rastrear o usuário [2][21]; integração única, por padrões abertos [12][24]; conferir a revogação sem consultar o emissor [2][23]; saber o que "válido" garante e o que não garante [2]; outro método para quem não tem a carteira (H21) |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Multa de até 10% do faturamento e fim da autodeclaração [15]; medo de perder usuários com um fluxo difícil [3] |
| O que eu ouço | "A ANPD quer minimização e veda o rastreio" [21]; "o concorrente usa documento e selfie" [9] |
| O que eu penso | "Quantos usuários têm a carteira?" (H19); "se eu guardar documento, viro alvo de vazamento" [1] |
| O que eu falo | "Precisamos cumprir sem perder usuário" [3]; "isso vale como prova para o regulador?" [21] |
| Dores | Multa e perda de usuários [3][15]; norma ainda preliminar [21]; guardar documento de milhões de pessoas [1] |
| Ganhos | Conformidade com baixo atrito [3]; não guardar identidade e reduzir o risco de vazamento [2] |

### Persona: Sandra da AR (persona de apoio)

Parceira, e não usuária: opera o vínculo inicial e o vínculo assistido. A AR emite e não usa a carteira [2]. Fica fora do conjunto de titulares e verificadores.

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Sandra da AR. Agente de registro de uma Autoridade de Registro da ICP-Brasil, que atende no balcão e por videoconferência (H23) |
| Perfil | Faz o vínculo inicial com coleta biométrica para o PSBio, pelas regras do ITI [26]; recebe quem foi barrado na checagem automática, no vínculo assistido [2] |
| Comportamento | Segue o procedimento à risca porque é auditada (H23); desconfia de imagem em vídeo [20] |
| Necessidades | Procedimento claro para o vínculo assistido, inclusive para quem usa leitor de tela ou tem tremor [2]; proteção contra câmera virtual e vídeo injetado [2][20]; conferir a atestação da chave do aparelho no vínculo [2] |

| Área | Conteúdo |
|---|---|
| O que eu vejo | Fraude de documento na abertura de conta, com foto sobreposta [10]; vídeo injetado no canal de captura [20] |
| O que eu ouço | "Vim aqui porque o app não me reconheceu" (H23) |
| O que eu penso | "Se eu aprovar um fraudador, a AR responde na auditoria" (H23) |
| O que eu falo | "Preciso conferir o documento original e coletar a biometria" [26] |
| Dores | Fila de pessoas barradas no app (H23); vídeo injetado no canal de captura [20] |
| Ganhos | Vínculo seguro feito uma vez, sem refazer a cada uso [1]; trilha do que conferiu (H23) |

### Hipóteses

Cada hipótese diz que evidência a sustentaria e como obtê-la rápido.

- **H1.** Idosos pedem ajuda a parente, que passa a conhecer o PIN. Se for verdade, "o titular confirmou" pode ser outra pessoa. Testar: cinco entrevistas contextuais via CRAS; levar à modelagem de ameaças.
- **H2.** A idosa tem ensino fundamental e é da classe DE. Os dados vêm de recortes separados; confirmar no cruzamento dos microdados da TIC Domicílios.
- **H3.** Idosos precisam de letra grande e poucos passos. Testar com cinco idosos em celular de entrada.
- **H4.** O celular de entrada tem pouca memória, pode não ter biometria forte e o dono usa PIN curto ou padrão simples. Não há dado público por faixa de preço; medir em protótipo com aparelhos de entrada e na base do piloto.
- **H5.** Idosos querem uma resposta de "pode ou não pode" e conhecem as frases de alerta dos bancos. Testar nas entrevistas de H1.
- **H6.** A biometria barra idosos com mais frequência. Testar em protótipo com celulares de entrada.
- **H7.** O trabalhador informal precisa de conta digital para receber por Pix, apaga apps para liberar espaço e empresta o celular a quem mora com ele, que passa a conhecer o PIN. Testar em entrevistas com trabalhadores informais.
- **H8.** A captura de selfie falha em câmera ruim e o cadastro reprova sem explicar. Testar com cinco aparelhos de entrada.
- **H9.** A pessoa cega usa TalkBack ou VoiceOver e testa o app antes. Confirmar com uma associação de pessoas com deficiência visual.
- **H10.** Botões sem rótulo e quebras de acessibilidade após atualização. Testar: auditoria WCAG e teste com leitor de tela.
- **H11.** A captura do rosto é difícil sem enxergar a tela, e a pessoa prefere a digital. Testar com cinco usuários de leitor de tela.
- **H12.** A jovem tem celular intermediário com biometria forte e usa banco, redes, jogos e compras. Confirmar com dados de uso por faixa etária.
- **H13.** A jovem espera recuperar a carteira pelo backup ou por sincronização. Testar com a pergunta "o que acontece se você trocar de celular?".
- **H14.** O usuário estranha o pedido de dados demais e se pergunta quem fica sabendo do uso. Testar com "por que você acha que pediram isso?".
- **H15.** A jovem aceita sem ler e abandona fluxo lento. Medir o abandono e o tempo na tela de consentimento em protótipo.
- **H16.** A gerente de onboarding fica entre produto, fraude e integração, decide com o jurídico e o compliance e paga por verificação. Confirmar em entrevistas com bancos.
- **H17.** O banco compra a captura de documento e selfie de fornecedor. Confirmar em entrevistas com bancos.
- **H18.** O banco teme perder o controle da fraude ao receber menos dados. Confirmar em entrevistas com bancos.
- **H19.** Banco e plataforma só integram se muitos usuários tiverem a carteira. Confirmar com a PO e em entrevistas.
- **H20.** Na plataforma, quem decide o método é a gerente de produto, com o jurídico, e ela paga por verificação. Confirmar em entrevistas com plataformas.
- **H21.** A plataforma precisa manter outro método para quem não tem a carteira. Confirmar em entrevistas com plataformas.
- **H22.** A jovem teme que o roubo do celular leve a identidade junto. Testar com a pergunta "o que você acha que acontece se roubarem o seu celular?".
- **H23.** A agente de registro atende por vídeo, vê fila de barrados, segue o procedimento por causa da auditoria e quer trilha do que conferiu. Confirmar em entrevistas com ARs.
- **H24.** Os números de golpe contra idosos são do estado de São Paulo. Procurar o dado nacional antes de usá-lo como traço geral.

**Dúvidas para a discussão**

- Sandra entra como persona de apoio, parceira e não usuária. Se o facilitador a retirar, as necessidades dela vão para Beto e Dona Cida (vínculo assistido) e para as hipóteses.
- Ficaram de fora o verificador leigo presencial ("ainda não" na atividade 2) e o adolescente, que é protegido pela prova de idade e não é titular nos primeiros casos [2].
- A adoção no Butão precisou de capacitação [16]. Para Dona Cida e Edvaldo, a carteira pode precisar de apoio presencial, como CRAS ou agência, e não só de um app bom.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Empresas pedem dados demais e guardam documento e selfie | Edvaldo, Bia, Gerente, Paula, Sandra |
| 2 | Atividade 2 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Casos de uso, critério de lançamento, vínculo assistido, bloqueio de força mínima, chave nunca copiada, recuperação por novo vínculo, significado de "válido", revogação sem consultar o emissor, desvinculação "ainda não", objetivo 3 | Críticas, inegociáveis, todos os pontos, todas as personas |
| 3 | Pesquisa prévia, seções 2 e 3 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Perfis de banco, plataforma e cidadão; o cidadão teme golpe e perder o celular; bancos do Butão abrem conta sem agência | P3, Bia, Gerente, Paula |
| 4 | [Cetic.br, TIC Domicílios 2024, principais resultados](https://cetic.br/media/analises/tic_domicilios_2024_principais_resultados.pdf) | 2024 | Pesquisa nova (rodada anterior) | 59% dos idosos usam internet; 69% da DE no pré-pago; 37% da DE só no Wi-Fi; 81% com fundamental só no celular; 47% de 16 a 24 anos só no celular | P2, P3, P7, Dona Cida, Edvaldo, Bia |
| 5 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Só celular: 80% dos usuários de 60 anos ou mais e 86% das classes DE | Críticas a Marina e Helena, I2, P7, Dona Cida, Edvaldo |
| 6 | [Agência Brasil, Brasil tem 14,4 milhões de pessoas com deficiência](https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2025-05/brasil-tem-144-milhoes-de-pessoas-com-deficiencia) | 2025 | Pesquisa nova (rodada anterior) | Censo 2022: 7,9 milhões com dificuldade de enxergar, 2,7 milhões de manusear objetos; deficiência acima de 10% a partir dos 55 anos | Elogio a Rafael, I1, P2, Dona Cida, Beto |
| 7 | [Senado Notícias, DataSenado: golpes virtuais e idade](https://www12.senado.leg.br/noticias/infomaterias/2025/04/golpes-virtuais-aumentam-e-nao-fazem-distincao-de-idade) | 2025 | Pesquisa nova (rodada anterior) | Jovens de 16 a 29 anos são 27% das vítimas de golpe digital | P3, Bia |
| 8 | [TI Inside, Seade: 82% dos idosos sofreram tentativas de golpes virtuais](https://tiinside.com.br/12/03/2026/em-sao-paulo-82-dos-idosos-sofreram-tentativas-de-golpes-virtuais/) | 2026 | Pesquisa nova (rodada anterior) | Estado de SP: 82% dos idosos com tentativa; 12% com conta ou empréstimo fraudulento; 68% acham impossível se proteger | Resposta a Marina, I2, P2, Dona Cida |
| 9 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Pesquisa nova (rodada anterior) | Documento com foto é o método mais usado; 21 de 25 não aferem no cadastro; 11 de 25 terceirizam | P3, Bia, Paula |
| 10 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Foto sobreposta na abertura de conta; desbancarizados como alvo principal | Edvaldo, Gerente, Sandra |
| 11 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Crítica a Rafael, P4, Gerente |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Gerente, Paula |
| 13 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) e [Graßl et al.](https://arxiv.org/pdf/2509.18210) | 2021-2022 | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento; o padrão decide | Elogios a Marina, Helena e Rafael, I3, P3, Dona Cida, Edvaldo, Bia |
| 14 | [Cetic.br, Privacidade e Proteção de Dados Pessoais 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais e 20% foram vítimas | Bia |
| 15 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Fim da autodeclaração; multa de até 10% do faturamento | P4, Bia, Paula |
| 16 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | A adoção precisou de capacitação dos cidadãos | Dona Cida, Dúvidas |
| 17 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Dona Cida |
| 18 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas no país | I1, P1, Dona Cida, Beto |
| 19 | [Serasa Experian, 10,8 milhões de tentativas de fraude até setembro](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/brasil-registrou-108-milhoes-de-tentativas-de-fraudes-ate-setembro-com-alta-de-286-aponta-serasa-experian/) | 2025 | Atividade 1 | 60% das tentativas de fraude em bancos e financeiras | Gerente |
| 20 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Beto, Sandra |
| 21 | [ANPD, Mecanismos confiáveis de aferição de idade: orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização e rastreio vedado; documento ainda preliminar | Paula |
| 22 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) e [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2024-2026 | Pesquisa prévia e Atividade 2 | Só a biometria Class 3 libera chaves do Keystore; sem ela, vale o bloqueio de tela | Dona Cida, Edvaldo, Bia |
| 23 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 2 | Revogação por lista, sem consultar o emissor a cada uso | P4, Gerente, Paula |
| 24 | [OpenID Foundation, HAIP 1.0 Final](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | P4, Gerente, Paula |
| 25 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Pesquisa prévia | Distingue chave sincronizada de chave presa ao aparelho | Resposta a Helena e Rafael, P3, Bia |
| 26 | [ITI, Resolução 114](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) | 2015 | Pesquisa prévia | Base do vínculo inicial biométrico na ICP-Brasil (PSBio) | Sandra |
