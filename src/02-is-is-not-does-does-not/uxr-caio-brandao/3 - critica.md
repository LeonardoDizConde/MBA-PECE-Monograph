# Atividade 2: crítica, defesa e negociação, rodada 2 de 3 (Caio Brandão Lemos, UX Researcher, pilar de necessidades dos usuários)

Objetivo central usado: esclarecer a fronteira do produto de modo que o titular, inclusive quem tem pouco letramento digital, celular simples ou deficiência [2], e o verificador, de grandes bancos a pequenos comércios [16], possam usá-lo e confiar nele. (Igual ao da rodada 1.)

Nesta rodada não fiz pesquisa nova. Não abri de novo as fontes que só os colegas citam: onde dependo delas, aviso.

## Elogios e críticas aos demais

### Marina Quintela (PO)

**Elogios**
- A linha "Restrições, fora do ranking" dá piso à acessibilidade: ela nunca perde uma votação [4].
- Definir segurança como "contra fraude, inclusive a que chega pela pessoa" incorpora a minha crítica: o golpe de engenharia social também é segurança [8].
- Opcionais desmarcados e "nunca compartilha um opcional sem a escolha do titular" fecham o "aceitar tudo" no padrão [5][6].

**Críticas**
- Nenhuma linha diz que o titular entende o que aceita. "Transparente sobre quem pede e o que pede" descreve o serviço, e não a compreensão da pessoa [5][6].
- O objetivo 3 sai da inclusão e deixa o uso por quem tem baixo letramento ou celular de entrada como "métrica a testar". A lei cobre acessibilidade, mas não esse público [3][4]. Sem critério de lançamento, ele fica sem dono.
- Não há item sobre o que o verificador vê. O banco e o comerciante precisam de um "válido ou inválido" claro na hora [12].

### Helena Vasconcelos (Arquiteta)

**Elogios**
- "Só aceita pedido de verificador identificado" e "mostra ao titular quem pede" fecham a ameaça do pedido falso, que é a porta do golpe [8].
- O histórico "guardado só no aparelho" e o "(nunca) guarda registro de uso fora do aparelho" resolvem a minha dúvida sobre onde ele mora.
- Dizer quem não rastreia ("nem o emissor nem o servidor da carteira") é uma promessa que o usuário pode entender e que a técnica cumpre [17].

**Críticas**
- Usabilidade em 4, abaixo de privacidade e de interoperabilidade, pode fazer o "entender o que se aceita" perder para o formato do dado [5][6].
- Nada pede que a pessoa compreenda a tela de pedido. Sem isso, "só o necessário" vira "aceitar tudo" [5][6].
- O que a pessoa vê quando o pedido é recusado por verificador não identificado não está dito. Se o texto não for entendido, ela ou ignora o aviso ou desiste (hipótese minha, a testar).

### Rafael Takahashi (Dev Mobile)

**Elogios**
- "Mostra quem pede, se o verificador estiver registrado, e avisa quando não estiver" é o mesmo desenho da minha hipótese, com o cuidado técnico que faltava [18].
- "Funcionar em aparelho simples sem baixar o nível da chave" une inclusão e segurança sem trocar uma pela outra [3][15].
- "Nenhum caminho alternativo mais fraco" fecha o atalho que o golpe usaria [8].

**Críticas**
- Leitor de tela e deficiência aparecem só na tabela de trade-offs (nível 8), e não no quadro [4].
- A detecção de câmera virtual e de vídeo injetado no vínculo pode barrar quem tem tremor, câmera ruim ou usa leitor de tela. Não sei (hipótese minha); peço teste com esse público antes de valer.
- O aviso "verificador não registrado" precisa de texto testado. Sem teste, vira alarme que a pessoa ignora (hipótese).

## Resposta às críticas recebidas

