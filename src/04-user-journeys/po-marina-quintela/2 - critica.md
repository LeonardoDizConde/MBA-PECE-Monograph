# Atividade 4: Jornadas dos usuários, crítica da rodada 1 (Marina Quintela, PO)

## Elogios e críticas aos demais

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- A jornada da Dona Cida mostra um final feliz que não é dela: "quem confirmou?" ataca de frente a decisão de que nada sai sem a confirmação do titular [2]. Eu não tinha enxergado isso.
- Dá número de abandono onde eu só tinha experiência própria: 22,4% desistiram do cadastro nos bancos digitais [18]. E diz com clareza o limite das fontes.
- Na Bia, o dado do Reino Unido (76% não querem compartilhar dados, 71% desconfiam do terceiro) mostra onde a plataforma perde usuário [17]. Conferi: o número está lá, mas vale para ex-usuários de sites adultos, como ele mesmo avisa.

**Críticas**

- Não há jornada da Paula. A prova de idade é o segundo caso de uso, e o objetivo 2 se mede em plataformas integradas [2]. Sem a jornada de quem paga, o caso fica pela metade.
- A jornada da Gerente começa depois da fraude e tem todos os passos marcados como hipótese. O objetivo dela, pela persona, é reduzir a fraude sem perder conversão [1]; entender o "aprovado" é um passo desse objetivo, e não o objetivo.
- O 22,4% veio de um cadastro simulado, e a própria fonte diz que na vida real pode ser o dobro [18]. Vale citar isso junto, porque muda a leitura do número.

### Helena Vasconcelos Prado (Arquiteta de Soluções)

**Elogios**

- A variação excepcional da Gerente (o regulador pede o que o banco conferiu e guardou) é a pergunta que o jurídico do banco faz antes de comprar [9]. Entra na minha versão.
- A anotação de que "válido" não garante quem está diante do celular, antes do piloto, evita vender ao banco o que a prova não entrega [2].
- A jornada do roubo mostra uma dependência circular real (o gov.br pode exigir o celular roubado) e a fonte confere [16].

**Críticas**

- Não há jornada da Paula, e a escolha fica "para a junção". Como o produto tem dois lados, deixar um dos dois pagantes de fora é uma decisão, e não um detalhe de junção.
- A jornada do roubo é a recuperação, que ficou em 3 de 9 no trade-off [2]. Cabe como jornada excepcional, depois das jornadas dos dois primeiros casos, e não no mesmo nível.
- Na Gerente, a jornada termina em "decide o que fica", sem dizer o que ela mede. A medida do objetivo 1 já está decidida: conversão e fraude contra o fluxo atual [2].

### Rafael Takahashi (Desenvolvedor Mobile)

**Elogios**

- Na jornada do roubo, cada banco é um passo 7 separado. Mostra o custo de repetição que o titular sente e que o banco paga.
- O teste com cinco aparelhos de entrada e cinco usuários de leitor de tela é barato e mede o critério de lançamento antes de desenhar o vínculo [2].
- A variação pessimista da Lia (o app trata as falhas como suspeitas) liga o antifraude do banco à exclusão de quem é legítimo.

**Críticas**

- Não escreveu as jornadas dos verificadores e as deixou "nas mãos da PO". Concordo que são da minha área, mas o resultado conjunto precisa delas, e não só a minha versão.
- Na Bia, diz não ter achado fonte de métodos além do documento. As fontes mostram selfie, cartão e estimativa pelo uso [3][4].
- A Dona Cida vira só uma variação do Edvaldo. O ponto dela (outra pessoa confirma por ela) é diferente do dele e merece mais do que uma linha.

## Defesa e negociação

### Inegociáveis

1. **O que é:** cada um dos dois primeiros casos tem a jornada do titular e a do verificador que paga: Gerente do funil na abertura de conta e Paula na prova de idade. **Por que:** produto de dois lados só funciona se cada lado tiver motivo para entrar, e o custo de integrar recai sobre quem verifica [8]. Os objetivos 1 e 2 se medem no verificador: conversão e fraude, e plataformas integradas no primeiro ano [2]. **Importância para o produto:** sem a jornada de quem paga, não há como achar o MVP que alguém compre, e nenhuma jornada de titular acontece com a carteira.
2. **O que é:** prazo legal entra como restrição com data, e regra ainda em consulta entra como incerteza, nunca como fato. **Por que:** o guia da ANPD divulgado em dezembro de 2026 dá prazo de adaptação até 17 de março de 2027 [15], e o calendário de março de 2026, que eu usei, já não vale [5]. Princípio do meu perfil. **Importância para o produto:** a janela de venda para plataformas é o prazo; construir sobre regra que muda gera retrabalho perto da fiscalização.

