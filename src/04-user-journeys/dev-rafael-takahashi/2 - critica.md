# Atividade 4: Jornadas dos usuários, crítica da rodada 1 (Rafael Takahashi, Desenvolvedor Mobile)

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- As jornadas da Gerente do funil e da Paula mostram o que a minha versão não mostrava: sem o verificador, nenhuma jornada de titular acontece com a carteira. É o argumento que me faz incluí-las.
- O calendário do ECA Digital (sanções em novembro de 2026, fiscalização em janeiro de 2027) é uma restrição com data, que pesa também no prazo técnico [17].
- Na jornada do Edvaldo, os passos 5 e 6 separam a foto do documento da selfie, cada um com a própria falha. É o nível certo para enxergar onde a câmera ruim derruba o fluxo.

**Críticas**

- Não há jornada de roubo ou de troca de aparelho. É ali que o atacante entra no fluxo de recuperação, e a chave presa ao hardware obriga a refazer o vínculo [1][15].
- Lia e Dona Cida saem como "critério de lançamento", mas um critério sem jornada não mostra onde a captura do rosto falha. A prova de vida pode barrar quem é cego [13].
- No passo 4 da Paula, "a ANPD cita a ZKP como melhor caminho" vai além da fonte: o "padrão ouro" vem de especialistas, e a ANPD a cita como dica, em documento preliminar [17]. A atividade 2 registra a ZKP como exemplo, e não como obrigação [1].

### Caio Brandão (UX Researcher)

**Elogios**

- A jornada da Dona Cida mostra melhor do que a minha o ataque que mais temo: "quem confirmou?" é outra pessoa, que agora conhece a senha. Isso é um ponto de falha técnico, e não só de usabilidade.
- A variação otimista da Lia traz um caso real de captura guiada por som de posição e distância do rosto [18]. Prova que a alternativa existe, embora sem dado de resultado.
- A jornada da Gerente pergunta o que o "aprovado" garante, que é a mesma pergunta do nosso "válido" [1].

**Críticas**

- Também não há jornada de roubo ou troca de aparelho, o caminho alternativo mais atacado [15].
- A fonte [4] dele sobre idosos no INSS não fala de golpe nem de mensagem no WhatsApp: fala de aviso só pelo app, senha gov.br, ajuda da família e agendamento pelo 135 [19]. O medo de golpe da Dona Cida tem de vir das personas [2].
- A jornada da Gerente tem quase todos os passos como hipótese e termina "não atingido". Serve como variação, mas não como jornada principal do verificador.

### Helena Vasconcelos (Arquiteta de Soluções)

**Elogios**

- A jornada do roubo coincide com a minha e acrescenta o ponto técnico que importa: o tempo entre o roubo e o bloqueio, e o bloqueio do Android que só pega quando o aparelho volta à internet [16].
- A anotação sobre o reuso de idade entre plataformas parceiras aponta a correlação que a carteira ainda não impede [1][20].
- A pergunta "como Bia revoga a credencial antiga, e quem pode pedir isso por ela?" é o requisito que a recuperação precisa responder.

**Críticas**

- No Edvaldo, o passo 5 junta documento e selfie num passo sem falha. Isso esconde o ponto em que a câmera ruim e a prova de vida derrubam o fluxo em aparelho barato [5].
- A Lia sai da versão. A captura sem visão vira anotação, mas é a jornada que testa a proteção contra vídeo injetado com quem usa leitor de tela, como a equipe decidiu [1].
- Na variação excepcional do roubo, a fonte diz que o Wi-Fi ainda abre apps quando só o IMEI está bloqueado; o Celular Seguro congela os apps financeiros [16]. A frase está certa, mas convém dizer que é o bloqueio de IMEI.

## Defesa e negociação

### Inegociáveis

1. **O que é:** a jornada de roubo ou troca de aparelho fica entre as priorizadas.
    - **Por que:** a chave presa ao hardware nunca é copiada, então perder o aparelho obriga a refazer o vínculo [1]. Hoje o atacante entra justamente pela recuperação, pelo chip trocado que recebe os códigos de redefinição [15], e pelo intervalo até o bloqueio [16].
    - **Importância para o produto:** se a jornada não está no mapa, a recuperação vira o caminho mais fraco e é desenhada às pressas depois do lançamento, como o liveness do Butão (opinião da minha área).