- **Aceito (Marina, Helena e Rafael):** segurança em 4 estava errada para o produto: mostrar quem pede e rejeitar pedido de terceiro são controles de segurança [8]. Já cedi, e agora a segurança fica no topo do ranking.
- **Aceito (Helena):** "não deixa ninguém além do serviço saber onde a pessoa usou a carteira" promete mais do que a técnica entrega [17]. Troco pela frase dela.
- **Aceito (Helena e Rafael):** o histórico fica só no aparelho, atrás do desbloqueio. Rafael lembra que ele é dado sensível.
- **Aceito (Rafael):** "mostra quem pede" só vale com verificador registrado, e o aviso "não registrado" entra no quadro [18].
- **Aceito em parte (Marina):** a fonte do EUDI [10] não fala de painel de histórico. Ela diz que o usuário rastreia as próprias ações, e o painel é leitura minha, então continua marcado como hipótese. Sobre o pequeno comerciante: na Europa, micro e pequenas empresas ficam isentas da obrigação de aceitar a carteira [10]. Concordo que ele não deve ser o primeiro verificador, e por isso saio do meu objetivo 1.
- **Aceito (Marina):** objetivo sem medida e sem dono do ganho é fraco. Adoto os objetivos dela, com a medida dela.
- **Rejeito em parte (Marina):** "adoção por quem tem pouco letramento é só métrica". Se fosse só métrica, poderia ser medida depois do lançamento e dar errado. Proponho critério de lançamento, medido antes (ponto 1).
- **Rejeito (Marina, Helena):** nada dos três quadros diz que a pessoa entende o que aceita. Isso é falha de conteúdo, e não de forma (ponto 3).

## Defesa e negociação

### Inegociáveis

Os três permanecem, sem mudança. O que mudou é só o veículo do primeiro: aceito que ele vire critério de lançamento fora do ranking, e não objetivo.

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
- **Minha resposta:** inclusão e acessibilidade fora da troca, com um critério de lançamento: cinco pessoas de um CRAS, em celular de entrada, completam um compartilhamento sem ajuda.
- **Por que coloquei:** a lei cobre a acessibilidade, mas não o letramento nem o aparelho de entrada [3][4]. Se ninguém for dono desse público, ele cai.
- **Importância para o produto:** a visão promete atender esse público [2].
- **Resposta dos demais:** Marina: acessibilidade como restrição legal, e a adoção por quem tem pouco letramento é métrica. Helena: acessibilidade é restrição, e compatibilidade com aparelho simples fica em 3. Rafael: acessibilidade em 8 e compatibilidade em 6.
- **Minha posição:** cedo em parte. Cedo o objetivo próprio e o número no ranking (preferência). Não cedo o critério de lançamento (inegociável 1).
- **Proposta que eu assinaria:** a linha de restrições de Marina e Helena ganha o item "Critério de lançamento: quem usa leitor de tela, celular de entrada ou tem pouco letramento completa o compartilhamento sozinho". Não é lei, mas também não entra na troca.

**Ponto 2: ordem do ranking**
- **Minha resposta:** segurança 7, usabilidade 6, compatibilidade e desempenho em aparelho simples 5, privacidade além do mínimo 4, integração do verificador por padrões abertos 3, escalabilidade 2, offline 1.
- **Por que coloquei:** a segurança dá valor à prova, e a engenharia social entra por ela [8]. A ordem fina entre usabilidade, privacidade e integração é preferência.
- **Importância para o produto:** o ranking diz o que perde quando duas coisas colidem.
- **Resposta dos demais:** Marina: segurança 8, integração 7, usabilidade 6, privacidade 5, celular simples 4. Helena: segurança 7, privacidade 6, interoperabilidade 5, usabilidade 4. Rafael: segurança 9, privacidade 7, compatibilidade 6, usabilidade 5.
- **Minha posição:** cedo. Só não cedo que o "entender o que se aceita" possa perder uma troca: isso é o inegociável 2, tratado no ponto 3.
- **Proposta que eu assinaria:** segurança no topo, com a definição de Marina. O mínimo de privacidade de Helena (biometria no aparelho, sem consulta ao emissor no uso, sem registro de uso fora do aparelho) fica fora do ranking, como restrição. Assino qualquer ordem do resto desde que o ponto 3 valha.

**Ponto 3: compreensão do consentimento**
- **Minha resposta:** "explica em linguagem simples o que vai sair", "opcionais desmarcados por padrão" e tela testada com o público antes de valer.
- **Por que coloquei:** o padrão decide o que a maioria aceita [5][6]. "Opcional desmarcado" é decisão minha, e não da fonte.
- **Importância para o produto:** é o que torna real o controle do titular.
- **Resposta dos demais:** Marina tem "opcionais desmarcados" e "nunca compartilha opcional sem escolha", e assino. Marina inclui o "entender" dentro da usabilidade (6). Helena e Rafael separam obrigatório de opcional, mas não pedem compreensão.
- **Minha posição:** não cedo, toca o inegociável 2.
- **Proposta que eu assinaria:** o quadro ganha "explica em linguagem simples o que vai sair", e a linha de restrições ganha "tela de consentimento testada com público de baixo letramento antes de valer". A usabilidade segue no ranking só com o resto. Medida para o objetivo 3: a maioria de cinco titulares responde certo a "o que você acabou de compartilhar?".

