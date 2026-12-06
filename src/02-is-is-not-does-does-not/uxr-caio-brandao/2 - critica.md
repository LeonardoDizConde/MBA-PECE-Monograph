# Atividade 2: crítica, defesa e negociação, rodada 1 de 3 (Caio Brandão Lemos, UX Researcher, pilar de necessidades dos usuários)

Objetivo central usado: esclarecer a fronteira do produto de modo que o titular, inclusive quem tem pouco letramento digital, celular simples ou deficiência [2], e o verificador, de grandes bancos a pequenos comércios [16], possam usá-lo e confiar nele.

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**
- Separar "nunca" de "ainda não" no "não faz" deixa claro o que é decisão permanente e o que é sequência.
- Pôr a usabilidade acima da privacidade "além do mínimo" bate com o que vejo no campo: o mínimo já está nos "nunca", e o que vem depois só funciona se a pessoa entende o que aceita [5][6].
- Marcar "gratuito para o titular" como hipótese acerta: cobrar do cidadão excluiria o público de baixa renda (hipótese minha) [10].

**Críticas**
- Tratar a acessibilidade como "restrição" fora do ranking cobre a lei (LBI, WCAG), mas a lei não cobre pouco letramento nem celular de entrada [3][4]. Esse público fica sem dono nos objetivos.
- Nenhum item diz que o titular precisa entender o que aceita. "Transparente sobre o que cada serviço pede" descreve o serviço, e não o que a pessoa compreende [5][6].
- "Ainda não: verificação presencial" tira o pequeno comércio do começo, e a preparação o inclui entre os verificadores [16].

### Helena Vasconcelos (Arquiteta)

**Elogios**
- Dizer que "prova de idade" é divulgação seletiva, e não ZKP, evita prometer o que o hardware não entrega. Promessa quebrada custa a confiança do usuário.
- Reconhecer a acessibilidade como obrigação legal e deixar a ordem fina com UX e PO é a divisão certa de áreas [4].
- "Nunca avisa o emissor a cada uso" protege o titular de ser rastreado, o que combina com o histórico ser só dele.

**Críticas**
- Acessibilidade em 4 e usabilidade em 3, abaixo de interoperabilidade, fazem uma obrigação legal [4] pesar menos do que o formato do dado.
- O quadro separa obrigatório e opcional, mas não pede que a pessoa entenda a tela. Sem isso, "só o necessário" vira "aceitar tudo" [5][6].
- Credencial em lote por verificador pode pedir mais emissões e mais armazenamento. Não sei o efeito em celular simples (hipótese); peço que seja medido.

### Rafael Takahashi (Dev Mobile)

**Elogios**
- Pôr "compatibilidade com aparelhos simples" acima da usabilidade diz o que eu diria: a melhor tela não adianta se não roda no celular do público [3].
- "Não faz: senha, SMS ou e-mail que pule a biometria" fecha o caminho que o golpe de engenharia social usaria [8].
- Registrar o custo da recuperação e perguntar à UX é o tipo de dúvida que vale um teste.

**Críticas**
- Acessibilidade (leitor de tela, deficiência) some do quadro e dos trade-offs. Só "celular simples" aparece [4].
- Os objetivos falam de fraude e de banco. O titular só aparece pelo preço do aparelho, e não pela compreensão do que compartilha.
- Refazer o vínculo ao perder o celular é a troca que mais pesa para o titular, e o texto não diz quem o ajuda a refazê-lo.

## Defesa e negociação

### Inegociáveis

1. **Inclusão é condição de lançamento, e não etapa futura.**
    - **O que é:** quem usa leitor de tela, celular de entrada ou tem pouco letramento digital completa o fluxo central sozinho.
    - **Por que:** a visão da equipe nomeia esse público [2]. A lei cobre acessibilidade [4], e as habilidades digitais acompanham escolaridade e aparelho [3]. No Butão, a adoção precisou de capacitação [7].
    - **Importância para o produto:** se quem mais precisa fica de fora, o produto falha no público que a visão promete atender.
