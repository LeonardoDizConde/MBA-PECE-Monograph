# Atividade 4: Jornadas dos usuários, crítica da rodada 1 (Caio Brandão Lemos, UX Researcher)

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- O objetivo do Edvaldo é "receber o pagamento na própria conta", e não "abrir conta". É o objetivo dele, independente do banco, como a atividade pede, e é melhor que o meu.
- O passo "passa a chave do irmão" mostra o atalho que ele já usa hoje. É esse atalho que a carteira precisa vencer.
- A jornada da Paula traz o lado de quem integra a prova de idade, que eu deixei de fora e que destrava as jornadas dos titulares.

**Críticas**

- Dona Cida e Lia saem das jornadas por já serem critério de lançamento [2]. Sem jornada, o teste no CRAS não sabe onde olhar: o critério diz o que medir, e a jornada diz onde a pessoa quebra.
- Na Bia, a "otimista" é a plataforma estimar a idade pelo uso. Para a usuária, isso é ser observada sem saber, o que ela teme ("quem mais fica sabendo?") [1]. Isso é opinião da minha área.
- A fonte [12] (TIC Domicílios) fala de impostos e taxas feitos pela internet, e não de conta em banco [1]. Ela não sustenta "vai à agência ou continua usando a conta do irmão".

### Helena Vasconcelos (Arquiteta)

**Elogios**

- A jornada da Bia depois do roubo do celular é um momento real e de risco que eu não tinha. A fonte diz o que ela afirma, inclusive o bloqueio do Android, que só vale quando o aparelho volta à internet [10].
- A anotação de que o reaproveitamento de idade entre plataformas é cômodo, mas permite cruzar onde a Bia esteve, é exatamente o tipo de "facilidade que custa dado" que eu vigio.
- A nota "válido não quer dizer que a pessoa é a descrita" vem antes do piloto da Gerente: é a pergunta de compreensão do verificador.

**Críticas**

- A jornada principal do Edvaldo segue sem quebra: a foto e a selfie passam de primeira. Os dados públicos mostram o contrário: 57% tiveram experiência ruim com selfie e documento, e 22,4% desistiram [3].
- Dona Cida e Lia viram só anotação. Quem mais depende de outra pessoa some do quadro que vai priorizar o MVP.
- Na Bia, "escolhe um dos métodos" esconde o que ela sente ao escolher. A dúvida de qual método ela prefere, bem posta nas dúvidas, merecia virar passo ou variação.

### Rafael Takahashi (Desenvolvedor)

**Elogios**

- A jornada da Lia termina "não fez sozinha", com a agência no meio. É a mesma conclusão que a minha, por outro caminho.
- A variação excepcional "entrega o celular desbloqueado a um estranho na agência" mostra que a saída assistida também tem risco.
- O teste com cinco aparelhos de entrada e cinco usuários de leitor de tela, antes de desenhar o vínculo, é o teste que eu proporia.

**Críticas**

- Dona Cida entra como variação do Edvaldo, "com a neta no lugar". O gatilho dela é diferente (o medo de golpe), e o ponto principal ("já foi, vó") se perde.
- As jornadas dos verificadores ficam todas de fora. Num produto de dois lados, o verificador também precisa entender o resultado [2].
- A fonte [14] não tem data e tem mais de cinco anos. A [13] é preprint sem revisão, como ele mesmo marca, e sustenta melhor o mesmo passo.

## Defesa e negociação

### Inegociáveis

1. **O que é:** Lia e Dona Cida têm jornada própria entre as priorizadas, e não só nota ou variação.
   - **Por que:** o critério de lançamento já decidido é que quem usa leitor de tela, celular de entrada ou tem pouco letramento conclua sozinho, com teste no CRAS [2]. A acessibilidade é obrigação legal (LBI e WCAG) [2]. Inclusão é prioridade do meu perfil.
   - **Importância para o produto:** o MVP nasce das jornadas priorizadas. Se elas não aparecem ali, o produto é desenhado para a Bia e testado no fim com a Dona Cida, quando mudar custa caro.
