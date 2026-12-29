# Atividade 4: Jornadas dos usuários, crítica da rodada 1 (Helena Vasconcelos Prado, Arquiteta de Soluções)

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**

- A jornada da Paula traz o lado do verificador da prova de idade, que faltava na minha versão. Sem ela, a jornada da Bia não tem quem integre do outro lado.
- Os pontos legais viram passos da persona (prazo do ECA Digital, consulta ao jurídico sobre a Res. CMN 4.753), como pede a atividade.
- As variações pessimistas estão marcadas como priorizadas e algumas não têm final feliz. Isso força a conversa sobre o MVP.

**Críticas**

- A fonte [5] dela não diz que a ANPD cita a prova de conhecimento zero (ZKP) "como melhor caminho". A matéria diz que a ANPD a cita como "dica", e o "padrão ouro" é atribuído a especialistas [13].
- Não há jornada de perda ou roubo do aparelho. É o ponto de falha em que a regra de recuperação, já decidida, é posta à prova [2].
- A variação otimista do Edvaldo usa os bancos do Butão, que abrem conta com a carteira nacional. Isso é a solução do tipo do produto, e não como o Edvaldo faz hoje (opinião da minha área).

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- A pergunta "quem confirmou: o titular ou quem segurava o celular?" é a mais importante para a arquitetura. O bloqueio de tela libera a chave para quem o conhece, não só para o titular [2].
- A jornada da Gerente expõe o que o "aprovado" garante e o que não garante. É a mesma precisão que a equipe deu ao "válido" [2].
- Os limites das fontes estão explícitos (ano, país, fornecedor). Isso evita tratar indício como retrato do Brasil.

**Críticas**

- Não há jornada de perda ou roubo do aparelho, pelo mesmo motivo da crítica à Marina [2].
- O objetivo da Gerente ("saber se o aprovado era a pessoa") é um passo do objetivo dela, que é reduzir a fraude sem perder clientes [1]. Os seis passos são hipóteses.
- Na Bia, a variação otimista e a excepcional não mostram quem consegue correlacionar: o mesmo fornecedor terceiro atende várias plataformas [7][8].

### Rafael Takahashi (Desenvolvedor Mobile)

**Elogios**

- A variação em que a confirmação em duas etapas chega no próprio celular roubado mostra a dependência circular da recuperação melhor do que a minha.
- Na Lia, a variação em que a checagem mais rígida contra fraude aumenta a barreira mostra o conflito entre segurança e acesso que o vínculo assistido na AR resolve [2].
- O teste em aparelhos de entrada antes de desenhar o vínculo ataca a dependência de câmera e espaço que eu também vi.

**Críticas**

- Não há jornada de verificador. Dois dos três objetivos do produto são medidos do lado do banco e da plataforma [2], e sem eles não se vê o que o "válido" precisa garantir.
- Na Bia (idade), a variação otimista está sem fonte, mas a estimativa de idade pela navegação já aparece em [7].
- A jornada do Edvaldo não mostra para quem vão o rosto e o documento a cada tentativa. Esse é o dado que o produto promete não espalhar [2].

## Defesa e negociação

### Inegociáveis

1. **O que é:** cada jornada de titular mostra para quem vão o rosto e o documento e quem pode cruzar esses dados.
    - **Por que:** a equipe decidiu que a carteira não é um cadastro com selfie e que o verificador deve receber menos dado sensível (objetivo 3) [2]. A ANPD recomenda cautela com a biometria facial [13].
    - **Importância para o produto:** é o ponto em que a carteira precisa ganhar do que existe hoje. Se a jornada não o mostra, o MVP não sabe o que está substituindo.
2. **O que é:** a jornada de perda ou roubo do aparelho fica entre as priorizadas.
    - **Por que:** a recuperação refaz o vínculo e nada pula esse passo, decisão fora do ranking [2]. Foram cerca de 917 mil celulares roubados ou furtados em 2024 [10].
    - **Importância para o produto:** se o MVP ignorar essa jornada, alguém cria depois um atalho (SMS, e-mail) que quebra o piso de segurança. É também onde a revogação da credencial antiga precisa existir.