2. **O consentimento é compreendido e o padrão protege.**
    - **O que é:** o que sai do aparelho é mostrado antes, em linguagem simples, com os opcionais desmarcados, e a tela é testada com público de baixo letramento antes de valer.
    - **Por que:** a maioria aceita tudo, então o padrão decide [5][6]. Só 11,8% das telas de consentimento de cookies atendem ao mínimo [5].
    - **Importância para o produto:** sem isso, "o titular decide" é só texto, e o produto não cumpre a promessa de controle.
3. **O verificador vê um resultado claro, sem entender de assinatura.**
    - **O que é:** válido ou inválido, na hora, para quem verifica, mesmo sem equipe técnica.
    - **Por que:** o verificador leigo precisa de um resultado visível na hora [12]. O resto é opinião da minha área.
    - **Importância para o produto:** se o verificador não confia no que vê, volta a pedir documento e selfie, e o produto perde a sua razão de ser [2].

Rodada 1: não há inegociáveis anteriores.

### Pontos em disputa

**Ponto 1: lugar da inclusão (trade-off e objetivo)**
- **Minha resposta:** acessibilidade e inclusão em 7 no trade-off, e um objetivo próprio de uso por quem tem pouco letramento, celular simples ou deficiência.
- **Por que coloquei:** a lei cobre acessibilidade, mas não letramento nem aparelho de entrada [3][4]. Esse público só entra se alguém for dono dele.
- **Importância para o produto:** a visão promete atender esse público [2].
- **Resposta dos demais:** Marina trata acessibilidade como restrição fora do ranking. Helena a põe em 4. Rafael não a lista, mas põe a compatibilidade com aparelhos simples em 6.
- **Minha posição:** não cedo, toca o inegociável 1. Cedo a posição numérica exata (preferência).
- **Proposta que eu assinaria:** inclusão e acessibilidade são condição de lançamento e ficam fora da troca (como Marina), e continuam na tabela para o voto. O objetivo 3 passa a citar celular simples (como Rafael).

**Ponto 2: segurança acima de usabilidade e privacidade**
- **Minha resposta:** segurança em 4, abaixo da usabilidade e da privacidade.
- **Por que coloquei:** no campo, o golpe chega pela pessoa, e não pela criptografia [8]. Foi uma ênfase minha, e não um princípio.
- **Importância para o produto:** uma ordem que subestima a segurança dá prova fraudável.
- **Resposta dos demais:** Marina, Helena e Rafael põem a segurança em primeiro. A chave presa ao aparelho é o que dá valor à prova, e isso é da área deles.
- **Minha posição:** cedo. Não toca inegociável, e a viabilidade técnica está fora da minha área.
- **Proposta que eu assinaria:** segurança em 6, logo abaixo da inclusão. Usabilidade em 5 e privacidade em 4 no meu voto, e assino qualquer ordem entre as duas desde que o inegociável 2 valha.

**Ponto 3: compreensão do consentimento**
- **Minha resposta:** o quadro tem "explica em linguagem simples" e "opcionais desmarcados por padrão", e a tela é testada com o público.
- **Por que coloquei:** o padrão decide o que a maioria aceita [5][6]. "Opcional desmarcado" é decisão minha, e não da fonte.
- **Importância para o produto:** é o que torna real o controle do titular.
- **Resposta dos demais:** Marina tem "nunca compartilha um opcional sem a escolha do titular", e assino. Helena e Rafael separam obrigatório de opcional, mas não pedem compreensão.
- **Minha posição:** não cedo, toca o inegociável 2.
- **Proposta que eu assinaria:** manter o "nunca" de Marina, mais "explica em linguagem simples" e "opcionais desmarcados". Teste rápido: cinco pessoas de um CRAS compartilham um dado e respondem "o que você acabou de compartilhar?".