2. **O que é:** quando outra pessoa faz o passo por ela, a jornada diz isso, e o objetivo atingido não é contado como do titular.
   - **Por que:** a persona precisa que "nada saia sem a confirmação dela, e não de quem segura o celular" [1]. Idosos dependem da família para os apps do INSS [4]. A medida do objetivo 3 é a pessoa responder certo a "o que você acabou de compartilhar?" [2].
   - **Importância para o produto:** a carteira assina com a chave do aparelho. Se quem segura o celular confirma, o "válido" chega ao banco, mas o titular não decidiu nada.
3. **O que é:** a variação principal é a realista, com a quebra na captura do rosto e do documento, e o que vem do time sem fonte fica marcado como hipótese, com um jeito de testar.
   - **Por que:** a desistência no cadastro com selfie e documento é alta [3], e quem tem menos recursos termina no balcão [1]. Tratar suposição como fato é o que o meu perfil não aceita.
   - **Importância para o produto:** se a principal for a que dá certo, o MVP otimiza o caminho que já funciona e ignora onde as pessoas desistem.

### Pontos em disputa

**1. Dona Cida e Lia entre as jornadas**

- **Ponto:** as duas têm jornada própria?
- **Minha resposta:** sim, as duas.
- **Por que coloquei:** são as pessoas com mais chance de ficar de fora, e o lançamento depende delas [2].
- **Importância para o produto:** sem a jornada, o critério de lançamento vira um teste no fim, sem hipótese de onde falha.
- **Resposta dos demais:** Marina deixa as duas de fora, como critério. Helena as deixa como anotação. Rafael escreve a da Lia e funde a da Dona Cida com a do Edvaldo.
- **Minha posição:** não cedo (inegociável 1).
- **Proposta que eu assinaria:** Lia com jornada própria, como Rafael e eu já temos. Dona Cida com jornada curta, de até seis passos, focada no golpe e em quem confirma, sem repetir os passos do Edvaldo.

**2. Quem confirmou**

- **Ponto:** o objetivo é atingido quando outra pessoa faz o passo?
- **Minha resposta:** é atingido, mas não pela titular, e a jornada diz isso.
- **Por que coloquei:** a ajuda da neta ou do vizinho é o jeito que essas pessoas resolvem hoje [4], e a pessoa não sabe o que foi enviado (hipótese).
- **Importância para o produto:** é o ponto em que "o titular confirmou" pode ser falso, mesmo com a chave no aparelho.
- **Resposta dos demais:** Rafael traz isso em variações (Edvaldo e Lia). Marina e Helena não tratam.
- **Minha posição:** não cedo (inegociável 2).
- **Proposta que eu assinaria:** nas jornadas de Dona Cida e Lia, o objetivo atingido diz quem fez. Na do Edvaldo, basta a variação excepcional, como Rafael já escreveu.

**3. Objetivo do Edvaldo**

- **Ponto:** "abrir uma conta" ou "receber o pagamento na própria conta"?
- **Minha resposta:** abrir uma conta para receber pagamentos.
- **Por que coloquei:** a abertura é onde ele quebra.
- **Importância para o produto:** pouca: o passo de abrir a conta continua na jornada.
- **Resposta dos demais:** Marina usa "receber o pagamento dos bicos por Pix na própria conta". Helena e Rafael, como eu.
- **Minha posição:** cedo. O objetivo da Marina é o dele, e não o do banco.
- **Proposta que eu assinaria:** a da Marina, com o passo "usa a chave de um parente ou vizinho" logo no início.

**4. Variação principal do Edvaldo**

- **Ponto:** a principal passa de primeira ou quebra na captura?
- **Minha resposta:** quebra: repete a foto, recebe novo pedido sem explicação e tenta no dia seguinte [3].
- **Por que coloquei:** os dados de desistência [3] e a experiência de teste com aparelhos de entrada.
- **Importância para o produto:** a carteira precisa ganhar exatamente nesse passo.
- **Resposta dos demais:** Marina e Rafael também põem a quebra na principal. Helena deixa a quebra só na pessimista.
- **Minha posição:** não cedo (inegociável 3).
- **Proposta que eu assinaria:** a principal tem ao menos uma recusa da foto ou da selfie sem explicação, como em três das quatro versões.