2. **O que é:** as jornadas priorizadas incluem a pessoa com celular de entrada (Edvaldo) e a que usa leitor de tela (Lia), com o passo de captura de documento e de rosto visível como ponto de falha.
    - **Por que:** documento escuro ou cortado está entre as principais causas de reprovação [5], e a prova de vida mais rígida aprofunda a barreira para quem é cego [13]. A equipe decidiu que a proteção contra vídeo injetado só vale depois de testada com esse público [1].
    - **Importância para o produto:** o vínculo inicial da carteira herda as mesmas dependências de câmera e espaço. Sem essas jornadas, testamos só no celular de ponta.
3. **O que é:** as variações do caminho alternativo ficam registradas: quem conhece o PIN e confirma pelo titular, a conta aberta por fraude no nome dele e a recuperação que depende do aparelho perdido.
    - **Por que:** o atacante procura o fallback, e não o fluxo principal [15]. A atividade 3 já levou o "terceiro que conhece o PIN" à modelagem de ameaças [2].
    - **Importância para o produto:** são as entradas do modelo de ameaças do app. Se saem da jornada, saem do teste.

### Pontos em disputa

**1. Jornada de roubo ou troca de aparelho**

- **Ponto:** incluir ou não a jornada de recuperar o acesso depois do roubo do celular.
- **Minha resposta:** incluir, com a Bia.
- **Por que coloquei:** é o momento em que a pessoa mais depende de um caminho alternativo, e é por ele que o golpe do chip entra nas contas [15].
- **Importância para o produto:** define a recuperação por novo vínculo e a revogação da credencial antiga antes que o ladrão a use [1].
- **Resposta dos demais:** Helena inclui; Marina e Caio não.
- **Minha posição:** não cedo (inegociável 1). Cedo em parte na forma: pode ficar como jornada excepcional priorizada, e não principal.
- **Proposta que eu assinaria:** uma jornada de roubo, a da Bia, juntando a minha e a da Helena, marcada como excepcional priorizada. Ela não concorre com os primeiros casos de uso; só garante que a recuperação entra no MVP.

**2. Jornadas dos verificadores (Gerente do funil e Paula)**

- **Ponto:** escrever ou não as jornadas de quem recebe a prova.
- **Minha resposta:** deixei de fora, por serem da área da PO.
- **Por que coloquei:** quis focar onde o aparelho falha.
- **Importância para o produto:** sem o verificador integrado, nenhuma jornada de titular acontece (argumento da Marina).
- **Resposta dos demais:** Marina escreve as duas; Helena e Caio, só a Gerente.
- **Minha posição:** cedo. O ganho para o objetivo supera a minha perda, e o tema é da PO.
- **Proposta que eu assinaria:** Gerente e Paula entram com os passos da Marina. Na Gerente, a pergunta do Caio sobre o que o "aprovado" garante vira variação.

**3. Dona Cida**

- **Ponto:** jornada própria da Dona Cida ou só variação da do Edvaldo.
- **Minha resposta:** variação da do Edvaldo, com a neta no lugar de quem mora com ele.
- **Por que coloquei:** a jornada de conta era parecida.
- **Importância para o produto:** a jornada do Caio mostra o terceiro que confirma pelo titular, um ponto do meu inegociável 3.
- **Resposta dos demais:** Caio inclui; Marina e Helena não.
- **Minha posição:** cedo. A versão do Caio mostra o ataque melhor do que a minha.
- **Proposta que eu assinaria:** a jornada do Caio, com as fontes corrigidas: o medo de golpe vem das personas [2] e a ajuda da família e o 135 vêm da matéria do INSS [19].

**4. Lia do leitor de tela**

- **Ponto:** incluir ou não a jornada da Lia.
- **Minha resposta:** incluir.
- **Por que coloquei:** a prova de vida que barra quem é cego é um ponto de falha técnico e de segurança [13].
- **Importância para o produto:** é a jornada que testa a proteção contra vídeo injetado com o público que ela pode barrar [1].
- **Resposta dos demais:** Caio inclui; Marina e Helena não.
- **Minha posição:** não cedo (inegociável 2).
- **Proposta que eu assinaria:** manter a Lia, com a otimista do Caio, guiada por som de posição e distância do rosto [18].

**5. Detalhe do passo de captura**

- **Ponto:** foto do documento e selfie num só passo ou em passos separados, com a falha.
- **Minha resposta:** passos separados, cada um com a sua falha.
- **Por que coloquei:** falham por motivos diferentes: o documento pela luz e pelo corte [5], a selfie pela câmera e pela prova de vida [13].
- **Importância para o produto:** mostra onde o aparelho barato trava e onde o vínculo da carteira vai travar também.
- **Resposta dos demais:** Marina e Caio separam; Helena junta.
- **Minha posição:** não cedo (inegociável 2), mas cedo na redação.
- **Proposta que eu assinaria:** dois passos curtos, documento e selfie, com a falha nas variações quando o passo ficar longo.

