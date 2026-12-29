# Atividade 2: O produto é, não é, faz e não faz

Versão individual de Caio Brandão Lemos, UX Researcher, pelo pilar de necessidades dos usuários.

## É, não é, faz e não faz

**CARTEIRA VIRTUAL BIOMÉTRICA** (nome de trabalho) [1]

| É | Não é | Faz | Não faz |
|---|---|---|---|
| **O que é:** carteira de identidade digital no celular [1][2]; controlada pelo titular [1] | **Outras soluções:** a CIN digital, que mostra mais do que o necessário [14]; um cadastro com foto do documento e selfie [2] | **Antes de compartilhar:** mostra quem está pedindo os dados [9]; mostra o que o serviço pede, separando obrigatório e opcional [1]; explica em linguagem simples o que vai sair [5]; deixa os opcionais desmarcados por padrão [5][6] | **Consentimento:** não libera dado sem a confirmação do titular a cada pedido [1][12]; não aceita pedido de terceiro para "liberar" a carteira fora do fluxo do serviço [9] |
| **Para quem:** acessível a quem usa leitor de tela [4]; usável em celular simples [3][16]; compreensível para quem tem pouco letramento digital (hipótese) [3] | **Público:** um app só para smartphone topo de linha [3][16]; um app só para quem já domina tecnologia [3][7] | **No uso:** entrega só a prova quando ela basta, como "maior de 18" [1][8][15]; desbloqueia pela biometria do aparelho ou pelo bloqueio de tela [16] | **Dados:** não envia foto nem biometria para fora do aparelho [1][10]; não deixa ninguém além do serviço saber onde a pessoa usou a carteira [2] |
| **Vínculo:** de uso só do titular: quem achar ou pegar o celular não usa a carteira sem a biometria ou o bloqueio de tela dele [1][16] | **Papel:** um emissor de documentos [1] | **Depois do uso:** mostra ao titular o histórico de com quem compartilhou e quando [11][12] | **Recuperação:** não recupera a carteira por SMS ou e-mail sem refazer o vínculo inicial [1][9] |
| | | **Para o verificador:** mostra ao verificador leigo, como um pequeno comerciante, um resultado claro de válido ou inválido [13] | |

Notas:
- "Deixa os opcionais desmarcados" é decisão minha, não da fonte: os estudos mostram que a maioria aceita tudo, então o padrão decide [5][6].
- "Mostra quem está pedindo" e "histórico" são hipóteses de proteção contra golpe. A evidência rápida seria um teste com cinco titulares de baixo letramento: "quem recebeu os seus dados?".
- "Compreensível para quem tem pouco letramento digital" é hipótese. Teste rápido: cinco pessoas recrutadas em um CRAS (Centro de Referência de Assistência Social) compartilham um dado e respondem "o que você acabou de compartilhar?".

## Objetivos

1. O serviço, inclusive o pequeno comerciante, confia na prova de identidade ou de idade sem precisar guardar documento nem selfie [2][13][15].
2. Dar ao cidadão controle real e entendimento do que compartilha, com quem e quando [1][5][12].
3. Ser adotada também por quem tem pouco letramento digital, celular simples ou deficiência (hipótese) [3][4][7].

Notas:
- Objetivo 3 é hipótese: não sabemos se esse público consegue usar a carteira sozinho, e o Butão precisou de capacitação [7]. Teste rápido: cinco pessoas de um CRAS, em celular de entrada, fazem um compartilhamento sem ajuda e respondem "o que você acabou de compartilhar?".
- Descartados: "reduzir fraude" é efeito do objetivo 1, e não objetivo próprio; "ter um app bonito" não é objetivo do negócio.

## Trade-offs