**Ponto 4: resultado claro para o verificador**
- **Minha resposta:** "faz: mostra ao verificador, inclusive o leigo, um resultado claro de válido ou inválido".
- **Por que coloquei:** quem verifica sem equipe técnica só confia no que vê na hora [12].
- **Importância para o produto:** sem a confiança do verificador, o produto não troca o documento e a selfie.
- **Resposta dos demais:** nenhum dos três traz o item. Marina atende o banco e a plataforma, que também precisam de um resultado legível.
- **Minha posição:** não cedo, toca o inegociável 3. Cedo qualquer ligação com o presencial: o resultado claro vale no canal remoto também.
- **Proposta que eu assinaria:** o item entra em "faz" sem depender do presencial.

**Ponto 5: verificação presencial sem internet**
- **Minha resposta:** em "ainda não faz".
- **Por que coloquei:** na rodada 1, já tinha cedido a sequência.
- **Importância para o produto:** o que importa para mim é que a tela do verificador seja testada quando o presencial entrar.
- **Resposta dos demais:** Marina, Helena e Rafael: "ainda não".
- **Minha posição:** cedo.
- **Proposta que eu assinaria:** "(ainda não) apresentação presencial sem internet; quando entrar, pela ISO 18013-5 (Helena) e com a tela do verificador testada".

**Ponto 6: quem pede, histórico e promessa de não rastreio**
- **Minha resposta:** mostra quem pede e avisa "verificador não registrado"; histórico só no aparelho, atrás do desbloqueio; "não é rastreador de uso" na forma de Helena.
- **Por que coloquei:** o titular que vê quem pede e o que saiu reconhece um pedido estranho. Idosos temem perder o controle da biometria [11]. Que isso proteja contra golpe é hipótese.
- **Importância para o produto:** é o "depois" do controle.
- **Resposta dos demais:** Helena: histórico só no aparelho e "não é rastreador: nem o emissor nem o servidor da carteira sabem". Rafael: só com verificador registrado [18]. Marina: histórico no "faz" e "não é ferramenta de rastreamento".
- **Minha posição:** cedo. Nada aqui toca o meu inegociável.
- **Proposta que eu assinaria:** a de Helena e Rafael, com um teste rápido do texto do aviso "não registrado" com cinco pessoas de baixo letramento.

**Ponto 7: objetivos**
- **Minha resposta:** três objetivos de Marina: prova de identidade ao banco, prova de idade à plataforma e menos dado sensível no verificador com o titular escolhendo o que entrega.
- **Por que coloquei:** o resultado de negócio é da PO, e a inclusão agora tem dono como critério de lançamento (ponto 1).
- **Importância para o produto:** orientam venda e backlog, com medida.
- **Resposta dos demais:** Marina propõe os dela. Helena assina e tira as métricas. Rafael troca o 1 por "prova assinada no aparelho" e quer o 3 como "aparelhos de todos os preços".
- **Minha posição:** cedo em parte. Cedo o meu objetivo de inclusão. Peço só que a medida do 3 inclua a compreensão do titular (inegociável 2).
- **Proposta que eu assinaria:** a de Marina, com o aparelho simples como critério de lançamento, e não como objetivo (Rafael tem a proteção da chave nesse critério).

### Pontos de acordo

- É uma carteira de identidade digital no celular, controlada pelo titular, e não é a CIN, emissora nem base de biometria.
- Separa obrigatório de opcional e entrega só o dado ou a prova pedida.
- Foto e biometria nunca vão ao verificador, e não há comparação do rosto a cada uso.
- A chave não é copiada, e a recuperação refaz o vínculo inicial, sem SMS ou e-mail.
- Padrões abertos de formato e de apresentação.
- Presencial sem internet fica em "ainda não".
- Histórico só no aparelho, e quem pede é mostrado quando o verificador é registrado.
- Gratuito para o titular é hipótese (Marina e eu).

## Posição e convergência

- **Cedo:** objetivo próprio de inclusão, ordem do ranking, presencial, histórico e promessa de não rastreio na forma de Helena, e objetivos de Marina.
- **Não cedo:** inclusão como critério de lançamento, consentimento compreendido e testado, e resultado claro para o verificador.
- **Mudou:** objetivos trocados pelos de Marina; trade-offs com restrições e sete categorias; "ainda não" para presencial; "não é rastreador" e aviso de verificador não registrado; consentimento em linguagem simples mantido.
- **Aguardo dos colegas:** que o quadro tenha "explica em linguagem simples" e o "resultado claro" do verificador.