### Pontos em disputa

**Ponto: jornada da Paula da plataforma**

- **Minha resposta:** jornada completa, do aviso do jurídico até mostrar que cumpre a lei sem perder usuários.
- **Por que coloquei:** a plataforma é quem paga a prova de idade e decide entre fornecedores [1]. A jornada mostra onde ela escolhe o método e o que a faria trocar.
- **Importância para o produto:** sem ela, o segundo caso de uso não tem cliente.
- **Resposta dos demais:** Caio, Helena e Rafael não a escreveram; Rafael diz que é da PO.
- **Minha posição:** não cedo (inegociável 1).
- **Proposta que eu assinaria:** a jornada da Paula entra no resultado conjunto, escrita por mim, com a contribuição do Caio sobre por que o usuário dela desiste [17].

**Ponto: objetivo da Gerente do funil**

- **Minha resposta:** reduzir a fraude cadastral sem perder conversão, da alta da fraude no painel até a decisão de integrar.
- **Por que coloquei:** é a decisão de compra do banco e usa a medida do objetivo 1 [2].
- **Importância para o produto:** mostra o caminho que a carteira precisa vencer (jurídico, custo, prova de conceito) para ser adotada.
- **Resposta dos demais:** Caio: saber o que o "aprovado" garantia, sem final feliz. Helena: objetivo parecido com o meu, com anotações sobre o "válido".
- **Minha posição:** cedo em parte. Mantenho o objetivo e incluo a pergunta do Caio como passo (o que o "aprovado" do fornecedor conferiu) e a variação da Helena (o regulador pede o que foi guardado). Fica de fora o objetivo "não atingido" como jornada principal.
- **Proposta que eu assinaria:** uma jornada da Gerente com o meu objetivo, o passo do Caio e as variações da Helena.

**Ponto: Lia e Dona Cida**

- **Minha resposta:** ficaram de fora, como critério de lançamento.
- **Por que coloquei:** priorizei os dois primeiros casos e os lados que pagam.
- **Importância para o produto:** escopo enxuto para achar o MVP.
- **Resposta dos demais:** Caio escreveu as duas; Rafael escreveu a Lia; Helena as deixou de fora.
- **Minha posição:** cedo em parte. A Lia entra, porque o objetivo dela é a abertura de conta, o primeiro caso, e o critério de lançamento é decisão da equipe [2]. A jornada da Dona Cida fica com o Caio no resultado conjunto, porque o objetivo dela não passa pelos primeiros casos; na minha versão, ela aparece como variação do Edvaldo e como pergunta nas anotações.
- **Proposta que eu assinaria:** Lia como jornada de critério de lançamento; Dona Cida como jornada do Caio, priorizada depois das dos dois primeiros casos.

**Ponto: Bia e o roubo do celular**

- **Minha resposta:** não havia.
- **Por que coloquei:** a recuperação ficou em 3 de 9 no trade-off [2].
- **Importância para o produto:** não destrava venda nos primeiros casos.
- **Resposta dos demais:** Helena e Rafael escreveram, como o ponto de falha mais grave.
- **Minha posição:** cedo em parte. É preferência de prioridade, sem inegociável meu. Entra como jornada excepcional, por último; fica de fora como prioridade do MVP.
- **Proposta que eu assinaria:** uma jornada do roubo no resultado, marcada como excepcional, com a pergunta da Helena sobre quem revoga a credencial no intervalo.

**Ponto: métodos oferecidos à Bia na prova de idade**

- **Minha resposta:** documento, selfie ou cartão, e estimativa pelo uso na variação otimista [3][4].
- **Por que coloquei:** é o que as fontes mostram, e a escolha do método é onde a plataforma perde ou ganha usuário.
- **Importância para o produto:** a carteira concorre com esses métodos.
- **Resposta dos demais:** Rafael: só documento, sem fonte de outros métodos. Caio e Helena: como eu.
- **Minha posição:** não é disputa de inegociável; mantenho porque há fonte, e a proposta é seguir a fonte.
- **Proposta que eu assinaria:** as opções que as fontes trazem, como na versão da Helena e na minha.