**6. Método de prova de idade da Bia**

- **Ponto:** qual método a Bia escolhe.
- **Minha resposta:** documento com foto.
- **Por que coloquei:** é o método mais usado [8].
- **Importância para o produto:** pouca; o que importa é que ela entrega rosto ou documento a um terceiro.
- **Resposta dos demais:** Marina escolhe a selfie; Caio o documento; Helena deixa a escolha aberta.
- **Minha posição:** cedo. É forma, e não inegociável.
- **Proposta que eu assinaria:** a da Helena: escolhe entre selfie, documento e cartão [20], com o reuso entre plataformas parceiras como variação, porque mostra a correlação [20].

### Pontos de acordo

- Todas as jornadas descrevem como a pessoa faz hoje, sem a carteira.
- Edvaldo e a abertura de conta, e Bia e a prova de idade, estão nas quatro versões.
- A conta aberta por fraude no nome do Edvaldo é variação em todas [6].
- A desistência na captura e a ida ao balcão são a variação pessimista em todas.
- A Sandra da AR é persona de apoio e não ganha jornada.

## Posição e convergência

- **Cedo:** incluo as jornadas da Gerente e da Paula, a da Dona Cida no formato do Caio e o método de idade aberto da Helena.
- **Não cedo:** a jornada de roubo (como excepcional priorizada), a jornada da Lia e o passo de captura dividido em documento e selfie.
- **Mudou da versão atual para a remontada:** entram Dona Cida, Gerente e Paula; a Bia escolhe o método; o roubo ganha o tempo até o bloqueio e o golpe do chip; a Lia ganha a otimista com som.

## Versão remontada

A atividade 3 não priorizou personas. Ordem: os dois primeiros casos de uso, abertura de conta e prova de idade, do lado do titular e do verificador [1]; depois Dona Cida e Lia, que testam o critério de lançamento; por fim, o roubo do celular, como excepcional priorizada. Todas descrevem como a pessoa faz **hoje**, sem a carteira.

### Jornada: Edvaldo do bico e abrir uma conta para receber pagamentos

| Passo | Descrição |
|---|---|
| Ponto de partida | Um cliente quer pagar o conserto por Pix, e Edvaldo não tem conta (hipótese) [2] |
| 1 | Passa a chave Pix de um parente para receber naquele dia (hipótese) |
| 2 | À noite, no Wi-Fi de casa, procura um banco que "abre conta na hora" [2][3] |
| 3 | Apaga fotos e apps para conseguir baixar o app do banco (hipótese) [2] |
| 4 | Preenche CPF, nome e endereço |
| 5 | Fotografa o documento, que volta reprovado por estar escuro ou cortado [5] |
| 6 | Tira a selfie, que o banco compara com a foto do documento [4] |
| 7 | Espera a análise do cadastro (hipótese) |
| Objetivo atingido | Recebe a conta aprovada e passa a própria chave Pix ao cliente |

**Variações**

- **Realista (principal):** a câmera ruim não foca, a selfie reprova sem explicar e ele termina na agência, como as classes DE costumam terminar no balcão o que começam online [2][3].
- **Pessimista:** o cadastro é negado porque já há uma conta aberta no nome dele por fraude de documento [6]. Vai à agência e registra boletim de ocorrência (hipótese).
- **Excepcional:** o pacote de dados acaba no envio da selfie, fora do Wi-Fi, e ele recomeça do zero (hipótese) [3].
- **Excepcional:** quem mora com ele faz o cadastro no celular dele e passa a saber o PIN (hipótese) [2].

### Jornada: Bia do Pix e provar que tem mais de 18 anos numa plataforma

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus, tenta usar o chat de um app de jogos, que passou a pedir prova de idade [7][20] |
| 1 | Vê as opções: selfie, documento com foto ou cartão de crédito [20] |
| 2 | Escolhe um dos métodos; o documento com foto é o mais oferecido [8] |
| 3 | Envia o que o método pede, às vezes a selfie junto do documento [8] |
| 4 | Aceita os termos do fornecedor que faz a checagem, sem ler [2][8] |
| 5 | Espera o resultado (hipótese) |
| Objetivo atingido | Usa o chat liberado |