## Versão remontada

### É, não é, faz e não faz

**CARTEIRA VIRTUAL BIOMÉTRICA** (nome de trabalho) [1]

No "não faz", **(nunca)** é decisão permanente e **(ainda não)** fica para depois.

| É | Não é | Faz | Não faz |
|---|---|---|---|
| **O que é:** carteira de identidade digital no celular [1][2]; controlada pelo titular [1] | **Outras soluções:** a CIN digital, que mostra mais do que o necessário [13]; um cadastro com foto do documento e selfie [2] | **Antes de compartilhar:** mostra quem está pedindo os dados e avisa quando o verificador não é registrado [8][18]; mostra o que o serviço pede, separando obrigatório e opcional [1]; explica em linguagem simples o que vai sair [5]; deixa os opcionais desmarcados por padrão [5][6] | **Consentimento:** **(nunca)** libera dado sem a confirmação do titular a cada pedido [1][11]; **(nunca)** aceita pedido de terceiro para "liberar" a carteira fora do fluxo do serviço [8] |
| **Para quem:** acessível a quem usa leitor de tela [4]; usável em celular simples [3][15]; compreensível para quem tem pouco letramento digital (hipótese) [3] | **Público:** um app só para smartphone topo de linha [3][15]; um app só para quem já domina tecnologia [3][7] | **No uso:** entrega só a prova quando ela basta, como "maior de 18" [1][14]; desbloqueia pela biometria do aparelho ou pelo bloqueio de tela [15] | **Dados:** **(nunca)** envia foto nem biometria para fora do aparelho [1][9]; **(nunca)** guarda registro de uso fora do aparelho [17] |
| **Vínculo:** de uso só do titular: quem achar ou pegar o celular não usa a carteira sem a biometria ou o bloqueio de tela dele [1][15] | **Papel:** um emissor de documentos [1]; um rastreador de uso: nem o emissor nem o servidor da carteira sabem onde a credencial foi usada [17] | **Depois do uso:** mostra ao titular, só no aparelho e atrás do desbloqueio, o histórico de com quem compartilhou e quando (hipótese) [10][11] | **Recuperação:** **(nunca)** recupera a carteira por SMS ou e-mail sem refazer o vínculo inicial [1][8] |
| | | **Para o verificador:** mostra, inclusive ao leigo, um resultado claro de válido ou inválido [12][16] | **Rastreio:** **(ainda não)** impede que emissor e serviços, juntos, rastreiem o titular [17] |
| | | | **Presencial:** **(ainda não)** apresenta presencialmente sem internet; quando entrar, a tela do verificador é testada [12] |

Notas:
- "Explica em linguagem simples" e "deixa os opcionais desmarcados" são decisão minha, e não da fonte: a maioria aceita tudo, então o padrão decide [5][6].
- "Mostra quem está pedindo" e "histórico" são hipóteses de proteção contra golpe. Teste rápido: cinco titulares de baixo letramento respondem "quem recebeu os seus dados?" e "o que o aviso 'não registrado' quer dizer?". O histórico só vale se couber no aparelho sem ferir a desvinculação (decisão da Arquiteta e do Dev).
- "Compreensível para quem tem pouco letramento digital" é hipótese. Teste rápido: cinco pessoas recrutadas em um CRAS (Centro de Referência de Assistência Social) compartilham um dado e respondem "o que você acabou de compartilhar?".
- Detecção de câmera virtual no vínculo (Dev): pode barrar quem usa leitor de tela, tem tremor ou câmera ruim. Teste com esse público antes de valer (hipótese).
- O custo de refazer o vínculo ao perder o celular é hipótese. Teste rápido: cinco pessoas simulam "perdi o celular" e dizem o que fariam.

### Objetivos

1. O banco confia em uma prova de identidade assinada na abertura de conta, sem guardar documento nem selfie [2][14]. Medida (da PO): conversão do funil e taxa de fraude cadastral, comparadas ao fluxo atual.
2. A plataforma confia em uma prova de idade sem expor a identidade do usuário [2][14]. Medida (da PO): número de plataformas integradas no primeiro ano.
3. O verificador recebe e guarda menos dado sensível, e o titular entende e escolhe o que entrega [1][2][5]. Medida: campos recebidos por verificação, comparados ao cadastro atual (PO), e quantos de cinco titulares respondem certo a "o que você acabou de compartilhar?" (hipótese).