3. **O que é:** a jornada do verificador mostra o que o resultado da checagem garante e o que não garante.
    - **Por que:** a equipe definiu "válido" como assinatura até a AC Raiz, credencial não revogada e prova ligada à chave, e não que a pessoa diante do celular é a descrita [2]. Deepfake já engana a checagem facial [11].
    - **Importância para o produto:** um banco que espera da prova o que ela não garante vira requisito errado e fraude aprovada.

### Pontos em disputa

**1. Quais jornadas priorizar**

- **Minha resposta:** Edvaldo (conta), Bia (idade), Bia (roubo) e Gerente do funil.
- **Por que coloquei:** são as jornadas em que a identidade é conferida, o rosto é entregue ou o aparelho falha. São os pontos de confiança que a arquitetura vai substituir.
- **Importância para o produto:** priorizar define o MVP; deixar fora um ponto de falha o tira do desenho.
- **Resposta dos demais:** Marina: Edvaldo, Bia, Gerente e Paula. Caio: Edvaldo, Dona Cida, Lia, Bia e Gerente. Rafael: Edvaldo, Bia (idade), Bia (roubo) e Lia.
- **Minha posição:** cedo em parte. Aceito Paula (dois lados da prova de idade) e Lia (critério de lançamento, escrita por dois colegas); não cedo na Bia (roubo), inegociável 2.
- **Proposta que eu assinaria:** seis jornadas: Edvaldo, Bia (idade), Bia (roubo), Gerente, Paula e Lia. Dona Cida entra como variação "um terceiro faz por ela" no Edvaldo, salvo se UX e PO decidirem por uma jornada própria, que é da área deles.

**2. Objetivo e foco da jornada da Gerente**

- **Minha resposta:** reduzir a fraude sem perder clientes, com a anotação de que "válido" não é a pessoa diante do celular.
- **Por que coloquei:** o objetivo é dela, e não do produto; a garantia do resultado é a dúvida técnica que ela tem de resolver antes do piloto.
- **Importância para o produto:** sem isso, o piloto mede uma garantia que a prova não dá.
- **Resposta dos demais:** Marina: processo de decisão em oito passos até aprovar a integração. Caio: "saber se o aprovado era a pessoa", sem final feliz. Rafael: não escreveu.
- **Minha posição:** cedo em parte. Aceito o caminho da Marina; mantenho um passo sobre o que o "aprovado" garante (inegociável 3).
- **Proposta que eu assinaria:** o objetivo da Marina, com o ponto de partida do Caio (uma conta aprovada era de outra pessoa) e um passo em que ela pergunta o que o "aprovado" conferiu.

**3. Jornada de perda ou roubo do aparelho**

- **Minha resposta:** Bia perde o celular e precisa voltar a pagar e entrar nos serviços.
- **Por que coloquei:** mostra o intervalo em que o ladrão age como ela e a dependência circular de entrar no gov.br pelo celular roubado [9].
- **Importância para o produto:** é onde a regra "a recuperação refaz o vínculo" e a revogação da credencial antiga são testadas [2].
- **Resposta dos demais:** Rafael tem a mesma jornada. Marina e Caio não a escreveram.
- **Minha posição:** não cedo (inegociável 2).
- **Proposta que eu assinaria:** a minha jornada, com a variação do Rafael em que o código de confirmação chega no celular roubado.

**4. Método que a Bia escolhe na prova de idade**