**Variações**

- **Otimista:** a plataforma estima a idade pela navegação, e ela não envia nada [20].
- **Pessimista:** a checagem reprova ou demora, e ela entra pela conta de um amigo ou troca de plataforma (hipótese).
- **Excepcional:** o fornecedor reaproveita a idade já confirmada em outra plataforma parceira [20]. É cômodo, mas o fornecedor passa a saber onde ela se verificou.
- **Excepcional:** ela para no passo 3 ao pensar "quantas empresas já têm a foto do meu rosto?" e desiste [2].

### Jornada: Gerente do funil e reduzir a fraude cadastral sem perder conversão

| Passo | Descrição |
|---|---|
| Ponto de partida | Na reunião semanal, vê subir no painel a fraude com foto sobreposta e deepfake [6][23] |
| 1 | Pede à prevenção à fraude os casos que passaram pelo fornecedor atual (hipótese) |
| 2 | Pergunta ao jurídico se um novo método cumpre a Res. CMN 4.753 [21] |
| 3 | Pede ao time técnico a estimativa de integrar mais um fornecedor, que pesa no custo [22] |
| 4 | Roda uma prova de conceito com parte dos cadastros, contra o fluxo atual (hipótese) |
| 5 | Leva conversão e fraude ao comitê com o jurídico e o compliance (hipótese) |
| Objetivo atingido | Aprova a mudança e vê a fraude cair sem queda da conversão |

**Variações**

- **Pessimista:** o custo de integração não fecha ou o jurídico não tem certeza da norma, e ela aperta as regras do fornecedor atual, o que derruba a conversão (hipótese) [21][22].
- **Excepcional:** uma conta "aprovada" era fraude, e ela descobre que não sabe o que o "aprovado" conferiu (hipótese).
- **Excepcional:** um deepfake passa pelo fornecedor atual e a prova de conceito vira urgência [23].

### Jornada: Paula da plataforma e cumprir o ECA Digital sem perder usuários

| Passo | Descrição |
|---|---|
| Ponto de partida | O jurídico avisa que a autodeclaração de idade não vale mais [7] |
| 1 | Anota o prazo: sanções a partir de novembro de 2026 e fiscalização em janeiro de 2027 [17] |
| 2 | Mapeia em quais recursos precisa aferir a idade, como o chat [8][20] |
| 3 | Compara selfie, documento, cartão e estimativa pela navegação [20] |
| 4 | Lê as orientações preliminares da ANPD, que vedam rastrear o usuário e citam a ZKP como dica [17] |
| 5 | Contrata um fornecedor pronto, como 11 de 25 serviços já fazem [8] |
| 6 | Libera a checagem e acompanha abandono e reclamações (hipótese) |
| Objetivo atingido | Mostra ao jurídico que cumpre a lei sem perda relevante de usuários |

**Variações**

- **Principal:** cumpre com documento e selfie, mas o dado sensível fica com ela ou com o fornecedor (hipótese) [17].
- **Pessimista:** a regra final da ANPD sai diferente da preliminar, e ela refaz a escolha perto do início das sanções [17].

### Jornada: Dona Cida do pré-pago e confirmar um cadastro que pediram, sem cair em golpe

| Passo | Descrição |
|---|---|
| Ponto de partida | Recebe um aviso de que precisa confirmar dados pelo aplicativo [19] |
| 1 | Não sabe se o aviso é verdadeiro ou golpe e não clica [2] |
| 2 | Liga para a neta pedindo ajuda [2][19] |
| 3 | Espera a neta ter tempo de ir até a casa dela (hipótese) |
| 4 | Dita o CPF enquanto a neta recupera a senha gov.br e digita tudo [19] |
| 5 | Segura o celular para a selfie, a mão treme, e repete (hipótese) [2] |
| 6 | Pergunta o que foi enviado e ouve "já foi, vó" (hipótese) |
| Objetivo atingido | O cadastro está confirmado, mas feito pela neta, que agora conhece a senha e o PIN |

**Variações**

- **Pessimista:** o rosto não é reconhecido, e ela precisa agendar atendimento presencial pelo 135 (hipótese) [19].
- **Excepcional:** o aviso era golpe, e ela clicou antes de falar com a neta [2].
- **Otimista:** recebe apoio presencial uma vez e depois faz sozinha [2].

### Jornada: Lia do leitor de tela e abrir uma conta sozinha