Notas:
- Descartados: "reduzir fraude" é efeito do objetivo 1; "ter um app bonito" não é objetivo do negócio; o uso por quem tem pouco letramento, celular simples ou deficiência virou critério de lançamento, fora dos objetivos (ver Trade-offs) [3][4][7].

### Trade-offs

**Restrições, fora do ranking:**
- LGPD, ECA Digital, Res. CMN 4.753 e acessibilidade (LBI e WCAG) [4][9][14].
- Mínimo de privacidade: biometria não sai do aparelho, o emissor não é consultado no uso e não há registro de uso fora do aparelho [9][17].
- Critério de lançamento (inclusão): quem usa leitor de tela, celular de entrada ou tem pouco letramento digital completa o compartilhamento sozinho, medido com cinco pessoas de um CRAS [3][4][7].
- Critério de lançamento (consentimento): a tela é testada com público de baixo letramento antes de valer [5][6].

| Categoria | Nível de importância (1 = menos importante) | Por quê |
|---|---|---|
| Segurança, inclusive contra o golpe que chega pela pessoa | 7 | Sem chave segura a prova não vale, e a pessoa não vê isso; mostrar quem pede e recusar pedido falso também são segurança [8] |
| Usabilidade (o resto, além do critério de consentimento) | 6 | Cada passo a mais afasta quem tem menos habilidade [3] |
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
| 2 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | O público inclui quem tem pouco letramento, celular simples ou deficiência; o serviço recebe uma prova, e não documento e selfie | Objetivo central, inegociáveis 1 e 3, versão remontada |
| 3 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | As habilidades digitais acompanham a escolaridade e o aparelho | Críticas, pontos 1 e 7, versão remontada |
| 4 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Obrigação de acessibilidade em apps | Elogios e críticas, inegociável 1, ponto 1, versão remontada |
| 5 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | Só 11,8% das telas de consentimento atendem ao mínimo | Inegociável 2, ponto 3, versão remontada |
| 6 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo; o padrão decide | Inegociável 2, ponto 3, versão remontada |
| 7 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | A adoção da carteira precisou de capacitação dos cidadãos | Inegociável 1, versão remontada |
| 8 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Elogios, respostas, pontos 2 e 6, versão remontada |
| 9 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível | Versão remontada |
| 10 | [Freshfields, The EUDI Wallet is coming](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/the-eudi-wallet-is-coming-what-businesses-need-to-know-102mvuy) | 2026 | Pesquisa nova (rodada 1) | A carteira tem de ser gratuita e o usuário rastreia as próprias ações; micro e pequenas empresas ficam isentas de aceitar (conforme Marina; não reabri nesta rodada) | Respostas às críticas, versão remontada |
| 11 | [Older Adults' Experiences with Biometric Payment, CHI '26 (arXiv 2601.12300)](https://arxiv.org/html/2601.12300v2) | 2026 | Pesquisa nova (rodada 1) | 22 idosos: a biometria atrai pela conveniência, mas eles temem perder o controle | Ponto 6, versão remontada |
| 12 | [Biometric Update, Project Lifesaver com UR Code](https://www.biometricupdate.com/202608/project-lifesaver-adopts-facetecs-ur-codes-to-speed-returns-of-at-risk-people) | 2026 | Pesquisa prévia | O verificador leigo precisa de um resultado visível na hora | Inegociável 3, pontos 4 e 5, versão remontada |
| 13 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Visão do produto (atividade 1) | A leitura do QR da CIN mostra CPF e data de nascimento | Versão remontada |
| 14 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | O ECA Digital cria demanda por provas de idade confiáveis e proporcionais | Versão remontada |
| 15 | [Android 16 Compatibility Definition Document](https://source.android.com/docs/compatibility/16/android-16-cdd) | 2025 | Visão do produto (atividade 1) | Sem biometria forte, o bloqueio de tela libera a chave | Elogios a Rafael, versão remontada |
| 16 | Pesquisa prévia, seção 1 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | O público de verificadores vai de grandes bancos a pequenos comércios | Objetivo central, versão remontada |
| 17 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia (conforme Helena; não abri) | Formatos atuais podem não garantir desvinculação; emissor e verificadores juntos podem rastrear | Elogios e respostas a Helena, versão remontada |
| 18 | [EUR-Lex, Reg. 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj) e [Reg. de Execução 2025/848](https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng) | 2024-2025 | Pesquisa prévia (conforme Marina e Rafael; não abri) | O verificador se registra e informa o uso pretendido | Elogios a Rafael, ponto 6, versão remontada |