| Categoria | Nível de importância (1 = menos importante) | Por quê |
|---|---|---|
| Acessibilidade e inclusão | 7 | Quem mais precisa do serviço costuma ser quem fica de fora [3][4][7] |
| Usabilidade (compreensão do que se aceita) | 6 | Consentimento que a pessoa não entende não é controle [5][6] |
| Privacidade (entregar só o necessário) | 5 | A pessoa não perde o controle do próprio rosto e dos próprios dados, medo que idosos já relatam com a biometria [12] |
| Segurança | 4 | Segurança que o usuário não entende abre espaço ao golpe de engenharia social [9][12] |
| Interoperabilidade | 3 | Para o usuário, vale a carteira ser aceita em muitos lugares; o como é da arquitetura [2] |
| Desempenho | 2 | Resposta rápida importa no balcão do verificador leigo [13] |
| Escalabilidade | 1 | Fora da minha área; não vejo efeito direto no usuário no começo (hipótese) |

Notas:
- Pus a privacidade abaixo da acessibilidade e da usabilidade porque ela só protege quem consegue usar a carteira e entende o que aceita.
- Pus a segurança abaixo da usabilidade porque, no campo, o golpe chega pela pessoa, e não pela criptografia [9]. Idosos aceitam risco em troca de conveniência e pedem uma confirmação leve que devolva o controle [12].
- Dúvida fora da minha área: a carteira será gratuita para o cidadão? No EUDI, ela tem de ser [11]. Cobrar do titular excluiria o público de baixa renda (hipótese).

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Titular controla as credenciais; obrigatório e opcional; biometria só no aparelho; vínculo inicial na renovação e na recuperação | Quadrantes, objetivos |
| 2 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | O serviço recebe uma prova, e não documento e selfie; sem consultar o emissor a cada uso | É, não é, não faz, objetivo 1, trade-offs |
| 3 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | As habilidades digitais acompanham a escolaridade e o aparelho | É, não é, objetivo 3, trade-offs |
| 4 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Obrigação de acessibilidade em apps | É, objetivo 3, trade-offs |
| 5 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | Só 11,8% das telas de consentimento atendem a requisitos mínimos | Faz, objetivo 2, trade-offs |
| 6 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo; o padrão decide | Faz, trade-offs |
| 7 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | A adoção da carteira precisou de capacitação dos cidadãos | Não é, objetivo 3, trade-offs |
| 8 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor a identidade | Faz |
| 9 | [Folha PE, validação biométrica do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | O golpe é dor real do público na identidade digital | Faz, não faz, trade-offs |
| 10 | [ANPD, Tomada de Subsídios sobre dados biométricos](https://www.gov.br/participamaisbrasil/ts-dados-biometricos) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível | Não faz |
| 11 | [Freshfields, The EUDI Wallet is coming](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/the-eudi-wallet-is-coming-what-businesses-need-to-know-102mvuy) | 2026 | Pesquisa nova | A EUDI Wallet tem de ser gratuita e fácil de usar, e o usuário tem de conseguir rastrear as próprias ações nela | Faz, notas dos trade-offs |
| 12 | [Older Adults' Experiences with Biometric Payment, CHI '26 (arXiv 2601.12300)](https://arxiv.org/html/2601.12300v2) | 2026 | Pesquisa nova | 22 idosos: a biometria atrai pela conveniência, mas eles temem perder o controle e ter o rosto lido sem consentimento | Faz, não faz, objetivo 2, trade-offs |
| 13 | [Biometric Update, Project Lifesaver com UR Code](https://www.biometricupdate.com/202608/project-lifesaver-adopts-facetecs-ur-codes-to-speed-returns-of-at-risk-people) | 2026 | Pesquisa prévia | O verificador leigo precisa de um resultado visível na hora | Faz, objetivo 1, trade-offs |
| 14 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Visão do produto (atividade 1) | A leitura do QR da CIN mostra CPF e data de nascimento | Não é |
| 15 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | O ECA Digital cria demanda por provas de idade confiáveis e proporcionais | Faz, objetivo 1 |
| 16 | [Android 16 Compatibility Definition Document](https://source.android.com/docs/compatibility/16/android-16-cdd) | 2025 | Visão do produto (atividade 1) | Sem biometria forte, o bloqueio de tela libera a chave | É, não é, faz |