### Pontos de acordo

- As jornadas descrevem o hoje, sem a carteira.
- Edvaldo: a quebra é a captura do documento e da selfie; a variação com conta aberta por fraude no nome dele [7].
- Bia: aceita os termos do terceiro sem ler, e a plataforma afere a idade ao liberar recurso, e não no cadastro [3].
- O "válido" não garante quem segura o celular [2].
- Falta dado público de abandono por etapa na abertura de conta no Brasil.

## Posição e convergência

Não cedo nas jornadas dos verificadores que pagam (Gerente e Paula) nem em tratar prazo e regra em consulta pelo que são. Cedo em parte: a Lia entra, o roubo entra como excepcional, a Dona Cida fica com o Caio, e a Gerente ganha o passo do Caio e as variações da Helena. Mudou: nova jornada da Lia e do roubo; Paula com o prazo do guia da ANPD de dezembro de 2026 e o sinal de idade da loja de apps [15]; correção minha: "padrão ouro" para a ZKP é de especialistas, e não da ANPD [5]; Bia com o dado do Reino Unido [17].

## Versão remontada

**Minha priorização.** Os dois primeiros casos, abertura de conta e prova de idade, com o titular e o verificador que paga em cada um [2]: Edvaldo e Gerente do funil, Bia e Paula. Depois, a Lia, porque o critério de lançamento é decisão da equipe [2]. Por último, o roubo do celular, como jornada excepcional, porque a recuperação ficou em 3 de 9 no trade-off [2]. A Dona Cida tem jornada na versão do UX. Sandra é parceira, não usuária [1]. As jornadas descrevem como a pessoa faz hoje, sem a carteira.

### Jornada: Edvaldo do bico e receber o pagamento dos bicos por Pix na própria conta

| Passo | Descrição |
|---|---|
| Ponto de partida | Termina um conserto e o cliente pergunta a chave Pix dele (hipótese) |
| 1 | Passa a chave do irmão, porque não tem conta que funcione (hipótese) |
| 2 | À noite, no Wi-Fi do vizinho, baixa o app de um banco digital [1] |
| 3 | Apaga fotos e apps para o banco caber no celular (hipótese) [1] |
| 4 | Digita CPF, celular e e-mail |
| 5 | Fotografa o documento, que sai escuro, e repete (hipótese) [1] |
| 6 | Tenta a selfie várias vezes, porque a câmera não foca [1] |
| 7 | Recebe "cadastro em análise" e espera, sem saber o motivo (hipótese) |
| 8 | Recebe a aprovação e cria a chave Pix |
| Objetivo atingido | Recebe o próximo bico na própria conta |

**Variações**

- **Principal (a de cima):** abre a conta depois de várias tentativas e de um dia de espera. O banco perde gente nos passos 5 a 7: num cadastro simulado em dez bancos digitais, 22,4% desistiram [18].
- **Pessimista, priorizada:** a selfie reprova sem explicação e ele desiste. Vai à agência ou continua usando a conta do irmão [12]. Sem final feliz.
- **Excepcional:** descobre que já existe uma conta no nome dele, aberta com documento fraudado [7]. Precisa ir à agência e registrar ocorrência.
- **Excepcional, com ajuda:** quem faz o cadastro é um parente, no celular dele, e passa a saber a senha, como acontece com a Dona Cida (hipótese) [1].
- **Otimista:** o banco aprova na hora, como os bancos do Butão que abrem conta sem agência [10].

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

- **Principal (a de cima):** final só em parte feliz. O banco perde a cliente no canal digital e paga o atendimento no balcão (hipótese).
- **Pessimista, priorizada:** pede a alguém que enquadre o rosto por ela, e um terceiro participa da etapa de segurança [1].
- **Otimista:** o app guia a captura por voz e ela termina sozinha (hipótese).

### Jornada: Bia do Pix e provar que é maior de idade para usar um recurso de uma plataforma

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus, abre um app de jogos ou de relacionamento que já usa (hipótese) |
| 1 | Tenta usar um recurso novo, como chat ou transmissão ao vivo [3][4] |
| 2 | Recebe o aviso de que precisa confirmar a idade, porque clicar em "tenho 18" não vale mais [11] |
| 3 | Escolhe entre mandar documento, selfie ou cartão de crédito [3][4] |
| 4 | Escolhe a selfie, por ser mais rápida (hipótese) |
| 5 | Aceita os termos do fornecedor terceirizado sem ler [3][1] |
| 6 | Grava a selfie e espera o resultado |
| Objetivo atingido | Usa o recurso liberado |