**5. Gerente do funil: objetivo**

- **Ponto:** "reduzir a fraude sem perder conversão" ou "saber o que o aprovado garante"?
- **Minha resposta:** saber se um "aprovado" quer dizer que era a pessoa.
- **Por que coloquei:** o verificador também precisa entender o resultado, e a persona precisa saber o que o "válido" garante [1].
- **Importância para o produto:** se ela espera do "válido" o que ele não garante, ela culpa a carteira pela próxima fraude.
- **Resposta dos demais:** Marina e Helena usam reduzir a fraude sem perder conversão. Rafael não escreve.
- **Minha posição:** cedo em parte. O objetivo dela é o da Marina e da Helena, e a jornada delas tem mais fonte que a minha, que é quase toda hipótese.
- **Proposta que eu assinaria:** o objetivo de Marina e Helena, com um passo em que ela pergunta o que o resultado do fornecedor garantiu, como Helena já anota.

**6. Jornada da Paula**

- **Ponto:** a jornada da Paula entra?
- **Minha resposta:** não escrevi.
- **Por que coloquei:** priorizei o banco do lado verificador.
- **Importância para o produto:** sem a Paula, a jornada da Bia não tem quem integre a prova de idade.
- **Resposta dos demais:** só Marina a escreve.
- **Minha posição:** cedo. O conteúdo é de negócio e regulação, área da PO.
- **Proposta que eu assinaria:** entra a jornada da Paula como Marina escreveu. Peço só que a variação excepcional (quem não tem documento) fique na lista priorizada.

**7. Bia depois do roubo do celular**

- **Ponto:** a jornada do roubo entra?
- **Minha resposta:** não escrevi.
- **Por que coloquei:** não priorizei a recuperação.
- **Importância para o produto:** é uma dor da persona [1], e a saída pela pessoa de confiança [10] repete o padrão de depender de alguém.
- **Resposta dos demais:** Helena e Rafael escrevem, com passos parecidos e fontes conferidas [10].
- **Minha posição:** cedo.
- **Proposta que eu assinaria:** a jornada entra, com o passo crítico no intervalo entre o roubo e o alerta, e a pessimista em que ela depende de uma pessoa de confiança.

**8. Bia: o que é "otimista" na prova de idade**

- **Ponto:** a estimativa de idade pelo uso, ou a idade reaproveitada entre plataformas, é otimista?
- **Minha resposta:** otimista é não repetir a prova naquele serviço [6].
- **Por que coloquei:** a Bia teme que alguém saiba onde ela esteve [1], e quem desistiu da prova no Reino Unido não queria compartilhar dados ou desconfiava do terceiro [6].
- **Importância para o produto:** a carteira não deve copiar uma "facilidade" que rastreia a pessoa.
- **Resposta dos demais:** Marina põe a estimativa pelo uso como otimista. Helena põe o reaproveitamento como excepcional e anota o risco de cruzamento.
- **Minha posição:** cedo em parte. A variação entra, mas como excepcional, com a nota do risco.
- **Proposta que eu assinaria:** a forma da Helena: excepcional, com a nota de que é cômodo e permite cruzar onde ela verificou.

### Pontos de acordo

- As jornadas descrevem o que a pessoa faz hoje, sem a carteira.
- Edvaldo e Bia (prova de idade) estão nas quatro versões.
- Fotografar o documento e tirar a selfie são o ponto de quebra dos titulares.
- A conta aberta no nome do Edvaldo por fraude é variação excepcional.
- "Aceita os termos sem ler" é passo de quem quer acabar logo.
- Lia termina dependendo de outra pessoa ou da agência (Rafael e eu).
- O teste rápido com cinco pessoas em aparelho de entrada e com leitor de tela antes de desenhar o vínculo.

## Posição e convergência