**Ponto 4: verificador leigo e verificação presencial**
- **Minha resposta:** "faz: dá ao verificador, inclusive o leigo, um resultado claro de válido ou inválido".
- **Por que coloquei:** quem verifica sem equipe técnica só confia no que vê na hora [12]. A preparação inclui pequenos comércios [16].
- **Importância para o produto:** sem a confiança do verificador, o produto não troca o documento e a selfie.
- **Resposta dos demais:** Marina põe a verificação presencial em "ainda não". Rafael põe a apresentação presencial em "faz". Helena põe o offline em último.
- **Minha posição:** cedo em parte. Não cedo o resultado claro (inegociável 3). Cedo a sequência da verificação presencial, que é do negócio e da técnica.
- **Proposta que eu assinaria:** "faz" com o resultado claro para qualquer verificador. A decisão de quando entra o presencial fica entre Marina e Rafael. Quando entrar, a tela do verificador é testada.

**Ponto 5: recuperação ao perder o celular**
- **Minha resposta:** não recupera por SMS ou e-mail sem refazer o vínculo inicial.
- **Por que coloquei:** perder o celular e o golpe são barreiras de adoção do meu público [8]. Atalho por SMS ou e-mail seria a porta do golpe.
- **Importância para o produto:** sem refazer o vínculo, quem acha o celular ou engana o titular entra.
- **Resposta dos demais:** Rafael pergunta se o custo da recuperação cabe no público, e cita um backup cifrado com frase da carteira italiana, que não conferi. Marina e Helena mantêm refazer o vínculo.
- **Minha posição:** cedo. Aceito refazer o vínculo. Hipótese minha, sem fonte: lembrar uma frase de backup pesa mais para quem tem pouco letramento do que refazer o vínculo.
- **Proposta que eu assinaria:** manter refazer o vínculo, sem fallback por SMS ou e-mail (Rafael). Teste rápido: cinco pessoas simulam "perdi o celular" e dizem o que fariam.

**Ponto 6: histórico para o titular**
- **Minha resposta:** "faz: mostra ao titular, no próprio aparelho, com quem compartilhou e quando".
- **Por que coloquei:** o titular que vê o que saiu reconhece um pedido estranho. Idosos temem perder o controle da biometria [11], e a EUDI exige que o usuário rastreie as próprias ações [10]. Que isso proteja contra golpe é hipótese.
- **Importância para o produto:** é o "depois" do controle: sem ele, o titular só confia.
- **Resposta dos demais:** Marina põe "não é ferramenta de rastreamento do titular". Helena e Rafael não tratam do histórico.
- **Minha posição:** cedo em parte. Cedo onde fica guardado e se cabe, que é decisão técnica.
- **Proposta que eu assinaria:** histórico só no aparelho do titular, sem ir ao emissor nem a ninguém. Se Helena ou Rafael mostrarem que fere a desvinculação ou não cabe, passa para "ainda não faz".

### Pontos de acordo

- É uma carteira de identidade digital no celular, controlada pelo titular, e não é a CIN, emissora nem base de biometria.
- Separa obrigatório de opcional e entrega só o dado ou a prova pedida.
- Foto e biometria nunca vão ao verificador, e o titular não perde o controle a cada uso.
- A chave não é copiada, e a recuperação refaz o vínculo inicial.
- Padrões abertos de formato e de apresentação.
- Gratuito para o titular é hipótese (Marina e eu).
- O serviço que verifica passa a guardar menos dado sensível (objetivo de Marina, de Helena e meu).

## Posição e convergência

- **Cedo:** a ordem da segurança (4 para 6), a sequência da verificação presencial e a recuperação por refazer o vínculo.
- **Cedo em parte:** o histórico (só no aparelho e sujeito à viabilidade) e a ordem entre usabilidade e privacidade.
- **Não cedo:** inclusão como condição de lançamento, compreensão do consentimento com padrão protetor e resultado claro para o verificador.
- **Mudou:** trade-offs reordenados, histórico "no aparelho", objetivo 3 com celular simples e uma nota sobre o teste de recuperação. O quadro, os objetivos 1 e 2 e o restante ficaram iguais.

## Versão remontada