- **Minha resposta:** "escolhe um dos métodos oferecidos".
- **Por que coloquei:** não achei fonte de qual método ela prefere.
- **Importância para o produto:** o método define quem recebe o rosto ou o documento.
- **Resposta dos demais:** Marina: selfie, por ser mais rápida (hipótese). Caio e Rafael: documento com foto, o mais usado [8].
- **Minha posição:** cedo. Documento é o que a fonte mostra.
- **Proposta que eu assinaria:** documento com foto, com selfie quando pedida [7][8], e a anotação de que o fornecedor terceiro pode cruzar plataformas (inegociável 1).

**5. Variação otimista com produto de referência**

- **Minha resposta:** não uso produto de referência como variação.
- **Por que coloquei:** a atividade pede a jornada sem supor que o produto resolve.
- **Importância para o produto:** uma otimista que já é a carteira esconde onde a jornada de hoje falha.
- **Resposta dos demais:** Marina: otimista do Edvaldo com os bancos do Butão.
- **Minha posição:** cedo, se ficar só como anotação. É questão de método da atividade, e não inegociável.
- **Proposta que eu assinaria:** o caso do Butão vai para as anotações, como referência de onde o valor aparece.

### Pontos de acordo

- Edvaldo e Bia (idade) estão nas quatro versões, com ponto de partida parecido.
- Todas descrevem a jornada de hoje, sem a carteira.
- A captura de selfie e documento é o principal ponto de quebra do titular.
- Conta aberta por fraude no nome do Edvaldo como variação excepcional [6].
- Aceitar termos sem ler [4].
- Falta dado público sobre abandono por etapa na abertura de conta no Brasil.

## Posição e convergência

Cedo na seleção (entram Paula e Lia), no método da Bia (documento) e no caminho da Gerente proposto pela Marina. Não cedo na jornada de roubo do aparelho, no passo sobre o que o "aprovado" garante, nem na anotação de quem recebe o rosto e pode cruzar os dados. A versão remontada passa de quatro para seis jornadas, ganha a variação "um terceiro faz por ele" no Edvaldo e a do código no celular roubado na Bia, e corrige a leitura da ANPD na Paula.

## Versão remontada

Descrevo como cada persona alcança o objetivo **hoje**, sem a carteira. Priorizo as jornadas em que a identidade é conferida, o rosto é entregue ou o aparelho falha, dos dois lados: titulares (Edvaldo, Bia e Lia) e verificadores (Gerente e Paula). Dona Cida aparece como variação no Edvaldo. O que não tem fonte é hipótese.

### Jornada: Edvaldo do bico e abrir uma conta para receber pagamentos

| Passo | Descrição |
|---|---|
| Ponto de partida | Termina um conserto, e o cliente quer pagar por Pix, mas ele não tem conta própria (hipótese) [1] |
| 1 | Pergunta a um conhecido qual banco "abre conta na hora" (hipótese) [1] |
| 2 | Apaga fotos e apps para liberar espaço e baixa o app do banco (hipótese) [1] |
| 3 | Espera chegar ao Wi-Fi de casa ou do vizinho para continuar [3] |
| 4 | Digita CPF e dados e aceita os termos sem ler [4] |
| 5 | Fotografa o documento e tira a selfie com a câmera do celular barato (hipótese) |
| 6 | Espera o banco conferir a identidade dele [5] |
| 7 | Recebe a conta aprovada e cadastra a chave Pix (hipótese) |
| Objetivo atingido | Passa a chave ao cliente e recebe o pagamento |

**Variações**

- **Principal:** a da tabela.
- **Pessimista, priorizada:** o cadastro reprova a selfie ou o documento sem explicar. Ele tenta outro banco, o que deixa documento e selfie em mais uma empresa, ou desiste e recebe na conta de um parente (hipótese).
- **Excepcional:** descobre que já existe conta aberta no nome dele, porque os desbancarizados são o alvo principal da fraude de documento [6].
- **Excepcional:** alguém da família faz o cadastro no celular dele e passa a saber a senha (hipótese) [1]. O mesmo acontece com quem, como Dona Cida, depende da neta [1].

**Anotações (visão técnica)**