- **Cedo:** o objetivo do Edvaldo (Marina), o objetivo da Gerente (Marina e Helena), a entrada da Paula (Marina) e do roubo do celular (Helena e Rafael), e a variação de idade reaproveitada como excepcional (Helena).
- **Não cedo:** jornada própria para Lia e Dona Cida (inegociável 1), dizer quem confirmou (inegociável 2), e a quebra na captura na variação principal (inegociável 3).
- **O que mudou:** novo objetivo do Edvaldo, com o atalho da chave de outra pessoa; Dona Cida mais curta; nova jornada da Bia depois do roubo; Gerente com o objetivo de reduzir a fraude; a Paula fica com a versão da PO.

## Versão remontada

Priorizo os titulares pelo risco de ficar de fora, e no lado verificador o banco. A jornada da Paula da plataforma é a da PO. Todas descrevem como a pessoa faz **hoje**, sem a carteira.

### Jornada: Edvaldo do bico e receber o pagamento dos bicos por Pix na própria conta

| Passo | Descrição |
|---|---|
| Ponto de partida | Termina uma entrega, e o cliente pergunta qual é a chave Pix dele |
| 1 | Passa a chave de um parente ou vizinho, porque não tem conta própria (hipótese) [1] |
| 2 | À noite, no Wi-Fi do vizinho, pergunta a um colega qual banco abre conta na hora [1] |
| 3 | Apaga fotos e apps para liberar espaço e baixa o app do banco [1] |
| 4 | Preenche nome, CPF e endereço e aceita os termos sem ler [1] |
| 5 | Fotografa o documento com a câmera trincada e repete por causa do reflexo [1][3] |
| 6 | Tira a selfie e recebe um pedido de nova foto, sem saber o que deu errado [1][3] |
| 7 | Tenta de novo no dia seguinte, com mais luz |
| 8 | Recebe a conta aprovada e cria a chave Pix |
| Objetivo atingido | Recebe o próximo bico na própria conta |

**Variações**

- **Principal:** a da tabela, com uma recusa e um dia de espera. Os passos 5 a 7 existem porque o banco tem de verificar a identidade na abertura (Res. CMN 4.753) [2].
- **Pessimista:** a selfie ou o documento são recusados de novo, e ele desiste ou segue com a chave do parente. Numa avaliação de dez bancos digitais, 22,4% desistiram do cadastro [3].
- **Excepcional:** descobre que já existe uma conta no nome dele, aberta com documento fraudado [1].
- **Excepcional:** quem mora com ele faz o cadastro no celular dele e passa a saber a senha (hipótese) [1].

### Jornada: Dona Cida do pré-pago e confirmar o cadastro que pediram, sem cair em golpe

| Passo | Descrição |
|---|---|
| Ponto de partida | Vê na TV que aposentados precisam confirmar dados pelo aplicativo [4] |
| 1 | Recebe no WhatsApp uma mensagem parecida, não sabe se é golpe e não clica [1][4] |
| 2 | Liga para a neta e espera ela ter tempo de ir até a casa dela [4] |
| 3 | Vê a neta recuperar a senha esquecida e digitar tudo por ela [4] |
| 4 | Segura o celular para a selfie, a mão treme, e repete algumas vezes (hipótese) [1] |
| 5 | Pergunta o que foi enviado e ouve "já foi, vó" (hipótese) |
| Objetivo atingido | O cadastro está confirmado, mas por outra pessoa, que agora conhece a senha |

**Variações**

- **Pessimista:** o rosto não é reconhecido, e ela tenta o 135 ou o balcão, que exige agendamento [4].
- **Excepcional:** a mensagem era golpe, e ela clicou antes de falar com a neta [1].
- **Otimista:** recebe apoio presencial uma vez e depois faz sozinha, como na capacitação do Butão [1].

### Jornada: Lia do leitor de tela e abrir uma conta sozinha