**Variações**

- **Principal (a de cima):** consegue, mas entrega o rosto a um terceiro que não conhece [3].
- **Pessimista, priorizada:** a estimativa pela selfie erra e pede o documento [4]. Ela não quer entregar e usa outro app. No Reino Unido, 76% de quem largou sites adultos pela prova de idade não queria compartilhar dados, e 71% desconfiava do terceiro [17].
- **Excepcional, apostas:** a plataforma de apostas exige provar os 18 anos já no cadastro, por fornecedor terceirizado [3].
- **Otimista:** a plataforma estima a idade pelo uso do app e ela não precisa provar nada [4].

### Jornada: Gerente do funil e reduzir a fraude cadastral sem perder conversão

| Passo | Descrição |
|---|---|
| Ponto de partida | Na reunião semanal, vê a fraude cadastral subir no painel, com foto sobreposta e deepfake [7][13] |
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

### Jornada: Paula da plataforma e cumprir o ECA Digital sem perder usuários

| Passo | Descrição |
|---|---|
| Ponto de partida | O jurídico avisa que a ANPD divulgou o guia de aferição de idade e que a autodeclaração não basta [15][11] |
| 1 | Anota o prazo: adaptação até 17 de março de 2027, com fiscalização a partir do dia seguinte [15] |
| 2 | Classifica os recursos da plataforma pelo nível de risco que o guia define [15] |
| 3 | Confere se a loja de apps e o sistema do celular já mandam um sinal de idade [15] |
| 4 | Compara documento, selfie, cartão e estimativa pelo uso para os recursos de risco alto [3][4] |
| 5 | Contrata um fornecedor pronto, como 11 de 25 serviços já fazem [3] |
| 6 | Testa o efeito da checagem na conversão antes de liberar para todos (hipótese) |
| 7 | Libera a checagem e acompanha o abandono e as reclamações (hipótese) |
| Objetivo atingido | Mostra ao jurídico que cumpre a lei sem perda relevante de usuários |

**Variações**

- **Principal (a de cima):** cumpre com documento e selfie, mas passa a guardar ou terceirizar o rosto, método com o qual a ANPD pediu cautela [5]. O risco fica com ela.
- **Pessimista, priorizada:** os usuários desistem na checagem por não quererem entregar dados [17], e a conversão cai perto do prazo.
- **Excepcional:** usuários sem documento, como refugiados, ficam de fora se o método for só documento [5]. Ela precisa manter um segundo método.
- **Otimista:** o sinal de idade da loja de apps basta para os recursos de risco menor, e ela só afere os de risco alto [15].

### Jornada excepcional: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular

| Passo | Descrição |
|---|---|
| Ponto de partida | Tem o celular roubado no ônibus, como cerca de 917 mil pessoas em 2024 [1] |
| 1 | Pede um celular emprestado e entra no gov.br para emitir o alerta no Celular Seguro [16] |
| 2 | Bloqueia a linha com a operadora e registra o boletim de ocorrência online [16] |
| 3 | Troca as senhas das contas ligadas ao aparelho [16] |
| 4 | Compra outro celular e reinstala os apps (hipótese) |
| 5 | Refaz a validação em cada banco, um por um (hipótese) |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Pessimista:** não consegue entrar no gov.br sem o celular roubado e depende de uma pessoa de confiança cadastrada antes [16].
- **Excepcional:** quem roubou liga o aparelho num Wi-Fi e ainda tenta abrir apps [16].

### Anotações para a discussão