- O ponto de confiança está no passo 6: cada banco confere sozinho a foto do documento e a selfie, e é aí que entra a foto sobreposta [6]. Cada tentativa espalha o rosto dele por mais um fornecedor.
- Dependências que a jornada já mostra: espaço no aparelho, Wi-Fi e câmera. Se a carteira entrar aqui, o vínculo inicial tem as mesmas dependências e, se falhar, leva à AR [2].
- Na variação do terceiro, quem conhece a senha ou o bloqueio de tela age como o titular. A pergunta "quem confirmou?" vale para o vínculo e para cada uso [2].

### Jornada: Bia do Pix e liberar um recurso que pede prova de idade

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus para o trabalho, abre um app de jogos ou de rede social para entrar numa live (hipótese) [1] |
| 1 | Toca no recurso, e a plataforma pede que confirme a idade, como fazem quase todos os serviços depois do cadastro [8][7] |
| 2 | Vê as opções: selfie, documento com foto ou cartão de crédito [7] |
| 3 | Fotografa o documento com foto, o método mais usado [8] |
| 4 | Tira a selfie quando a plataforma pede junto com o documento [7] |
| 5 | Aceita os termos do fornecedor que faz a checagem, sem ler [4][8] |
| 6 | Espera a resposta (hipótese) |
| Objetivo atingido | Entra na live |

**Variações**

- **Otimista:** a plataforma estima a idade pelo jeito como ela navega, e Bia não envia nada [7].
- **Pessimista, priorizada:** a checagem falha ou ela não quer entregar o rosto, e desiste do recurso ou vai para outra plataforma (hipótese).
- **Excepcional:** o fornecedor reaproveita uma idade já confirmada em outra plataforma parceira, e ela não refaz nada [7].

**Anotações (visão técnica)**

- No passo 5, o que ela envia pode ir para um fornecedor terceirizado, e 11 de 25 serviços já terceirizam [8]. O fornecedor que atende várias plataformas pode saber em quais delas Bia verificou a idade (hipótese).
- A variação excepcional é conveniente, mas é exatamente o cruzamento entre serviços que a desvinculação forte evitaria, e que o produto ainda não garante [2].
- A checagem por selfie pode ser enganada por deepfake [7][11].

### Jornada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular

| Passo | Descrição |
|---|---|
| Ponto de partida | Voltando do trabalho à noite, tem o celular roubado, como cerca de 917 mil pessoas em 2024 [10] |
| 1 | Pede emprestado o celular ou o computador de alguém [9] |
| 2 | Entra na conta gov.br e emite o alerta no Celular Seguro, que avisa a operadora e os bancos [9] |
| 3 | Bloqueia o aparelho pela conta Google ou Apple [9] |
| 4 | Liga para a operadora e bloqueia a linha [9] |
| 5 | Registra o boletim de ocorrência online [9] |
| 6 | Troca as senhas de e-mail, redes e banco em outro aparelho [9] |
| 7 | Compra outro celular e recupera o número com um chip novo (hipótese) |
| 8 | Reinstala os apps e refaz no banco a validação do aparelho novo (hipótese) |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal:** a da tabela.
- **Pessimista:** sem outro aparelho e sem conseguir entrar no gov.br, ela depende de uma pessoa de confiança já cadastrada para emitir o alerta [9]. Até lá, quem roubou e conhece o bloqueio de tela usa os apps (hipótese).
- **Excepcional:** o código de confirmação do gov.br ou do banco chega no próprio celular roubado, e ela vai à agência (hipótese).
- **Excepcional:** o celular é bloqueado só na rede, mas quem roubou o liga num Wi-Fi e ainda abre apps [9].

**Anotações (visão técnica)**

- O passo crítico é o tempo entre o roubo e o passo 2: tudo o que o ladrão faz nesse intervalo vale como se fosse ela. O bloqueio do Android só pega quando o aparelho volta à internet [9].
- A recuperação na carteira refaz o vínculo, e nada pula esse passo [2]. Fica a pergunta de como Bia revoga a credencial antiga nesse intervalo, e quem pode pedir isso por ela.