| Passo | Descrição |
|---|---|
| Ponto de partida | Um contratante pede que ela receba numa conta no próprio nome (hipótese) |
| 1 | Pergunta a um grupo de pessoas cegas qual banco funciona com leitor de tela (hipótese) |
| 2 | Baixa o app e navega por gestos, voltando a campos lidos fora de ordem (hipótese) [1] |
| 3 | Fotografa o documento sem saber se ele está enquadrado (hipótese) |
| 4 | Chega à selfie, que pede "centralize o rosto", sem guia de voz [1] |
| 5 | Tenta várias vezes, girando o celular às cegas [1] |
| 6 | Pede a uma pessoa próxima que enquadre o rosto por ela [1] |
| Objetivo atingido | Abre a conta, mas dependeu de outra pessoa numa etapa de segurança |

**Variações**

- **Pessimista:** o app desconfia das várias tentativas e manda ela ir à agência, onde entrega o celular desbloqueado a um estranho (hipótese) [1].
- **Otimista:** o app dá orientação sonora de posição e distância do rosto, como a Bradesco Saúde adotou nos reembolsos, e ela termina sozinha [5].

O app tem de ser acessível por lei (LBI e WCAG), e quem é barrado precisa de vínculo assistido na AR [2].

### Jornada: Bia do Pix e entrar numa plataforma que passou a pedir prova de idade

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus, abre o app de jogos para jogar com os amigos |
| 1 | Um recurso aparece bloqueado com o pedido de provar que tem mais de 18 [1][9] |
| 2 | Fotografa o documento com foto, o método mais usado nas plataformas no Brasil [9] |
| 3 | Percebe que a checagem é feita por uma empresa que ela não conhece (hipótese) [9] |
| 4 | Hesita, pensando em quantas empresas já têm o rosto dela [1] |
| 5 | Faz a selfie, quando pedem junto, e aceita os termos sem ler [1][9] |
| Objetivo atingido | O recurso é liberado e ela volta ao jogo |

**Variações**

- **Pessimista:** a foto é recusada ou ela não quer entregá-la, e desiste (hipótese). No Reino Unido, entre quem largou serviços pela prova de idade, 76% não queriam compartilhar dados e 71% não confiavam no terceiro [6].
- **Otimista:** a plataforma guarda o resultado, e ela não repete a prova naquele serviço [6].
- **Excepcional:** outra plataforma pede tudo de novo, e ela entrega documento e selfie a mais um serviço [1].
- **Excepcional:** o fornecedor reaproveita a idade confirmada em outra plataforma; é cômodo, mas permite saber onde ela verificou (hipótese).

A prova existe porque o ECA Digital não aceita autodeclaração [1][2].

### Jornada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular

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

### Jornada: Gerente do funil e reduzir a fraude na abertura de conta sem perder clientes

| Passo | Descrição |
|---|---|
| Ponto de partida | Na reunião semanal, vê no painel uma alta de contas abertas com documento falso (hipótese) [1] |
| 1 | Pede à prevenção à fraude os casos que passaram com "aprovado" do fornecedor (hipótese) |
| 2 | Descobre que a selfie foi só comparada ao documento e que ninguém revisou, porque só as exceções vão a uma pessoa [7][8] |
| 3 | Pergunta se o "aprovado" garantia que era o dono do documento, já que deepfake engana a checagem [8] |
| 4 | Leva ao jurídico e ao compliance quem responde pela conta fraudulenta (hipótese) [2] |
| 5 | Busca alternativas e roda um piloto com parte dos cadastros (hipótese) |
| Objetivo atingido | Compara conversão e fraude com o fluxo atual e decide o que fica (hipótese) |

**Variações**

- **Principal:** a da tabela. Leva meses, porque cada passo depende de outra área (hipótese).
- **Pessimista:** aperta as regras do cadastro, e clientes verdadeiros recusados sem motivo claro desistem; ela só vê o abandono no painel (hipótese) [1].
- **Otimista:** o caso cai como exceção, e uma pessoa revisa antes da aprovação [7].

### Notas para a discussão