| Passo | Descrição |
|---|---|
| Ponto de partida | Um banco anuncia condições melhores e Lia decide abrir conta nele (hipótese) |
| 1 | Baixa o app e confere com o leitor de tela se os botões têm nome [2] |
| 2 | Preenche os dados pelo leitor de tela |
| 3 | Pede a alguém para fotografar o documento (hipótese) |
| 4 | Tenta a selfie com prova de vida, que pede "centralize o rosto" sem guia de voz [13][14] |
| 5 | Falha algumas vezes, e o app manda ir à agência [2] |
| 6 | Vai à agência com um acompanhante e confirma a identidade no balcão (hipótese) |
| Objetivo atingido | Tem a conta aberta, mas não fez sozinha |

**Variações**

- **Principal:** a de cima, com final só em parte feliz.
- **Pessimista:** as falhas seguidas fazem o app tratar o cadastro como suspeito e travá-lo; verificação mais rígida contra fraude piora a barreira para quem é cego [13].
- **Excepcional:** entrega o celular desbloqueado a um estranho para enquadrar o rosto, e expõe os dados [2].
- **Otimista:** o app orienta por som a posição e a distância do rosto, e ela termina sozinha [18].

### Jornada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular (excepcional priorizada)

| Passo | Descrição |
|---|---|
| Ponto de partida | Levam o celular dela no ônibus, um dos cerca de 917 mil roubados ou furtados em 2024 [9] |
| 1 | Pede um celular emprestado e liga à operadora para bloquear a linha [10] |
| 2 | Entra no gov.br em outro aparelho e emite o alerta no Celular Seguro, que congela os apps financeiros [11][16] |
| 3 | Bloqueia o aparelho pela conta Google, que só trava quando ele volta à internet [16] |
| 4 | Registra o boletim de ocorrência online [11] |
| 5 | Compra outro celular e pega um chip novo na operadora (hipótese) |
| 6 | Reinstala os apps e, em cada banco, valida o aparelho novo com uma selfie [4] |
| 7 | Troca as senhas, porque o bloqueio do IMEI não apaga os dados do aparelho roubado [12] |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal:** a de cima; cada banco e cada serviço é um passo 6 separado (hipótese).
- **Pessimista:** o ladrão viu o padrão de desbloqueio e usa os apps antes do passo 2 (hipótese) [2].
- **Excepcional:** o golpista pede um chip novo na operadora em nome dela e recebe os códigos de redefinição de senha [15].
- **Excepcional:** o código de confirmação do gov.br chega no próprio celular roubado, e ela não consegue entrar; vai à agência (hipótese).
- **Otimista:** uma pessoa de confiança já cadastrada no Celular Seguro emite o alerta na hora [11][16].

### Notas para a discussão