### É, não é, faz e não faz

**CARTEIRA VIRTUAL BIOMÉTRICA** (nome de trabalho) [1]

| É | Não é | Faz | Não faz |
|---|---|---|---|
| **O que é:** carteira de identidade digital no celular [1][2]; controlada pelo titular [1] | **Outras soluções:** a CIN digital, que mostra mais do que o necessário [13]; um cadastro com foto do documento e selfie [2] | **Antes de compartilhar:** mostra quem está pedindo os dados [8]; mostra o que o serviço pede, separando obrigatório e opcional [1]; explica em linguagem simples o que vai sair [5]; deixa os opcionais desmarcados por padrão [5][6] | **Consentimento:** não libera dado sem a confirmação do titular a cada pedido [1][11]; não aceita pedido de terceiro para "liberar" a carteira fora do fluxo do serviço [8] |
| **Para quem:** acessível a quem usa leitor de tela [4]; usável em celular simples [3][15]; compreensível para quem tem pouco letramento digital (hipótese) [3] | **Público:** um app só para smartphone topo de linha [3][15]; um app só para quem já domina tecnologia [3][7] | **No uso:** entrega só a prova quando ela basta, como "maior de 18" [1][14]; desbloqueia pela biometria do aparelho ou pelo bloqueio de tela [15] | **Dados:** não envia foto nem biometria para fora do aparelho [1][9]; não deixa ninguém além do serviço saber onde a pessoa usou a carteira [2] |
| **Vínculo:** de uso só do titular: quem achar ou pegar o celular não usa a carteira sem a biometria ou o bloqueio de tela dele [1][15] | **Papel:** um emissor de documentos [1] | **Depois do uso:** mostra ao titular, no próprio aparelho, o histórico de com quem compartilhou e quando (hipótese) [10][11] | **Recuperação:** não recupera a carteira por SMS ou e-mail sem refazer o vínculo inicial [1][8] |
| | | **Para o verificador:** dá ao verificador, inclusive o leigo, um resultado claro de válido ou inválido [12][16] | |

Notas:
- "Deixa os opcionais desmarcados" é decisão minha, não da fonte: a maioria aceita tudo, então o padrão decide [5][6].
- "Mostra quem está pedindo" e "histórico" são hipóteses de proteção contra golpe. Teste rápido: cinco titulares de baixo letramento respondem "quem recebeu os seus dados?". O histórico só vale se couber no aparelho sem ferir a desvinculação (decisão da Arquiteta e do Dev).
- "Compreensível para quem tem pouco letramento digital" é hipótese. Teste rápido: cinco pessoas recrutadas em um CRAS (Centro de Referência de Assistência Social) compartilham um dado e respondem "o que você acabou de compartilhar?".
- O custo de refazer o vínculo ao perder o celular é hipótese. Teste rápido: cinco pessoas simulam "perdi o celular" e dizem o que fariam.

### Objetivos

1. O serviço, inclusive o pequeno comerciante, confia na prova de identidade ou de idade sem precisar guardar documento nem selfie [2][12][14][16].
2. Dar ao cidadão controle real e entendimento do que compartilha, com quem e quando [1][5][11].
3. Ser usada sozinha também por quem tem pouco letramento digital, celular simples ou deficiência (hipótese) [3][4][7].

Notas:
- Objetivo 3 é hipótese: não sabemos se esse público consegue usar a carteira sozinho, e o Butão precisou de capacitação [7]. Teste rápido: cinco pessoas de um CRAS, em celular de entrada, fazem um compartilhamento sem ajuda e respondem "o que você acabou de compartilhar?".
- Descartados: "reduzir fraude" é efeito do objetivo 1, e não objetivo próprio; "ter um app bonito" não é objetivo do negócio.

### Trade-offs