- **Onde o valor aparece:** para Edvaldo, Lia e Bia, na foto do documento e na selfie. Para a Gerente e a Paula, no custo e no prazo de integrar e de provar que cumprem a norma.
- **Quem precisa aderir:** nenhuma jornada de titular acontece com a carteira se o banco ou a plataforma não integrarem antes. As jornadas dos verificadores destravam as outras.
- **Prazo regulatório:** adaptação até 17 de março de 2027 [15]. O calendário de março de 2026 previa sanções em novembro e foi superado [5]. Não confirmei se o guia de dezembro é a versão final, e trato o texto como incerteza.
- **Concorrente novo:** o guia põe a loja de apps e o sistema do celular como primeiro a aferir a idade [15]. Para a Paula, isso pode reduzir a necessidade de outra prova.
- **Quem confirmou?** Edvaldo, Lia e Dona Cida chegam ao objetivo com outra pessoa no controle [1]. Pergunta do UX que o banco também precisa responder.
- **Falta de dado:** não há fonte pública recente com o abandono por etapa na abertura de conta pelo app no Brasil. O dado que existe é de 2019, em cadastro simulado [18].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Personas (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Dores e comportamentos de Edvaldo, Lia, Bia, Gerente e Paula; 917 mil celulares roubados em 2024 | Elogios, todas as jornadas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Primeiros casos, objetivos e medidas, critério de lançamento, recuperação em 3 de 9, significado de "válido" | Críticas, inegociável 1, pontos em disputa, priorização |
| 3 | [Folha PE (Agência Brasil), 8 de 10 serviços não checam idade na criação de conta](https://www.folhape.com.br/economia/de-cada-10-servicos-digitais-8-nao-checam-idade-na-criacao-de-conta/474743/) | 2026 | Pesquisa nova | Aferição ao liberar recursos; documento e selfie; 11 de 25 terceirizam; apostas no cadastro | Bia, Paula, crítica ao Rafael |
| 4 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova | Selfie, cartão ou documento; estimativa pelo uso | Bia, Paula, crítica ao Rafael |
| 5 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova | Calendário de março de 2026, já superado; ANPD pede cautela com a biometria facial; "padrão ouro" da ZKP é dito por especialistas; risco a refugiados | Inegociável 2, Paula, Anotações |
| 6 | [Didit, guia de prova de conceito de KYC](https://didit.me/pt-BR/blog/optimizing-kyc-proof-of-concept/) | 2026 | Pesquisa nova | Prova de conceito com fatia dos cadastros, contra o fluxo atual. Texto de fornecedor | Gerente |
| 7 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 3 | Foto sobreposta; desbancarizados são o alvo | Edvaldo, Gerente, acordo |
| 8 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | Custo de integração recai sobre quem verifica. Texto de fornecedor | Inegociável 1, Gerente |
| 9 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade e responde por ela | Elogio à Helena, Gerente |
| 10 | [BBS, abertura remota de conta com o NDI](https://www.bbs.bt/225695/) | 2025 | Pesquisa prévia | Três bancos do Butão abrem conta sem agência | Edvaldo, Gerente |
| 11 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 3 | Autodeclaração não basta | Bia, Paula |
| 12 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Classes DE terminam no balcão o que começam online | Edvaldo |
| 13 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 3 | Deepfake contra a validação facial | Gerente |
| 14 | [Gov. Luxemburgo, piloto POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta com carteira testada em 13 países | Gerente |
| 15 | [Mobile Time, ANPD divulga guia de aferição de idade](https://mobiletime.com.br/noticias/09/12/2026/anpd-guia-afericao-idade-2) | 2026 | Pesquisa nova | Adaptação até 17/03/2027 e fiscalização depois; três níveis de risco; loja de apps e sistema mandam sinal de idade; cita credenciais verificáveis. Não diz se é versão final | Inegociável 2, Paula, Anotações |
| 16 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova (fonte da Helena, conferida) | Celular Seguro pelo gov.br, operadora, boletim, senhas, pessoa de confiança; com Wi-Fi o ladrão ainda tenta abrir apps | Elogio à Helena, jornada do roubo |
| 17 | [Ofcom, Report on the use of age assurance](https://assets.publishing.service.gov.uk/media/6a5770ae6d6d5c7e2845c9d0/Web-_accessible_Report_on_the_use_of_age_assurance_1.pdf) | 2026 | Pesquisa nova (fonte do Caio, conferida) | Entre ex-usuários de sites adultos que largaram pela prova de idade, 76% não queriam compartilhar dados e 71% desconfiavam do terceiro | Elogio ao Caio, Bia, Paula |
| 18 | [Baguete, usuário acha cadastro de bancos digitais ruim](https://www.baguete.com.br/public/noticias/usuario-acha-cadastro-de-bancos-digitais-ruim) | 2019 | Pesquisa nova (fonte do Caio, conferida) | 57% tiveram experiência ruim com selfie e documento; 22,4% desistiram em cadastro simulado, e o real pode ser o dobro | Elogio e crítica ao Caio, Edvaldo, Anotações |