### Jornada: Lia do leitor de tela e abrir uma conta sozinha

| Passo | Descrição |
|---|---|
| Ponto de partida | Um contratante pede que ela receba numa conta no próprio nome (hipótese) |
| 1 | Baixa o app do banco e navega por gestos com o leitor de tela [1] |
| 2 | Volta a campos que o leitor anuncia fora de ordem ou só como "botão" [1] |
| 3 | Chega à selfie, que pede "centralize o rosto", sem guia de voz [1] |
| 4 | Tenta várias vezes, e o app manda ela ir a uma agência [1] |
| 5 | Pede a alguém que enquadre o rosto por ela [1] |
| Objetivo atingido | Abre a conta, mas dependeu de outra pessoa numa etapa de segurança [1] |

**Variações**

- **Principal:** a da tabela, com final só em parte feliz.
- **Pessimista:** na agência, entrega o celular desbloqueado a um estranho para validar e expõe os dados [1].

**Anotações (visão técnica)**

- A proteção contra vídeo injetado no vínculo é necessária, mas pode barrar quem é legítimo; por isso a equipe decidiu testá-la com quem usa leitor de tela e manter o vínculo assistido na AR [2].

### Jornada: Gerente do funil e reduzir a fraude na abertura de conta sem perder clientes

| Passo | Descrição |
|---|---|
| Ponto de partida | A prevenção à fraude avisa que uma conta aprovada foi aberta no nome de outra pessoa, e o painel mostra alta de documento falso (hipótese) [1][6] |
| 1 | Reúne a prevenção à fraude para olhar os casos de foto sobreposta e de deepfake [6][11] |
| 2 | Pergunta ao fornecedor o que o "aprovado" conferiu e o que deixou de conferir (hipótese) |
| 3 | Mede o efeito de cada mudança no cadastro sobre conversão e fraude [1] |
| 4 | Leva ao jurídico e ao compliance a dúvida sobre quem responde pela conta fraudulenta [5] |
| 5 | Busca alternativas, e o time técnico pede padrão aberto e ambiente de teste (hipótese) [1] |
| 6 | Roda um piloto com uma fatia dos cadastros, contra o fluxo atual (hipótese) |
| Objetivo atingido | Compara conversão e fraude com o fluxo atual e decide o que fica |

**Variações**

- **Principal:** a da tabela.
- **Pessimista, priorizada:** cada alternativa exige integração própria e o custo recai sobre o banco [12], então o piloto não sai do papel (hipótese).
- **Excepcional:** a auditoria ou o regulador pede ao banco o que ele conferiu e guardou de uma conta fraudulenta (hipótese) [5].

**Anotações (visão técnica)**

- O banco guarda documento e selfie porque é a única evidência de que conferiu [5]. Uma prova assinada só substitui isso se o banco puder guardá-la e conferi-la depois, com a assinatura até a AC Raiz e o estado de revogação na data [2].
- "Válido" não quer dizer que a pessoa diante do celular é a descrita [2]. O passo 2 precisa ser respondido antes do piloto, para ela não esperar da prova o que ela não garante.
- A leitura do funil (passo 3) é da PO.

### Jornada: Paula da plataforma e cumprir o ECA Digital sem perder usuários

| Passo | Descrição |
|---|---|
| Ponto de partida | O jurídico avisa que a autodeclaração de idade não vale mais [1] |
| 1 | Anota o prazo: sanções a partir de novembro e fiscalização em janeiro de 2027 [13] |
| 2 | Mapeia em quais recursos precisa aferir a idade, como fazem 21 de 25 serviços [8] |
| 3 | Compara documento, selfie, cartão e estimativa pela navegação [7][8] |
| 4 | Lê a orientação da ANPD, que pede cautela com a biometria facial e cita a ZKP como dica [13] |
| 5 | Contrata um fornecedor pronto, como 11 de 25 serviços já fazem [8] |
| 6 | Libera a checagem e acompanha o abandono (hipótese) |
| Objetivo atingido | Mostra ao jurídico que cumpre a lei sem perda relevante de usuários (hipótese) |