| Categoria | Nível de importância (1 = menos importante) | Por quê |
|---|---|---|
| Acessibilidade e inclusão | 7 | Quem mais precisa do serviço costuma ser quem fica de fora [3][4][7] |
| Segurança | 6 | Sem chave segura a prova não vale, e a pessoa não vê isso; o golpe de engenharia social também entra por aqui [8][11] |
| Usabilidade (compreensão do que se aceita) | 5 | Consentimento que a pessoa não entende não é controle [5][6] |
| Privacidade (entregar só o necessário) | 4 | O mínimo já está nos "não faz"; o que vem além só protege quem entende o que aceita [11] |
| Interoperabilidade | 3 | Para o usuário, vale a carteira ser aceita em muitos lugares; o como é da arquitetura [2] |
| Desempenho | 2 | Resposta rápida importa no balcão do verificador leigo [12] |
| Escalabilidade | 1 | Fora da minha área; não vejo efeito direto no usuário no começo (hipótese) |

Notas:
- Inclusão e acessibilidade são condição de lançamento, e não só uma categoria a trocar. O número é o meu voto.
- A ordem entre usabilidade e privacidade é preferência. O que não muda é que a tela seja testada com o público.
- Idosos aceitam risco em troca de conveniência e pedem uma confirmação leve que devolva o controle [11].
- Dúvida fora da minha área: a carteira será gratuita para o cidadão? No EUDI, ela tem de ser [10]. Cobrar do titular excluiria o público de baixa renda (hipótese).

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Titular controla as credenciais; obrigatório e opcional; biometria só no aparelho; vínculo inicial na renovação e na recuperação | Versão remontada |
| 2 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | O público inclui quem tem pouco letramento, celular simples ou deficiência; o serviço recebe uma prova, e não documento e selfie | Objetivo central, inegociáveis 1 e 3, versão remontada |
| 3 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | As habilidades digitais acompanham a escolaridade e o aparelho | Elogio a Rafael, versão remontada |
| 4 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Obrigação de acessibilidade em apps | Críticas a Marina, Helena e Rafael, inegociável 1, ponto 1 |
| 5 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | Só 11,8% das telas de consentimento atendem ao mínimo | Inegociável 2, pontos 3, versão remontada |
| 6 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo; o padrão decide | Inegociável 2, ponto 3, versão remontada |
| 7 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | A adoção da carteira precisou de capacitação dos cidadãos | Inegociável 1, versão remontada |
| 8 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Elogio a Rafael, pontos 2 e 5, versão remontada |
| 9 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível | Versão remontada |
| 10 | [Freshfields, The EUDI Wallet is coming](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/the-eudi-wallet-is-coming-what-businesses-need-to-know-102mvuy) | 2026 | Pesquisa nova | A EUDI Wallet tem de ser gratuita e o usuário tem de rastrear as próprias ações | Crítica a Marina, ponto 6, versão remontada |
| 11 | [Older Adults' Experiences with Biometric Payment, CHI '26 (arXiv 2601.12300)](https://arxiv.org/html/2601.12300v2) | 2026 | Pesquisa nova | 22 idosos: a biometria atrai pela conveniência, mas eles temem perder o controle | Ponto 6, versão remontada |
| 12 | [Biometric Update, Project Lifesaver com UR Code](https://www.biometricupdate.com/202608/project-lifesaver-adopts-facetecs-ur-codes-to-speed-returns-of-at-risk-people) | 2026 | Pesquisa prévia | O verificador leigo precisa de um resultado visível na hora | Inegociável 3, ponto 4, versão remontada |
| 13 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Visão do produto (atividade 1) | A leitura do QR da CIN mostra CPF e data de nascimento | Versão remontada |
| 14 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | O ECA Digital cria demanda por provas de idade confiáveis e proporcionais | Versão remontada |
| 15 | [Android 16 Compatibility Definition Document](https://source.android.com/docs/compatibility/16/android-16-cdd) | 2025 | Visão do produto (atividade 1) | Sem biometria forte, o bloqueio de tela libera a chave | Versão remontada |
| 16 | Pesquisa prévia, seção 1 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | O público de verificadores vai de grandes bancos a pequenos comércios | Objetivo central, crítica a Marina, ponto 4, versão remontada |