- **Pontos de falha (visão técnica):** a câmera ruim e a falta de espaço (Edvaldo); a prova de vida que barra quem é cego (Lia) [13]; o terceiro que conhece o PIN (Edvaldo e Dona Cida); a recuperação que passa pelo chip ou pelo aparelho perdido (Bia, roubo) [15].
- **Pergunta para a arquitetura:** no roubo, como a credencial antiga é revogada antes do novo vínculo, e quem pode pedir isso pela titular?
- **Teste proposto:** passar as jornadas de Edvaldo e Lia, como são hoje, em cinco aparelhos de entrada e com cinco usuários de leitor de tela, para medir onde a captura falha antes de desenhar o vínculo da carteira [1].
- **Fora desta versão:** Sandra da AR, persona de apoio [2].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Primeiros casos de uso; chave nunca copiada e recuperação por novo vínculo; proteção contra vídeo injetado testada com leitor de tela; ZKP como exemplo | Críticas, inegociáveis, versão remontada |
| 2 | Personas, atividade 3 (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Comportamentos, dores e hipóteses das personas; terceiro que conhece o PIN; medo de golpe | Críticas, todas as jornadas |
| 3 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Classes DE só pelo celular e no pré-pago; terminam no balcão | Edvaldo |
| 4 | [Finsiders Brasil, reconhecimento facial no onboarding](https://finsidersbrasil.com.br/?p=153039) | s.d. | Pesquisa nova | Selfie comparada à foto do documento ou ao cadastro | Edvaldo, Bia (roubo) |
| 5 | [Genial Investimentos, abrir conta digital online](https://www.genialinvestimentos.com.br/artigos/abrir-conta-digital-online/) | s.d. | Pesquisa nova | Documento escuro ou cortado entre as principais causas de reprovação. Texto de instituição financeira | Crítica à Helena, inegociável 2, Edvaldo |
| 6 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 3 | Fraude de documento com foto sobreposta; desbancarizados são o alvo | Pontos de acordo, Edvaldo, Gerente |
| 7 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 3 | Fim da autodeclaração de idade | Bia (idade), Paula |
| 8 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Atividade 3 | Documento com foto é o mais usado; a maioria afere depois do cadastro; 11 de 25 terceirizam | Ponto 6, Bia (idade), Paula |
| 9 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Atividade 3 | Cerca de 917 mil celulares roubados ou furtados em 2024 | Bia (roubo) |
| 10 | [Correio Braziliense, o que fazer com celular roubado](https://www.correiobraziliense.com.br/aqui/?p=28228) | s.d. | Pesquisa nova | Bloquear a linha com a operadora e o acesso aos apps bancários | Bia (roubo) |
| 11 | [Olhar Digital, Celular Seguro](https://olhardigital.com.br/2024/11/08/dicas-e-tutoriais/celular-seguro-como-bloquear-imei-de-celular-roubado-pelo-app/) e [Canaltech, Celular Seguro](https://canaltech.com.br/smartphone/celular-seguro-como-bloquear-celular-com-app-do-governo/) | 2024 | Pesquisa nova | Alerta pela conta gov.br; pessoa de confiança; boletim online | Bia (roubo) |
| 12 | [Serasa, como bloquear o celular roubado](https://www.serasa.com.br/premium/blog/aprenda-como-bloquear-o-celular-roubado/) | s.d. | Pesquisa nova | O bloqueio do IMEI não apaga os dados; trocar senhas | Bia (roubo) |
| 13 | [arXiv 2604.28166, verificação de identidade por pessoas cegas e com baixa visão](https://arxiv.org/html/2604.28166) | 2026 | Pesquisa nova | Selfie e prova de vida criam barreiras, e a verificação mais rígida as aprofunda. Preprint, sem revisão | Críticas, inegociável 2, pontos 4 e 5, Lia |
| 14 | [Motherboard, apps de reconhecimento facial deixam pessoas cegas para trás](https://motherboard.vice.com/en_us/article/facial-recognition-apps-are-leaving-blind-people-behind) | s.d. (mais de 5 anos) | Pesquisa nova | Pessoas com deficiência visual têm dificuldade de tirar selfie | Lia |
| 15 | [Serasa Experian, golpe do SIM swap](https://www.serasaexperian.com.br/conteudos/golpe-sim-swap/) | 2024 | Pesquisa nova | O golpista pede chip novo em nome da vítima e recebe os códigos de redefinição de senha, inclusive de bancos | Críticas, inegociáveis 1 e 3, ponto 1, Bia (roubo), notas |
| 16 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova (fonte da Helena, conferida) | Bloqueio do Android ao reconectar; Celular Seguro congela apps financeiros; Wi-Fi abre apps com só o IMEI bloqueado; pessoa de confiança | Elogio e crítica à Helena, inegociável 1, Bia (roubo) |
| 17 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova (fonte da Marina, conferida) | Calendário de sanções e fiscalização; ANPD cita a ZKP como dica, e o "padrão ouro" é de especialistas; orientações preliminares | Elogio e crítica à Marina, Paula |
| 18 | [Baguete, Bradesco Saúde adapta biometria facial para cegos](https://www.baguete.com.br/noticias/bradesco-saude-adapta-biometria-facial-para-cegos) | 2025 | Pesquisa nova (fonte do Caio, conferida) | Orientação sonora de posição e distância do rosto no reembolso; sem dado de resultado | Elogio ao Caio, ponto 4, Lia |
| 19 | [Folha PE, idosos enfrentam barreiras digitais para acessar serviços do INSS](https://www.folhape.com.br/noticias/idosos-enfrentam-barreiras-digitais-para-acessar-servicos-do-inss/414927/) | 2025 | Pesquisa nova (fonte do Caio, conferida) | Aviso só pelo app; senha gov.br; ajuda da família; agendamento pelo 135. Não trata de golpe | Crítica ao Caio, ponto 3, Dona Cida |
| 20 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova (fonte da Marina e da Helena, conferida) | Selfie, cartão ou documento; estimativa pela navegação; verificação ao usar o chat; reuso de idade entre parceiras | Elogio à Helena, ponto 6, Bia (idade), Paula |
| 21 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura e responde por ela | Gerente |
| 22 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integração recai sobre quem verifica. Texto de fornecedor | Gerente |
| 23 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Gerente |