**Variações**

- **Principal:** a da tabela.
- **Pessimista, priorizada:** a regra final da ANPD sai diferente da preliminar, e ela refaz a escolha do método (hipótese) [13].
- **Excepcional:** quem não tem documento, como refugiados, fica de fora se o método for só documento, e ela precisa de um segundo método [13].

**Anotações (visão técnica)**

- No passo 5, o fornecedor recebe o rosto ou o documento de usuários de várias plataformas e pode cruzá-los (hipótese) [8]. A ANPD pede minimização e veda o rastreio [2].
- A plataforma precisa receber só o "maior de 18", sem a identidade, e conferir a assinatura e a revogação sem consultar o emissor a cada uso [1][2].

### Dúvidas e premissas

- Não encontrei pesquisa pública com a taxa de abandono na abertura de conta com documento e selfie no Brasil. Os passos 5 e 6 do Edvaldo são hipóteses para pesquisa com usuários e com bancos.
- Para a pesquisa com usuários: na prova de idade, qual método a Bia prefere, e por quê?
- Como o Edvaldo contesta hoje uma conta aberta no nome dele por fraude, e isso precisa acontecer antes de abrir a dele?
- As regras finais da ANPD sobre aferição de idade ainda são preliminares [13].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Personas (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Comportamentos, dores e hipóteses de Edvaldo, Bia, Lia, Dona Cida, Gerente e Paula | Todas as jornadas, críticas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Vínculo assistido na AR, recuperação por novo vínculo, significado de "válido", desvinculação "ainda não", ANPD veda o rastreio | Inegociáveis, críticas, anotações |
| 3 | [Cetic.br, TIC Domicílios 2024, principais resultados](https://cetic.br/media/analises/tic_domicilios_2024_principais_resultados.pdf) | 2024 | Atividade 3 | 37% das classes DE usam só o Wi-Fi | Edvaldo, passo 3 |
| 4 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Edvaldo, Bia (idade), pontos de acordo |
| 5 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Edvaldo, Gerente |
| 6 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Foto sobreposta; desbancarizados são o alvo principal | Edvaldo, Gerente, pontos de acordo |
| 7 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova | Selfie, documento ou cartão; estimativa pela navegação; reuso de idade entre parceiros; deepfake | Bia (idade), Paula, críticas |
| 8 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Atividade 3 | Documento com foto é o método mais usado; 21 de 25 não aferem no cadastro; 11 de 25 terceirizam | Bia (idade), Paula, ponto 4 |
| 9 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova | Bloqueio remoto, Celular Seguro, operadora, boletim, senhas; pessoa de confiança; Wi-Fi ainda abre apps | Bia (roubo), ponto 3 |
| 10 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Atividade 3 | Cerca de 917 mil celulares roubados ou furtados em 2024 | Bia (roubo), inegociável 2 |
| 11 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Bia (idade), Gerente, inegociável 3 |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar recai sobre quem verifica. Texto de fornecedor | Gerente, pessimista |
| 13 | [Folha PE (Estadão Conteúdo), ECA Digital: como redes sociais vão verificar idade](https://www.folhape.com.br/noticias/eca-digital-como-redes-sociais-vao-verificar-idade-de-usuarios/475038/) | 2026 | Pesquisa nova | Sanções a partir de novembro e fiscalização em janeiro de 2027; cautela com biometria facial; ZKP citada pela ANPD como "dica" e chamada de "padrão ouro" por especialistas; risco de excluir quem não tem documento | Paula, inegociável 1, crítica à Marina |