- **Onde quebra:** nos titulares, na captura do rosto ou do documento, e a saída é pedir ajuda ou ir ao balcão [1][3][4]. Na Bia, também na desconfiança de entregar dados [6]. Na Gerente, no que o "aprovado" não garante.
- **Quem confirmou:** Dona Cida, Lia e, na variação, Edvaldo chegam ao objetivo com outra pessoa no controle. Pergunta para o time: quem confirmou é o titular ou quem segurava o celular? [1]
- **Como testar rápido:** acompanhar cinco pessoas de um CRAS e cinco usuários de leitor de tela abrindo uma conta real no próprio celular e anotar onde pedem ajuda (hipótese de método) [2]. No banco, pedir a cinco pessoas que expliquem o que o último "aprovado" garantiu (hipótese de método).
- **Limites das fontes:** os dados de desistência são de 2019, em São Paulo, com amostra pequena [3]. Os de abandono na prova de idade são do Reino Unido [6]. Os do "aprovado" vêm de fornecedores [7][8]. Valem como indício.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Personas (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Perfis, dores e hipóteses das personas, com as fontes delas (TIC Domicílios, Serasa, Butão, ECA Digital, 917 mil celulares) | Críticas, inegociáveis, todas as jornadas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Critério de lançamento no CRAS, LBI e WCAG, Res. CMN 4.753, vínculo assistido, objetivo 3 | Inegociáveis, pontos 1 e 2, Edvaldo, Lia, Gerente, notas |
| 3 | [Baguete, usuário acha cadastro de bancos digitais ruim](https://www.baguete.com.br/public/noticias/usuario-acha-cadastro-de-bancos-digitais-ruim) | 2019 | Pesquisa nova | 57% tiveram experiência ruim com selfie e documento; 22,4% desistiram | Crítica à Helena, inegociável 3, ponto 4, Edvaldo |
| 4 | [Folha PE, idosos enfrentam barreiras digitais no INSS](https://www.folhape.com.br/noticias/idosos-enfrentam-barreiras-digitais-para-acessar-servicos-do-inss/414927/) | 2025 | Pesquisa nova | Aviso só pelo app, senha difícil, dependência da família, balcão com agendamento, medo de golpe | Inegociável 2, ponto 2, Dona Cida |
| 5 | [Baguete, Bradesco Saúde adapta biometria facial para cegos](https://www.baguete.com.br/noticias/bradesco-saude-adapta-biometria-facial-para-cegos) | 2025 | Pesquisa nova | Orientação sonora de posição e distância do rosto | Lia |
| 6 | [Ofcom, Report on the use of age assurance](https://assets.publishing.service.gov.uk/media/6a5770ae6d6d5c7e2845c9d0/Web-_accessible_Report_on_the_use_of_age_assurance_1.pdf) | 2026 | Pesquisa nova | Serviços guardam o resultado; 76% não queriam compartilhar dados e 71% desconfiam do terceiro | Ponto 8, Bia (idade), notas |
| 7 | [Serasa Experian, Onboarding digital](https://www.serasaexperian.com.br/conteudos/onboarding-digital-mais-aprovacao-e-eficiencia/) | 2026 | Pesquisa nova | Aprovação automática; só exceções vão a revisão. Texto de fornecedor | Gerente |
| 8 | [Startupi, onboarding além da selfie](https://startupi.com.br/cadastro-inteligente-por-que-o-onboarding-financeiro-precisa-evoluir-alem-da-selfie/) | 2026 | Pesquisa nova | A selfie compara rosto e documento; deepfake reduz a eficácia. Opinião de fornecedor | Gerente |
| 9 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Pesquisa nova | Documento com foto é o método mais usado; 11 de 25 terceirizam | Bia (idade) |
| 10 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova (conferência da fonte de Helena) | Bloqueio remoto, Celular Seguro, operadora, boletim e senhas; pessoa de confiança; bloqueio do Android só com internet | Elogio à Helena, ponto 7, Bia (roubo) |
| 11 | [Canaltech, Celular Seguro](https://canaltech.com.br/smartphone/celular-seguro-como-bloquear-celular-com-app-do-governo/) | 2023 | Pesquisa nova (conferência da fonte de Rafael) | Alerta pela conta gov.br; pessoas de confiança podem bloquear. Pode estar desatualizada | Bia (roubo) |
